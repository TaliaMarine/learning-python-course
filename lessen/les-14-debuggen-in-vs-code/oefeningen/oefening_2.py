def statistieken(getallen):
    if not getallen:
        return None
    else:
        minimum = min(getallen)
        maximum = max(getallen)
        gemiddeld = sum(getallen) / len(getallen)
        return minimum, maximum, gemiddeld


metingen = [18.2, 19.0, 21.5, 17.8, 20.1]
minimum, maximum, gemiddeld = statistieken(metingen)
print(f"Min: {minimum}, Max: {maximum}, Gem: {gemiddeld:.2f}")

# Uw notitie: minimum krijgt de waarde ... op het moment dat else bereikt wordt.
