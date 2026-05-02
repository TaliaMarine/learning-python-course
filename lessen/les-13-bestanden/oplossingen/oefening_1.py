from pathlib import Path

bron = Path(__file__).parent.parent / "oefeningen" / "data" / "citaat.txt"

with open(bron, encoding="utf-8") as f:
    tekst = f.read()

aantal_regels = len(tekst.splitlines())
aantal_woorden = len(tekst.split())
aantal_karakters = len(tekst)

print(f"Regels    : {aantal_regels}")
print(f"Woorden   : {aantal_woorden}")
print(f"Karakters : {aantal_karakters}")
