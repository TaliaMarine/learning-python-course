volledige_naam = input("Geef uw volledige naam: ").strip()
woorden = volledige_naam.split()

initialen = ""
for woord in woorden:
    initialen += woord[0].upper() + "."

print(initialen)
