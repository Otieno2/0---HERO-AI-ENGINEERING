def add_item(item, basket=[]):     # BUG
    basket.append(item)
    return basket

print(add_item("apple"))       # ['apple']
print(add_item("pear"))        # ['apple', 'pear']  ← not what you wanted
