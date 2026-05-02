def gemiddelde(getallen):
    """Geeft het rekenkundig gemiddelde van een niet-lege lijst."""
    return sum(getallen) / len(getallen)


def afwijkingen(getallen):
    """Geeft een lijst van verschillen t.o.v. het gemiddelde."""
    g = gemiddelde(getallen)
    return [x - g for x in getallen]


metingen = [18.2, 19.0, 21.5, 17.8, 20.1]
print(f"Gemiddelde  : {gemiddelde(metingen):.2f}")
print(f"Afwijkingen : {afwijkingen(metingen)}")
