positieven = []
negatieven = []

while True:
    waarde = float(input("Geef een getal (0 om te stoppen): "))
    if waarde == 0:
        break
    if waarde > 0:
        positieven.append(waarde)
    else:
        negatieven.append(waarde)

print(f"Positief: {positieven}")
print(f"Negatief: {negatieven}")
