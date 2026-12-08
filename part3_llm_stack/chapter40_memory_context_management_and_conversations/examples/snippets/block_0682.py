conversation = [
    {"role": "user", "content": "What is a vector?"},
    {"role": "assistant", "content": "An ordered list of numbers."},
    {"role": "user", "content": "Show two numbers."},
    {"role": "assistant", "content": "For example, [2, 5]."},
]

recent = select_recent(
    conversation,
    max_messages=3,
    max_chars=100,
)
for item in recent:
    print(item["role"], item["content"])
