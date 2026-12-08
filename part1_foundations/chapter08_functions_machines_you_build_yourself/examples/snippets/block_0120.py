counter = 0            # global

def increment():
    counter = counter + 1      # UnboundLocalError

def increment_ok():
    global counter             # works, but is a design smell
    counter = counter + 1
