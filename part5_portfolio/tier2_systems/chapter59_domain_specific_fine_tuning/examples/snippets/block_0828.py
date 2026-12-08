lora_config = LoraConfig(
    task_type=TaskType.CAUSAL_LM,
    r=8,
    lora_alpha=16,
    lora_dropout=0.05,
    target_modules=target_modules,
    inference_mode=False,
)
model = get_peft_model(model, lora_config)
model.print_trainable_parameters()
