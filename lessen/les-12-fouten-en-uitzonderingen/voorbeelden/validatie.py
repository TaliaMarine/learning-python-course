def vraag_positief_geheel(prompt):
    while True:
        try:
            waarde = int(input(prompt))
        except ValueError:
            print("  -> geen geheel getal")
            continue
        if waarde <= 0:
            print("  -> moet strikt positief zijn")
            continue
        return waarde


aantal = vraag_positief_geheel("Hoeveel items? ")
prijs = vraag_positief_geheel("Prijs per stuk (euro, geheel)? ")
print(f"Totaal: {aantal * prijs} euro")
