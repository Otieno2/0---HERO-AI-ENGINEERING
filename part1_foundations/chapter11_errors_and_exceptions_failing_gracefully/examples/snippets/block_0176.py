try:
    int("abc")
except ValueError as err:
    print(f"bad value: {err}")     # bad value: invalid literal for int() with base 10: 'abc'
