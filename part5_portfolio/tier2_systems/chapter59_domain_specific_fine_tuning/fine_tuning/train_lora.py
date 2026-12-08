from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Optional LoRA fine-tuning. Requires explicit confirmation.")
    parser.add_argument("train_jsonl", type=Path)
    parser.add_argument("--model", required=True, help="Local model directory or approved model identifier")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--max-length", type=int, default=512)
    parser.add_argument("--epochs", type=float, default=1.0)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--learning-rate", type=float, default=2e-4)
    parser.add_argument("--target-modules", default="q_proj,k_proj,v_proj,o_proj")
    parser.add_argument("--confirm-training", action="store_true")
    args = parser.parse_args(argv)
    if not args.confirm_training:
        parser.error("Training can consume substantial compute. Re-run with --confirm-training after checking the model licence and hardware.")
    if not args.train_jsonl.is_file():
        parser.error("Training JSONL file does not exist")
    if args.max_length < 32 or args.batch_size < 1 or args.epochs <= 0:
        parser.error("Invalid training settings")
    try:
        import torch
        from torch.utils.data import Dataset
        from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments
        from peft import LoraConfig, TaskType, get_peft_model
    except ImportError as exc:
        raise SystemExit("Install optional dependencies: pip install -r requirements-training.txt") from exc

    from fine_tuning.data import load_jsonl, format_example
    rows = load_jsonl(args.train_jsonl)
    if not rows:
        parser.error("Training set is empty")
    tokenizer = AutoTokenizer.from_pretrained(args.model, local_files_only=Path(args.model).exists())
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model, local_files_only=Path(args.model).exists())
    targets = [item.strip() for item in args.target_modules.split(",") if item.strip()]
    if not targets:
        parser.error("At least one LoRA target module is required")
    model = get_peft_model(model, LoraConfig(task_type=TaskType.CAUSAL_LM, r=8, lora_alpha=16,
                             lora_dropout=0.05, target_modules=targets, inference_mode=False))

    class JsonlDataset(Dataset):
        def __len__(self): return len(rows)
        def __getitem__(self, index):
            prompt, output = format_example(rows[index])
            prompt_ids = tokenizer(prompt, add_special_tokens=True)["input_ids"]
            answer_ids = tokenizer(output, add_special_tokens=False)["input_ids"]
            if tokenizer.eos_token_id is None:
                raise ValueError("The selected tokenizer must define an EOS token")
            answer_ids = answer_ids[: max(1, args.max_length - 2)] + [tokenizer.eos_token_id]
            answer_ids = answer_ids[-(args.max_length - 1):]
            prompt_budget = max(1, args.max_length - len(answer_ids))
            prompt_ids = prompt_ids[-prompt_budget:]
            input_ids = prompt_ids + answer_ids
            labels = ([-100] * len(prompt_ids)) + answer_ids
            attention = [1] * len(input_ids)
            pad = args.max_length - len(input_ids)
            return {"input_ids": input_ids + [tokenizer.pad_token_id] * pad,
                    "attention_mask": attention + [0] * pad,
                    "labels": labels + [-100] * (args.max_length - len(labels))}

    @dataclass
    class Collator:
        def __call__(self, features):
            return {key: torch.tensor([item[key] for item in features], dtype=torch.long)
                    for key in ("input_ids", "attention_mask", "labels")}

    training_args = TrainingArguments(
        output_dir=str(args.out / "training_state"), num_train_epochs=args.epochs,
        per_device_train_batch_size=args.batch_size, learning_rate=args.learning_rate,
        logging_steps=5, save_strategy="epoch", report_to=[], remove_unused_columns=False,
        fp16=bool(torch.cuda.is_available()),
    )
    trainer = Trainer(model=model, args=training_args, train_dataset=JsonlDataset(), data_collator=Collator())
    trainer.train()
    args.out.mkdir(parents=True, exist_ok=True)
    model.save_pretrained(args.out)
    tokenizer.save_pretrained(args.out)
    (args.out / "training_record.json").write_text(json.dumps({"base_model": args.model, "rows": len(rows),
        "epochs": args.epochs, "target_modules": targets}, indent=2), encoding="utf-8")
    print(f"Adapter saved to {args.out}. Evaluate it against a held-out set before use.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
