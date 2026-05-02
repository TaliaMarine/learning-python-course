# Les 5 — Vergelijken en beslissen

## 🎯 Leerdoelen

Na deze les kan u:

- twee waarden vergelijken met **relationele operatoren**;
- voorwaarden combineren met **`and`**, **`or`** en **`not`**;
- een programma een keuze laten maken met **`if`**, **`elif`** en **`else`**;
- **indentatie** correct hanteren;
- uitleggen waarom diepe nesting meestal een teken is dat het anders moet.

## 1. Vergelijken: de relationele operatoren

Het resultaat van een vergelijking is altijd een **`bool`**:
`True` of `False`.

| Operator | Betekenis | Voorbeeld | Resultaat |
|---|---|---|---|
| `==` | Gelijk aan | `3 == 3` | `True` |
| `!=` | Niet gelijk aan | `3 != 4` | `True` |
| `<` | Kleiner dan | `3 < 4` | `True` |
| `>` | Groter dan | `3 > 4` | `False` |
| `<=` | Kleiner dan of gelijk aan | `3 <= 3` | `True` |
| `>=` | Groter dan of gelijk aan | `3 >= 4` | `False` |

> **Pas op.** `=` is een toekenning, `==` is een vergelijking.
> Bij `if x = 5:` krijgt u een `SyntaxError` — Python dwingt het onderscheid af.

## 2. Logische operatoren

Meerdere voorwaarden combineert u met:

- **`and`** — beide voorwaarden moeten waar zijn.
- **`or`** — minstens één moet waar zijn.
- **`not`** — keert de waarheid om.

```python
leeftijd = 25
heeft_rijbewijs = True

mag_rijden = leeftijd >= 18 and heeft_rijbewijs
print(mag_rijden)   # True
```

Waarheidstabel in een oogopslag:

| A | B | A and B | A or B | not A |
|---|---|---|---|---|
| True | True | True | True | False |
| True | False | False | True | False |
| False | True | False | True | True |
| False | False | False | False | True |

### Ketenvergelijking

Python staat een wiskundig-ogende schrijfwijze toe:

```python
leeftijd = 25
if 18 <= leeftijd <= 65:
    print("Werkende leeftijd.")
```

Dat is hetzelfde als `18 <= leeftijd and leeftijd <= 65`, maar leesbaarder.

## 3. Beslissen met `if`, `elif`, `else`

### De eenvoudigste vorm

```python
temperatuur = 28
if temperatuur > 25:
    print("Warm.")
```

De regels:

- Na de voorwaarde komt een **dubbele punt `:`**.
- De regel(s) daaronder zijn **ingesprongen** met 4 spaties (VS Code doet dat
  automatisch voor u).
- Zodra u terug uitspringt, zit u buiten de `if`.

### Met een alternatief

```python
temperatuur = 15
if temperatuur > 25:
    print("Warm.")
else:
    print("Niet warm.")
```

### Meerdere alternatieven

```python
cijfer = int(input("Welk cijfer? "))

if cijfer >= 90:
    print("Uitstekend.")
elif cijfer >= 70:
    print("Goed.")
elif cijfer >= 50:
    print("Voldoende.")
else:
    print("Onvoldoende.")
```

Python toetst de voorwaarden **van boven naar beneden** en stopt bij de
eerste waarachtige.

## 4. Indentatie is betekenisvol

In vele andere talen gebruikt men `{ }` of `BEGIN ... END`. Python gebruikt
**inspringing** om blokken af te bakenen.

```mermaid
flowchart TB
    A["Altijd uitgevoerd"] --> B{"Voorwaarde?"}
    B -- waar --> C["Ingesprongen blok"]
    B -- onwaar --> D["Overgeslagen"]
    C --> E["Altijd uitgevoerd"]
    D --> E
```

Vuistregel: **4 spaties per niveau**, nooit tabs en spaties door elkaar.
VS Code is hierin uw vriend — laat de editor de inspringing verzorgen.

## 5. Geneste `if`

U kan een `if` binnen een `if` plaatsen:

