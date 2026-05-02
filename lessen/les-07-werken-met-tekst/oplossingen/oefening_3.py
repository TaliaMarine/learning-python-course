zin = input("Geef een zin: ").strip()

aantal_karakters = len(zin)
woorden = zin.lower().split()
aantal_woorden = len(woorden)

# Meest frequente woord via een dictionary
frequentie = {}
for woord in woorden:
    frequentie[woord] = frequentie.get(woord, 0) + 1

meest_frequent = max(frequentie, key=frequentie.get)

print(f"Aantal karakters     : {aantal_karakters}")
print(f"Aantal woorden       : {aantal_woorden}")
print(f"Meest frequente woord: '{meest_frequent}' ({frequentie[meest_frequent]}x)")
