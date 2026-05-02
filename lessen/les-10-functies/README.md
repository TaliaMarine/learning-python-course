# Les 10 — Functies

## 🎯 Leerdoelen

Na deze les kan u:

- een eigen functie definiëren met **`def`**;
- **parameters** doorgeven, met of zonder **standaardwaarde**;
- een resultaat teruggeven met **`return`**;
- een **docstring** schrijven die de functie documenteert;
- uitleggen wat **lokale** versus **globale** variabelen zijn;
- beslissen wanneer een stuk code een functie verdient.

## 1. Waarom functies?

Zodra u hetzelfde stuk code op meerdere plekken nodig heeft, verdient het
een **naam**. Een functie:

- geeft een stuk logica een **leesbare** naam;
- vermijdt herhaling — één plek om iets te wijzigen;
- maakt het eenvoudig om **los te testen** wat ze doet.

Python heeft u al functies laten zien: `print`, `len`, `type`, `sum`. In deze
les maakt u zelf de uwe.

## 2. Uw eerste functie

```python
def groet(naam):
    print(f"Hallo {naam}!")

groet("Sofie")   # Hallo Sofie!
groet("Jan")     # Hallo Jan!
```

De bouwstenen:

| Onderdeel | Rol |
|---|---|
| `def` | Sleutelwoord om een functie te definiëren. |
| `groet` | De naam die u zelf kiest — sprekend en in kleine letters. |
| `(naam)` | De **parameter** — een variabele die gevuld wordt met wat de aanroeper doorgeeft. |
| `:` | Verplicht. |
| Inspringen 4 spaties | Het **lichaam** van de functie. |
| `groet("Sofie")` | **Aanroep** van de functie met het **argument** `"Sofie"`. |

## 3. Iets teruggeven met `return`

Een functie **doet** vaak niet enkel iets — ze **produceert** vaak een
resultaat. Gebruik `return`:

```python
def kwadraat(x):
    return x * x

resultaat = kwadraat(6)
print(resultaat)     # 36
print(kwadraat(10))  # 100
```

### Meerdere waarden teruggeven

```python
def deel_met_rest(teller, noemer):
    return teller // noemer, teller % noemer

geheel, rest = deel_met_rest(17, 5)
print(geheel, rest)    # 3 2
```

Python geeft die twee waarden terug als een **tuple** (les 9). Uitpakken
doet u zoals boven.

### `return` vs `print`

| Situatie | Aanpak |
|---|---|
| De functie moet iets **berekenen**, de aanroeper doet er verder iets mee. | `return` |
| De functie moet iets **tonen** aan de gebruiker. | `print` |
| U wil beide? | **`return`** — laat de aanroeper beslissen of hij wil tonen. |

Vuistregel: functies voor gegevensverwerking geven doorgaans iets **terug**.
Functies voor gebruikersinteractie mogen `print` bevatten.

## 4. Meerdere parameters

```python
def korting(prijs, percentage):
    return prijs * (1 - percentage / 100)

print(korting(100, 20))    # 80.0
```

### Keyword-argumenten

U mag parameters expliciet bij naam noemen bij een aanroep — dat maakt de
bedoeling duidelijker:

```python
korting(prijs=100, percentage=20)
korting(percentage=20, prijs=100)    # volgorde mag u dan vrij kiezen
```

### Standaardwaarden

```python
def korting(prijs, percentage=10):
    return prijs * (1 - percentage / 100)

print(korting(100))         # 90.0  (standaard 10 %)
print(korting(100, 25))     # 75.0
```

Regel: **parameters met standaardwaarde moeten achteraan staan.**
`def f(a=1, b):` is een syntaxisfout.

## 5. Een docstring schrijven

De eerste tekst tussen **drievoudige aanhalingstekens** direct onder de
`def` is een **docstring** — korte uitleg van wat de functie doet.

```python
def korting(prijs, percentage=10):
    """Bereken de verkoopprijs na een percentuele korting.

    - prijs: oorspronkelijke prijs in euro.
    - percentage: korting als percentage (standaard 10).
    Geeft de nieuwe prijs terug.
    """
    return prijs * (1 - percentage / 100)
```

