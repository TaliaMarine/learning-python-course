# Les 9 — Tuples, sets en dictionaries

## 🎯 Leerdoelen

Na deze les kan u:

- **tuples** aanmaken en gebruiken wanneer u onveranderlijke gegevens wil;
- **sets** gebruiken voor unieke waarden en snel lidmaatschap testen;
- **dictionaries** aanmaken en raadplegen via sleutel;
- kiezen tussen lijst, tuple, set en dictionary op basis van het probleem.

## 1. Overzicht

| Type | Haakjes | Geordend? | Veranderbaar? | Duplicaten? | Typisch voor |
|---|---|---|---|---|---|
| `list` | `[ ]` | ja | ja | ja | reeks items waarvan volgorde telt |
| `tuple` | `( )` | ja | **nee** | ja | vaste combinaties (coördinaten, records) |
| `set` | `{ }` | nee | ja (items) | **nee** | unieke waarden, snelle lookup |
| `dict` | `{ }` met `:` | inzettings-volgorde (sinds 3.7) | ja | sleutels niet | naam-waarde-paren |

```mermaid
flowchart TD
    Q{"Wat heeft u nodig?"} --> V["Meerdere waarden, volgorde telt"]
    Q --> U["Alleen unieke waarden"]
    Q --> K["Naam → waarde"]
    V --> L["list"]
    V --> T["tuple (als het vast is)"]
    U --> S["set"]
    K --> D["dict"]
```

## 2. Tuples

Een **tuple** lijkt op een lijst, maar is **onveranderlijk**:

```python
punt = (3, 7)
datum = (2026, 5, 2)
rgb_wit = (255, 255, 255)
```

U spreekt elementen aan via een index, net als bij een lijst:

```python
print(punt[0])   # 3
```

### Onveranderlijkheid

```python
punt[0] = 10    # TypeError
```

Waarom is dat nuttig? Omdat niets aan `punt` achteraf kan wijzigen, kan u
erop vertrouwen dat het paar samenhoort. Tuples worden typisch gebruikt
voor **records** — een combinatie van waarden die bij elkaar horen.

### Uitpakken (unpacking)

```python
punt = (3, 7)
x, y = punt
print(x, y)     # 3 7
```

Uitpakken is ook handig bij een functie die meerdere waarden teruggeeft
(les 10).

### Eén element

Een tuple met één element heeft een komma nodig:

```python
geen_tuple = (5)     # gewoon het getal 5
wel_tuple = (5,)     # tuple met één element
```

## 3. Sets

Een **set** bewaart **unieke** waarden. De volgorde is niet gegarandeerd.

```python
talen = {"Python", "Nederlands", "Frans"}
talen.add("Python")   # was er al, wordt niet dubbel opgenomen
talen.add("Engels")
print(talen)          # bv. {'Frans', 'Nederlands', 'Python', 'Engels'}
```

> **Let op.** `{}` zonder sleutels is een **lege dictionary**, geen lege
> set. Voor een lege set: `set()`.

### Wat kan u ermee?

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # unie     {1, 2, 3, 4, 5, 6}
print(a & b)   # doorsnede     {3, 4}
print(a - b)   # verschil     {1, 2}
print(a ^ b)   # symmetrisch verschil     {1, 2, 5, 6}

print(3 in a)  # True
```

Een set gebruikt u vooral om **duplicaten te verwijderen** uit een lijst:

```python
cijfers = [1, 2, 2, 3, 3, 3, 4]
uniek = list(set(cijfers))    # volgorde niet gegarandeerd
```

## 4. Dictionaries

Een **dictionary** bewaart **sleutel-waarde-paren**. U zoekt waarden op
via de sleutel — véél sneller dan met een lijst.

```python
contact = {
    "naam": "Sofie",
    "leeftijd": 34,
    "stad": "Gent",
}

print(contact["naam"])     # Sofie
```

### Toevoegen, wijzigen, verwijderen

```python
contact["e-mail"] = "sofie@voorbeeld.be"   # toevoegen
contact["leeftijd"] = 35                   # wijzigen
del contact["stad"]                        # verwijderen
```

### Veilig opvragen

```python
contact.get("telefoon")              # None als de sleutel ontbreekt
contact.get("telefoon", "onbekend")  # standaardwaarde
```

### Doorlopen

```python
for sleutel, waarde in contact.items():
    print(f"{sleutel}: {waarde}")

