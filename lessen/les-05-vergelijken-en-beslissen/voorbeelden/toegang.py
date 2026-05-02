leeftijd = int(input("Uw leeftijd? "))
lid = input("Bent u lid? (j/n) ") == "j"

if leeftijd < 12:
    prijs = 0
elif leeftijd < 18:
    prijs = 5 if lid else 8
elif leeftijd < 65:
    prijs = 10 if lid else 15
else:
    prijs = 6 if lid else 10

print(f"Te betalen: {prijs} euro")
