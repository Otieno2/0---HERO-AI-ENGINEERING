from datetime import datetime, date

def to_jsonable(obj):
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"not JSON serialisable: {type(obj).__name__}")

print(json.dumps({"when": datetime(2024, 5, 1, 14, 30)}, default=to_jsonable))
# {"when": "2024-05-01T14:30:00"}
