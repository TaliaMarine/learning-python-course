zin = input("Geef een zin: ").strip().lower()
woorden = zin.split()
uniek = set(woorden)

print(f"Aantal unieke woorden: {len(uniek)}")
