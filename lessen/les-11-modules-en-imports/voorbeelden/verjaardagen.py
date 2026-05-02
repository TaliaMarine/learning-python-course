from datetime import date

verjaardagen = {
    "Sofie": date(1991, 3, 14),
    "Jan": date(1985, 11, 2),
    "Rudi": date(1978, 7, 19),
}

vandaag = date.today()

for naam, geboortedatum in verjaardagen.items():
    jaren = vandaag.year - geboortedatum.year
    heeft_al_verjaard = (vandaag.month, vandaag.day) >= (geboortedatum.month, geboortedatum.day)
    if not heeft_al_verjaard:
        jaren -= 1
    print(f"{naam:<6}: {jaren} jaar")
