from datetime import date, datetime

dagen_nl = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"]

invoer = input("Geboortedatum (jjjj-mm-dd)? ").strip()
geboortedatum = datetime.strptime(invoer, "%Y-%m-%d").date()
vandaag = date.today()

jaren = vandaag.year - geboortedatum.year
heeft_al_verjaard = (vandaag.month, vandaag.day) >= (geboortedatum.month, geboortedatum.day)
if not heeft_al_verjaard:
    jaren -= 1

dagen = (vandaag - geboortedatum).days
dagnaam = dagen_nl[geboortedatum.weekday()]

print(f"Leeftijd in jaren: {jaren}")
print(f"Leeftijd in dagen: {dagen}")
print(f"Geboren op een {dagnaam}.")
