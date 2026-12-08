def mean(values):
    assert values, "mean of an empty sequence is undefined"
    return sum(values) / len(values)
