import json

data = {"name": "Amina", "marks": [78, 91], "active": True}
text = json.dumps(data)          # Python object → JSON text
print(text)
back = json.loads(text)          # JSON text → Python object
print(back == data)              # True
