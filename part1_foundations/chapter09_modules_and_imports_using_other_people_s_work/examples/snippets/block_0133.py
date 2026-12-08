import math
print(math.sqrt(2))          # 1.4142135623730951
print(math.floor(3.7))       # 3
print(math.ceil(3.2))        # 4
print(math.pi)               # 3.141592653589793
print(math.isclose(0.1 + 0.2, 0.3))   # True  ← proper float comparison

import random
random.seed(42)              # reproducible "random" numbers
print(random.randint(1, 6))  # a die roll
print(random.choice(["a", "b", "c"]))
print(random.sample(range(10), 3))

import statistics
print(statistics.mean([2, 4, 4, 4, 5, 5, 7, 9]))    # 5
print(statistics.median([3, 1, 4, 1, 5]))           # 3
print(statistics.pstdev([2, 4, 4, 4, 5, 5, 7, 9]))  # 2.0

from datetime import date, datetime, timedelta
print(date(2024, 5, 1).isoformat())                 # 2024-05-01
print(datetime(2024, 5, 1, 14, 30).strftime("%Y-%m-%d %H:%M"))
print(date(2024, 5, 1) + timedelta(days=30))        # 2024-05-31

from collections import Counter, defaultdict
print(Counter("banana"))                            # Counter({'a': 3, 'n': 2, 'b': 1})
counts = defaultdict(int)
counts["x"] += 1
print(dict(counts))                                 # {'x': 1}
