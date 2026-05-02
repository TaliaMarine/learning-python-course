contacten = {}

while True:
    actie = input("Actie (toevoegen/opzoeken/verwijderen/toon/stop): ").strip().lower()

    if actie == "toevoegen":
        naam = input("Naam? ").strip()
        telefoon = input("Telefoon? ").strip()
        contacten[naam] = telefoon
    elif actie == "opzoeken":
        naam = input("Naam? ").strip()
        gevonden = contacten.get(naam, "onbekend")
        print(f"{naam}: {gevonden}")
    elif actie == "verwijderen":
        naam = input("Naam? ").strip()
        if naam in contacten:
            del contacten[naam]
        else:
            print(f"'{naam}' staat niet in de contacten.")
    elif actie == "toon":
        for naam, telefoon in contacten.items():
            print(f"{naam}: {telefoon}")
    elif actie == "stop":
        break
    else:
        print("Onbekende actie.")
