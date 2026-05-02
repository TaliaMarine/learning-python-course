totaal = 0

while True:
    waarde = float(input("Geef een getal (0 om te stoppen): "))
    if waarde == 0:
        break
    totaal += waarde

print(f"Som: {totaal}")
