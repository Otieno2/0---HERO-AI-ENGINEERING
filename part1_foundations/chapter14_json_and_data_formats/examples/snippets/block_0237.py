import json

cases = [
    ("tuple", (1, 2, 3)),
    ("int keys", {1: "a", 2: "b"}),
    ("float", 0.1 + 0.2),
    ("none", None),
    ("nested", {"a": [{"b": (1, 2)}]}),
]

for label, value in cases:
    text = json.dumps(value)
    back = json.loads(text)
    print(f"{label:10} {text:28} -> {back!r}  same={back == value}")
