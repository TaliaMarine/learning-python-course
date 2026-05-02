rij = "  Sofie, 34, Gent  \n"

rij = rij.strip()
velden = rij.split(",")
naam = velden[0].strip()
leeftijd = int(velden[1].strip())
stad = velden[2].strip()

print(f"Naam    : {naam}")
print(f"Leeftijd: {leeftijd}")
print(f"Stad    : {stad}")
