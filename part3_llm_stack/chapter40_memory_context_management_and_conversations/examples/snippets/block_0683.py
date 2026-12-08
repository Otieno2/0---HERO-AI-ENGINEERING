used_chars = sum(
    len(item["role"]) + len(item["content"])
    for item in recent
)
print("messages kept:", len(recent))
print("characters used:", used_chars)
