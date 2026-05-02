def vraag_leeftijd():
    while True:
        try:
            waarde = int(input("Leeftijd? "))
            if waarde <= 0:
                raise ValueError("Moet positief zijn.")
            if waarde >= 130:
                raise ValueError("Onwaarschijnlijk hoge leeftijd.")
        except ValueError as fout:
            print(f"Ongeldig: {fout}")
            continue
        return waarde


leeftijd = vraag_leeftijd()
print(f"Uw leeftijd: {leeftijd}")
