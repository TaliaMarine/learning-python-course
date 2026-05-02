zin = input("Geef een zin: ").strip().lower()
woorden = zin.split()

frequentie = {}
for woord in woorden:
    frequentie[woord] = frequentie.get(woord, 0) + 1

top3 = sorted(frequentie.items(), key=lambda paar: paar[1], reverse=True)[:3]

print("Top 3:")
for woord, aantal in top3:
    print(f"{woord:<15} {aantal}")
