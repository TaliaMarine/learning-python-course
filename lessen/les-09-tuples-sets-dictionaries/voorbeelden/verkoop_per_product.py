verkopen = [
    ("brood", 2.50),
    ("melk", 1.20),
    ("brood", 2.50),
    ("kaas", 8.00),
    ("melk", 1.20),
    ("brood", 2.50),
]

totaal_per_product = {}
for product, prijs in verkopen:
    totaal_per_product[product] = totaal_per_product.get(product, 0) + prijs

for product, totaal in totaal_per_product.items():
    print(f"{product:<10}: {totaal:.2f} euro")
