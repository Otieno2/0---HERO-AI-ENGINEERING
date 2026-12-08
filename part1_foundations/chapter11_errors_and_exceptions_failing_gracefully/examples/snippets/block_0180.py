try:
    risky()
except ValueError:
    print("logging: a ValueError happened")
    raise          # do not swallow it
