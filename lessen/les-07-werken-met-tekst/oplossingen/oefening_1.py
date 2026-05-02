adres = input("Geef een e-mailadres: ").strip().lower()

heeft_apenstaartje = "@" in adres
correcte_eindiging = adres.endswith(".be") or adres.endswith(".com")

if heeft_apenstaartje and correcte_eindiging:
    print("geldig")
else:
    print("ongeldig")