U leest docstrings uit met `help(korting)` of via VS Code's hover.

## 6. Lokale en globale variabelen

Variabelen die u **binnen** een functie aanmaakt, leven alleen daar.

```python
def tel():
    teller = 0
    teller += 1
    return teller

print(tel())    # 1
print(teller)   # NameError — teller bestaat niet buiten tel
```

Een variabele van **buiten** de functie mag u **lezen**:

```python
btw_tarief = 0.21

def bruto(bedrag):
    return bedrag * (1 + btw_tarief)
```

Maar **wijzigen** binnen de functie is een valkuil — dat maakt een nieuwe,
lokale variabele met dezelfde naam. Voor deze cursus is de regel
eenvoudig: **geef wat u nodig heeft als parameter door en geef het resultaat
terug met `return`**. U komt zo zelden in problemen met scope.

## 7. Wanneer wel, wanneer niet

### Wanneer een functie schrijven?

| ✅ Wel een functie | ❌ Geen functie nodig |
|---|---|
| U roept dezelfde logica minstens **twee** keer op. | Eén regel code die u maar op één plek gebruikt. |
| De logica heeft een **goede naam**. | De naam zou alleen "doe_iets" of "helper" zijn. |
| De logica is **zelfstandig** te begrijpen. | Zo verweven met de rest dat een functie meer vragen oproept dan oplost. |

### Parameters versus globale variabelen

| ✅ Parameters | ❌ Globale variabelen |
|---|---|
| Maken de afhankelijkheden zichtbaar. | Verbergen wat de functie nodig heeft. |
| Laten toe de functie met andere waarden opnieuw te gebruiken. | Zorgen voor "verrassingen" wanneer iemand anders iets wijzigt. |

### Vuistregel voor lengte

Een functie die langer wordt dan 20 à 30 regels, is een hint: het concept
is te groot. Probeer sub-functies te vinden.

## 8. 🔍 Code om te analyseren

```python
# voorbeelden/statistiek.py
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
```

Vragen:

1. Welke functie roept welke aan?
2. Wat gebeurt er als u `gemiddelde([])` aanroept?
3. Hoe zou u een docstring voor `afwijkingen` volledig uitwerken?

Uitvoeren:

```bash
uv run lessen/les-10-functies/voorbeelden/statistiek.py
```

## 9. ✏️ Oefeningen

### Oefening 1 — Oppervlakte van een rechthoek

Schrijf een functie `oppervlakte(breedte, hoogte)` die de oppervlakte
teruggeeft. Roep ze drie keer op met verschillende waarden en druk het
resultaat telkens netjes af.

### Oefening 2 — Is palindroom?

Schrijf een functie `is_palindroom(tekst)` die `True` geeft als de tekst,
zonder hoofdlettergebruik en zonder spaties, een palindroom is (bv.
`"Lepel"`, `"parterretrap"` of `"Meet systeem"`).

### Oefening 3 — Uitdaging: samenvatting van een reeks

Schrijf de functie `samenvat(getallen)` die een dictionary teruggeeft met
sleutels `"minimum"`, `"maximum"`, `"gemiddelde"` en `"som"`. Verwerk
ook het geval van een lege lijst: geef dan een dictionary terug met
`None` als waarden. Roep de functie op met een eigen reeks en met `[]`
en druk het resultaat netjes af.

## 10. 📝 Samenvatting

- Met **`def`** definieert u een functie.
- **Parameters** vormen de invoer; **`return`** produceert een resultaat.
- **Standaardwaarden** zetten typische waarden alvast goed.
- **Docstrings** leggen uit wat de functie doet, voor uzelf én voor
  hulpmiddelen zoals `help()`.
- Werk zoveel mogelijk met **parameters en return** en laat globale
  variabelen voor wat ze zijn.

## 11. ⏭️ Vooruitblik

In les 11 leert u **andermans** functies gebruiken via modules: `random`,
`math`, `datetime`, `pathlib`. U leert ook uw eigen code over **meerdere
bestanden** te verdelen.
