# functions
result = strip_punct(collapse(text))

# objects
result = Pipeline([CollapseWhitespace(), RemovePunctuation()]).process(text)
