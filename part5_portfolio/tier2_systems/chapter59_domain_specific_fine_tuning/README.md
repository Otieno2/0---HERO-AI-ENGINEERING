# Chapter 59 — Project 6: Domain-specific fine-tuned model

This project prepares and validates JSONL instruction data, removes exact duplicates, and splits by `group_id` so related examples do not leak across train and validation sets. Optional LoRA training is isolated in `train_lora.py` and requires compatible PyTorch, Transformers and PEFT packages plus a base model you are licensed to use.

## Prepare data (CPU, no model)

```bash
PYTHONPATH=. python -m fine_tuning.cli prepare sample_data/examples.jsonl --out data/prepared
python -m pytest -q
```

## Optional training

Training is deliberately not part of the default test suite. Read the model card and licence, ensure the model fits your hardware, then run with explicit confirmation:

```bash
python -m pip install -r requirements-training.txt
PYTHONPATH=. python -m fine_tuning.train_lora data/prepared/train.jsonl --model /path/to/local/base-model --out adapters/incident-lora --confirm-training
```

No model weights or dataset are downloaded or bundled by this repository. The example data is synthetic.
