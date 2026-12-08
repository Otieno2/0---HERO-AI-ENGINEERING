from dataclasses import dataclass, field

@dataclass
class Product:
    sku: str
    name: str
    price_cents: int
    qty: int = 0
    tags: list = field(default_factory=list)

p = Product("NB-01", "Notebook", 250, 12)
print(p)      # Product(sku='NB-01', name='Notebook', price_cents=250, qty=12, tags=[])
