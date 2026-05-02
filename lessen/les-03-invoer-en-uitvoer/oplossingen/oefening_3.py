product = input("Productnaam? ")
aantal = int(input("Aantal? "))
prijs = float(input("Prijs per stuk? "))
totaal = aantal * prijs

print(f"Product         : {product}")
print(f"Aantal          : {aantal:>8}")
print(f"Prijs per stuk  : {prijs:>8.2f}")
print(f"Totaal          : {totaal:>8.2f}")
