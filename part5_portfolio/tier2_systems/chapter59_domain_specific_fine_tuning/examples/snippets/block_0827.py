prompt_ids = tokenizer(prompt, add_special_tokens=True)["input_ids"]
answer_ids = tokenizer(output_text, add_special_tokens=False)["input_ids"]
answer_ids = answer_ids[: max_length - 1] + [tokenizer.eos_token_id]
input_ids = prompt_ids + answer_ids
labels = ([-100] * len(prompt_ids)) + answer_ids
