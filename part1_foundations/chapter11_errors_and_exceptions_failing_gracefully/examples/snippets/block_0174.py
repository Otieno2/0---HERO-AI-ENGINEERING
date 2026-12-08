def parse_score(text):
    try:
        return int(text)
    except ValueError:
        return None

print(parse_score("91"))     # 91
print(parse_score("n/a"))    # None
