messages = [
    {"role": "user", "content": "Explain a vector in simple words."},
    {"role": "assistant", "content": "A vector is an ordered list of numbers."},
    {"role": "user", "content": "Give me a two-number example."},
]

for message in messages:
    print(f"{message['role']}: {message['content']}")
