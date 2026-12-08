import json

original = {
    "tags": ("a", "b"),          # tuple
    "scores": {1: 90, 2: 85},    # int keys
    "ratio": 0.5,
}

text = json.dumps(original)
back = json.loads(text)

print(back)
print(type(back["tags"]).__name__)          # list
print(list(back["scores"].keys()))          # ['1', '2']
print(back == original)                      # False
