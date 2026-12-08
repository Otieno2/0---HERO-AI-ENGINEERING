role = "admin"
if role in {"admin", "owner"}:
    print("elevated")

value = None
if value is None:          # correct
    print("nothing yet")
if value == None:          # works, but is considered wrong style
    print("also true, but don't")
