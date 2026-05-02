mandje = []

while True:
    actie = input("Actie (toevoegen/verwijderen/toon/stop): ").strip().lower()

    if actie == "toevoegen":
        artikel = input("Welk artikel? ").strip()
        mandje.append(artikel)
    elif actie == "verwijderen":
        artikel = input("Welk artikel verwijderen? ").strip()
        if artikel in mandje:
            mandje.remove(artikel)
        else:
            print(f"'{artikel}' staat niet in het mandje.")
    elif actie == "toon":
        print(sorted(mandje))
    elif actie == "stop":
        print(f"Eindinhoud: {mandje}")
        break
    else:
        print("Onbekende actie.")
