import math

def doubling_time(rate):
    """Years for a quantity growing at `rate` per year to double."""
    return math.log(2) / math.log(1 + rate)

print(round(doubling_time(0.07), 2))    # 10.24
print(round(doubling_time(0.10), 2))    # 7.27
