a = [1, 2, 3]
b = a
b.append(4)
print(a)        # [1, 2, 3, 4]  ← a changed too

c = a.copy()    # or a[:] or list(a)
c.append(5)
print(a)        # still [1, 2, 3, 4]
print(c)        # [1, 2, 3, 4, 5]
