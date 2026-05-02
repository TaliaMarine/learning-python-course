from datetime import datetime
from pathlib import Path

uitvoer_map = Path(__file__).parent.parent / "oefeningen" / "output"
uitvoer_map.mkdir(exist_ok=True)
logboek = uitvoer_map / "logboek.txt"

boodschap = input("Wat wilt u loggen? ").strip()
tijdstempel = datetime.now().strftime("%Y-%m-%d %H:%M")

with open(logboek, "a", encoding="utf-8") as f:
    f.write(f"{tijdstempel} - {boodschap}\n")

print(f"Toegevoegd aan {logboek}")
