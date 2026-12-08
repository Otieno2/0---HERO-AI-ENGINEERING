"""Inventory as objects. All money is stored in integer cents."""

from dataclasses import dataclass, field


def money(cents: int) -> str:
    """Format integer cents as a decimal string, e.g. 1250 -> '12.50'."""
    return f"{cents // 100}.{cents % 100:02d}"


@dataclass
class Product:
    sku: str
    name: str
    price_cents: int
    qty: int = 0

    def __post_init__(self):
        if not self.sku:
            raise ValueError("sku is required")
        if self.price_cents < 0:
            raise ValueError(f"{self.sku}: price cannot be negative")
        if self.qty < 0:
            raise ValueError(f"{self.sku}: quantity cannot be negative")
        if not self.name.strip():
            raise ValueError(f"{self.sku}: name is required")

    def value_cents(self) -> int:
        return self.price_cents * self.qty


class Inventory:
    def __init__(self):
        self._items = {}          # sku -> Product

    def add(self, product: Product) -> None:
        if product.sku in self._items:
            raise ValueError(f"duplicate sku: {product.sku}")
        self._items[product.sku] = product

    def get(self, sku: str) -> Product:
        if sku not in self._items:
            raise KeyError(f"no such sku: {sku}")
        return self._items[sku]

    def total_value_cents(self) -> int:
        return sum(p.value_cents() for p in self._items.values())

    def low_stock(self, threshold: int = 5):
        return sorted(p.name for p in self._items.values() if p.qty <= threshold)

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items.values())


def main():
    inv = Inventory()
    inv.add(Product("NB-01", "Notebook", 250, 12))
    inv.add(Product("PN-01", "Pen", 80, 40))
    inv.add(Product("MN-01", "Monitor", 14999, 3))
    inv.add(Product("KB-01", "Keyboard", 3950, 7))
    inv.add(Product("MS-01", "Mouse", 1999, 0))

    print(f"{'SKU':<8}{'NAME':<12}{'QTY':>4}{'UNIT':>9}{'VALUE':>10}")
    print("-" * 43)
    for p in inv:
        print(f"{p.sku:<8}{p.name:<12}{p.qty:>4}{money(p.price_cents):>9}{money(p.value_cents()):>10}")
    print("-" * 43)
    print(f"{'LINES':<8}{len(inv):<12}{'':>4}{'TOTAL':>9}{money(inv.total_value_cents()):>10}")
    print("Low stock (<=5):", ", ".join(inv.low_stock()))


if __name__ == "__main__":
    main()
