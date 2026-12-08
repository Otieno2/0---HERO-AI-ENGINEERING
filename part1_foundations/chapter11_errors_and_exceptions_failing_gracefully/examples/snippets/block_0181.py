# LBYL: look before you leap
if path.exists():
    text = path.read_text()
else:
    text = ""

# EAFP: easier to ask forgiveness than permission
try:
    text = path.read_text()
except FileNotFoundError:
    text = ""
