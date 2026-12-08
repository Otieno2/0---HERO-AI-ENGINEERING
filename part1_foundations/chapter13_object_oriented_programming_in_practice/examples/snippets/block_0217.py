def collapse(text):
    return " ".join(text.split())

def strip_punct(text):
    return text.translate(str.maketrans("", "", ".,!?"))

pipeline = [collapse, strip_punct]
text = "  hi,  there!! "
for step in pipeline:
    text = step(text)
print(text)          # hi there
