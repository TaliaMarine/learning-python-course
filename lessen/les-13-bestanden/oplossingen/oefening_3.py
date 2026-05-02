import csv
from pathlib import Path

basis = Path(__file__).parent.parent / "oefeningen"
bron = basis / "data" / "verkopen.csv"
uitvoer_map = basis / "output"
uitvoer_map.mkdir(exist_ok=True)
doel = uitvoer_map / "grote_verkopen.csv"

with open(bron, encoding="utf-8", newline="") as f_in, open(doel, "w", encoding="utf-8", newline="") as f_uit:
    lezer = csv.DictReader(f_in)
    schrijver = csv.DictWriter(f_uit, fieldnames=lezer.fieldnames)
    schrijver.writeheader()

    for rij in lezer:
        totaal = int(rij["aantal"]) * float(rij["prijs"])
        if totaal > 50:
            schrijver.writerow(rij)

print(f"Weggeschreven naar {doel}")