for sleutel in contact.keys():       # of gewoon `for sleutel in contact:`
    print(sleutel)

for waarde in contact.values():
    print(waarde)
```

### Lidmaatschap testen

```python
"naam" in contact        # True
"tel" in contact         # False
```

### Regels voor sleutels

- Moeten **onveranderlijk** zijn: strings, getallen, tuples zijn oké.
- Mogen géén lijsten zijn.
- Mogen niet dubbel voorkomen; een tweede toekenning **overschrijft**.

## 5. Wanneer wel, wanneer niet

### Lijst vs tuple

| Gebruik een lijst wanneer … | Gebruik een tuple wanneer … |
|---|---|
| De inhoud kan veranderen. | De waarden horen onveranderlijk bij elkaar (datum, kleur, coördinaten). |
| U niet op voorhand weet hoeveel items er komen. | Het aantal en de betekenis per positie vastligt. |

### Set vs lijst

| ✅ Een set wanneer … | ❌ Een lijst wanneer … |
|---|---|
| U enkel om **uniciteit** geeft. | De volgorde belangrijk is. |
| U vaak `in` moet testen (sets zijn véél sneller). | U elementen via een index wil benaderen. |

### Dict vs lijst van tuples

| ✅ Een dict wanneer … | ✅ Een lijst van tuples wanneer … |
|---|---|
| U via naam/sleutel zoekt. | U de **volgorde** van invoer moet bewaren én het aantal klein blijft. |
| U snel aantal, update, delete wil per sleutel. | U geen directe sleutel-toegang nodig heeft. |

## 6. 🔍 Code om te analyseren

```python
# voorbeelden/verkoop_per_product.py
verkopen = [
    ("brood", 2.50),
    ("melk", 1.20),
    ("brood", 2.50),
    ("kaas", 8.00),
    ("melk", 1.20),
    ("brood", 2.50),
]

totaal_per_product = {}
for product, prijs in verkopen:
    totaal_per_product[product] = totaal_per_product.get(product, 0) + prijs

for product, totaal in totaal_per_product.items():
    print(f"{product:<10}: {totaal:.2f} euro")
```

Vragen:

1. Welke rol speelt `get(product, 0)` hier?
2. Wat gebeurt er als `verkopen` leeg is?
3. Hoe zou u het product met de hoogste omzet vinden?

Uitvoeren:

```bash
uv run lessen/les-09-tuples-sets-dictionaries/voorbeelden/verkoop_per_product.py
```

## 7. ✏️ Oefeningen

### Oefening 1 — Unieke woorden

Vraag een zin. Toon hoeveel **unieke** woorden ze bevat (hoofdletter-
ongevoelig).

### Oefening 2 — Contacten

Maak een programma dat een dictionary `contacten` beheert (`naam -> telefoon`).
Bied een menu aan: `toevoegen`, `opzoeken`, `verwijderen`, `toon`, `stop`.

### Oefening 3 — Uitdaging: frequentietelling

Gegeven de zin uit oefening 1. Produceer een **dictionary** met per woord
het aantal voorkomens. Druk de top 3 af — de drie woorden met het hoogste
aantal voorkomens, gesorteerd van hoog naar laag.

Tip: `sorted(items, key=..., reverse=True)[:3]`.

## 8. 📝 Samenvatting

- **Tuples** zijn onveranderlijke rijen: gebruik ze voor vaste combinaties.
- **Sets** houden unieke waarden bij en zijn snel in lidmaatschapscontroles.
- **Dictionaries** koppelen sleutels aan waarden en zijn het werkpaard
  voor gestructureerde gegevens.
- De juiste keuze maakt uw code duidelijker en vaak sneller.

## 9. ⏭️ Vooruitblik

Uw programma's worden langer. Tijd om structuur aan te brengen met
**functies** — in les 10 leert u code herbruikbaar maken.
