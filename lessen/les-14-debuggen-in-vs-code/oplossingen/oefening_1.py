def som(getallen):
    totaal = 0
    for g in getallen:
        totaal += g        # was `totaal = g` — overschreef elke iteratie
    return totaal


print(som([1, 2, 3, 4, 5]))   # 15

# Analyse: `totaal = g` overschreef de vorige stand in elke iteratie.
# Het resultaat was daarom altijd gelijk aan het laatste element (5).
# De fix is de compound assignment `+=`.
