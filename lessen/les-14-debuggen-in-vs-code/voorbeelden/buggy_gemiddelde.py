def gemiddelde(getallen):
    totaal = 0
    for g in getallen:
        totaal += 1        # bug: zou `totaal += g` moeten zijn
    return totaal / len(getallen)


metingen = [18.2, 19.0, 21.5, 17.8, 20.1]
print(f"Gemiddelde: {gemiddelde(metingen):.2f}")
