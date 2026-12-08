s = "hello"
s[0] = "H"        # TypeError: 'str' object does not support item assignment
s = "H" + s[1:]   # correct: build a new string
print(s)          # Hello
