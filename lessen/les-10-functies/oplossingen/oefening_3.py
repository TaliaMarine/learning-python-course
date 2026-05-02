def samenvat(getallen):
    """Geeft min, max, gemiddelde en som. Lege lijst geeft None-waarden."""
    if not getallen:
        return {"minimum": None, "maximum": None, "gemiddelde": None, "som": None}
    return {
        "minimum": min(getallen),
        "maximum": max(getallen),
        "gemiddelde": sum(getallen) / len(getallen),
        "som": sum(getallen),
    }


voor_reeks = samenvat([12, 7, 3, 19, 25, 14, 9, 2])
voor_leeg = samenvat([])

print("Reeks:")
for sleutel, waarde in voor_reeks.items():
    print(f"  {sleutel:<10}: {waarde}")

print("Leeg:")
for sleutel, waarde in voor_leeg.items():
    print(f"  {sleutel:<10}: {waarde}")
