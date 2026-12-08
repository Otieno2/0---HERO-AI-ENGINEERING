def add_printed(a, b):
    print(a + b)          # shows the value; gives nothing back

def add_returned(a, b):
    return a + b          # gives the value back

x = add_printed(2, 3)     # prints 5 ... then
print(x)                  # None

y = add_returned(2, 3)
print(y)                  # 5
