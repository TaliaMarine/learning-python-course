import csv
from pathlib import Path

bron = Path(__file__).parent / "data" / "metingen.csv"

temperaturen = []
with open(bron, encoding="utf-8", newline="") as f:
    lezer = csv.DictReader(f)
    for rij in lezer:
        temperaturen.append(float(rij["temperatuur"]))

gemiddelde = sum(temperaturen) / len(temperaturen)
print(f"Aantal dagen   : {len(temperaturen)}")
print(f"Gemiddelde     : {gemiddelde:.1f} °C")
print(f"Maximum        : {max(temperaturen):.1f} °C")
print(f"Minimum        : {min(temperaturen):.1f} °C")
