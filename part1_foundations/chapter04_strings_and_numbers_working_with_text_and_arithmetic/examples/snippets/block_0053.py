# Option 1: integer cents
price_cents = 1999
quantity = 3
total_cents = price_cents * quantity      # 5997
print(f"${total_cents // 100}.{total_cents % 100:02d}")   # $59.97

# Option 2: Decimal, for exact decimal arithmetic
from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))    # 0.3