```python
leeftijd = int(input("Leeftijd? "))
lidkaart = input("Heeft u een lidkaart? (j/n) ")

if leeftijd >= 18:
    if lidkaart == "j":
        print("Welkom. Lid-tarief: 5 euro.")
    else:
        print("Welkom. Standaardtarief: 10 euro.")
else:
    print("Onder 18 is de toegang gratis.")
```

**Maar**: meer dan twee niveaus diep wordt moeilijk leesbaar. Vaak kan u
dat herschrijven met `and`:

```python
if leeftijd >= 18 and lidkaart == "j":
    print("Welkom. Lid-tarief: 5 euro.")
elif leeftijd >= 18:
    print("Welkom. Standaardtarief: 10 euro.")
else:
    print("Onder 18 is de toegang gratis.")
```

## 6. Wanneer wel, wanneer niet

### `if` versus `elif` versus afzonderlijke `if`-blokken

| Gebruik `elif` wanneer … | Gebruik meerdere `if`-blokken wanneer … |
|---|---|
| U precies **één** uit meerdere alternatieven kiest. | De voorwaarden **elk afzonderlijk** afgewogen worden. |
| Bv. cijferbeoordeling, leeftijdscategorie. | Bv. meerdere onafhankelijke controles op dezelfde invoer. |

### Nesting

| ✅ Wel | ❌ Niet |
|---|---|
| Twee niveaus diep als de logica niet te combineren valt. | Vier of meer niveaus diep — splits in functies (les 10). |
| Geneste logica die op een bewuste volgorde leunt. | "Kerst-boom-code" — vaak op te lossen door voorwaarden samen te voegen met `and`. |

### Vergelijking met booleans

| ✅ Wel | ❌ Niet |
|---|---|
| `if is_student:` | `if is_student == True:` — technisch correct, maar ruis. |
| `if not is_student:` | `if is_student == False:` |

## 7. 🔍 Code om te analyseren

Lees:

```python
# voorbeelden/toegang.py
leeftijd = int(input("Uw leeftijd? "))
lid = input("Bent u lid? (j/n) ") == "j"

if leeftijd < 12:
    prijs = 0
elif leeftijd < 18:
    prijs = 5 if lid else 8
elif leeftijd < 65:
    prijs = 10 if lid else 15
else:
    prijs = 6 if lid else 10

print(f"Te betalen: {prijs} euro")
```

Vragen:

1. Wat is `lid`? Welk type?
2. Wat betekent `5 if lid else 8`? Dat is een **voorwaardelijke uitdrukking**,
   ook **ternaire operator** genoemd — handig voor korte keuzes.
3. Welk bedrag betaalt een lid van 70 jaar?

Uitvoeren:

```bash
uv run lessen/les-05-vergelijken-en-beslissen/voorbeelden/toegang.py
```

## 8. ✏️ Oefeningen

### Oefening 1 — Even of oneven?

Vraag een geheel getal en toon of het **even** of **oneven** is. Tip:
gebruik `%`.

### Oefening 2 — Weertype

Vraag een temperatuur (float). Toon één van drie boodschappen:

- `< 0` → `Vries op straat.`
- `0 .. 20` → `Aangenaam.`
- `> 20` → `Warm.`

### Oefening 3 — Uitdaging: tariefberekening

Een parking hanteert dit tarief:

- Eerste uur: gratis.
- 2e en 3e uur: 2 euro per uur.
- Vanaf het 4e uur: 3 euro per uur.
- Maximum: 20 euro per dag.

Vraag het aantal uren (geheel getal, minimaal 1) en bereken wat de
klant betaalt. Gebruik `if/elif/else`.

## 9. 📝 Samenvatting

- Vergelijkingen geven een `bool`. Operatoren: `==`, `!=`, `<`, `>`, `<=`, `>=`.
- Combineer met `and`, `or`, `not`. Ketenvergelijking `a <= x <= b` mag.
- Beslissen met **`if`** — optioneel gevolgd door **`elif`** en/of **`else`**.
- Python bakent blokken af met **inspringing** (4 spaties per niveau).
- Vermijd diepe nesting: combineer met `and`, of splits later in functies.

## 10. ⏭️ Vooruitblik

Uw programma kan nu beslissen, maar nog niet **herhalen**. In les 6 leert u
met `for` en `while` dezelfde taak telkens opnieuw uitvoeren — en hoe u
een oneindige lus vermijdt.
