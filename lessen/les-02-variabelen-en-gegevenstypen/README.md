# Les 2 — Variabelen en gegevenstypen

## 🎯 Leerdoelen

Na deze les kan u:

- uitleggen wat een **variabele** is en wanneer u er een nodig heeft;
- een variabele aanmaken en een waarde toekennen;
- de vier basisgegevenstypen van Python herkennen: `int`, `float`, `str`, `bool`;
- het type van een waarde opvragen met `type()`;
- een geldige en leesbare variabelenaam kiezen.

## 1. Wat is een variabele?

Een **variabele** is een naam die u aan een waarde geeft, zodat u die
waarde later opnieuw kan gebruiken. U kan zich een variabele voorstellen
als een **etiket** op een doosje. Het doosje bevat een waarde; het etiket
laat u toe het doosje terug te vinden.

```python
leeftijd = 34
print(leeftijd)
```

Uitvoer:

```
34
```

Het `=`-teken is hier **geen** wiskundige gelijkheid. Het is een
**toekenning**: *"bewaar de waarde rechts onder de naam links"*.

```mermaid
flowchart LR
    W["waarde 34"] -->|wordt opgeslagen onder| N["naam: leeftijd"]
```

### Waarden wijzigen

U mag dezelfde variabele later een nieuwe waarde geven:

```python
saldo = 100
print(saldo)      # 100
saldo = saldo + 25
print(saldo)      # 125
```

De tweede regel leest u als: *"neem de huidige saldo, tel er 25 bij op, en
bewaar dat opnieuw onder de naam saldo"*.

## 2. De vier basisgegevenstypen

Elke waarde in Python heeft een **type**. Het type bepaalt wat u ermee kan
doen. In deze les bekijken we de vier meest gebruikte.

### 2.1 `int` — gehele getallen

```python
aantal_klanten = 42
negatief = -7
heel_groot = 10_000_000   # underscores mag u gebruiken als duizendtalteken
```

Python-integers hebben **geen** grootte-limiet — zolang ze in het geheugen
passen.

### 2.2 `float` — getallen met decimalen

```python
temperatuur = 21.5
pi_benadering = 3.14
negatief_decimaal = -0.001
```

**Let op.** Python gebruikt een **punt** als decimaalteken, geen komma.
`21,5` is géén getal in Python maar wordt geïnterpreteerd als twee losse
waarden.

### 2.3 `str` — tekst

Een **string** is tekst. U plaatst die tussen aanhalingstekens — enkele of
dubbele, maar binnen één string moeten ze overeenkomen:

```python
voornaam = "Sofie"
woonplaats = 'Antwerpen'
bericht = "Het is 's morgens koud."   # dubbele quotes want er staat een ' in
```

### 2.4 `bool` — waar of onwaar

Een **boolean** heeft slechts twee mogelijke waarden: `True` of `False`.
Let op de hoofdletter.

```python
is_student = True
is_gepensioneerd = False
```

Booleans lijken onopvallend, maar zijn de brandstof voor alle beslissingen
(les 5).

## 3. Het type opvragen

Met de ingebouwde functie `type()` ziet u welk type een waarde heeft:

```python
print(type(42))          # <class 'int'>
print(type(3.14))        # <class 'float'>
print(type("Sofie"))     # <class 'str'>
print(type(True))        # <class 'bool'>
```

Dit is nuttig wanneer u iets onverwachts opmerkt en u zich afvraagt: *"is
dit wel wat ik denk dat het is?"*

### Variabelen zijn niet vast aan een type gebonden

Anders dan in sommige andere talen mag een Python-variabele van type
veranderen:

```python
x = 10
print(type(x))   # int
x = "tien"
print(type(x))   # str
```

Dat is handig, maar ook een valkuil: als u per ongeluk een string opslaat
waar u een getal verwachtte, ontdekt u dat pas verderop in het programma.

## 4. Goede variabelennamen

### De regels (afgedwongen door Python)

- Een naam begint met een letter of een underscore `_`.
- Daarna mogen letters, cijfers en underscores volgen.
- Spaties en leestekens zijn niet toegestaan.
- Hoofdletters en kleine letters zijn **verschillend**: `Totaal` en `totaal`
  zijn twee verschillende namen.
- U mag geen **sleutelwoorden** van Python gebruiken (zoals `if`, `for`,
  `class`, `True`). U vindt de volledige lijst met `help("keywords")`.

### De afspraken (Python-conventie, PEP 8)

- Gebruik **kleine letters** en **underscores** tussen woorden:
  `aantal_klanten`, niet `AantalKlanten` of `aantalklanten`.
- Kies **sprekende namen**: `totaal_per_maand` zegt meer dan `x` of `t`.
- Gebruik enkele letters enkel voor hulpvariabelen, zoals een lusteller.

## 5. Wanneer wel, wanneer niet

### Een variabele gebruiken

| ✅ Wel | ❌ Niet |
|---|---|
| Wanneer u dezelfde waarde op meerdere plaatsen gebruikt. | Voor een waarde die u maar één keer nodig heeft. |
| Wanneer een waarde een betekenis heeft die uit de naam blijkt (`btw_tarief = 0.21`). | Om een reeds duidelijke uitdrukking te "verduidelijken" (`een = 1`). |
| Om een tussenresultaat te bewaren dat u wil hergebruiken. | Als tijdelijke opslag die u meteen daarna overschrijft — kan vaak korter. |

### `float` in plaats van `int`

| ✅ Wel | ❌ Niet |
|---|---|
| Bij metingen, percentages, gemiddelden. | Voor aantallen, indexen of tellers — dat blijven `int`. |
| Bij valuta *in een leeroefening*. | Voor financiële berekeningen in productie: floats hebben afrondingsfouten. Gebruik later `decimal.Decimal`. |

## 6. 🔍 Code om te analyseren

Lees het onderstaande programma en beantwoord:

1. Welke waarde heeft `totaal` na afloop?
2. Welk type heeft `naam`? Welk type heeft `prijs`?
3. Waarom is `is_duur` een `bool`?

```python
# voorbeelden/analyse.py
naam = "koffie"
prijs = 2.50
aantal = 3
totaal = prijs * aantal
is_duur = totaal > 10
print(naam, totaal, is_duur)
print(type(naam), type(prijs), type(aantal), type(is_duur))
```

Uitvoeren ter controle:

```bash
uv run lessen/les-02-variabelen-en-gegevenstypen/voorbeelden/analyse.py
```

## 7. ✏️ Oefeningen

### Oefening 1 — Persoonlijke gegevens

Maak `oefening_1.py` met drie variabelen: `naam` (string), `leeftijd` (int)
en `lengte_in_meter` (float). Druk alle drie af, elk op een eigen regel.

### Oefening 2 — Types controleren

Maak `oefening_2.py`. Maak vier variabelen, één per basistype, en druk voor
elk het type af met `type()`.

### Oefening 3 — Uitdaging: de saldo-simulatie

Maak `oefening_3.py`. Start met `saldo = 1000`. Voer drie "transacties" uit
door het saldo aan te passen (bijvoorbeeld: -250 voor huur, +120 voor een
terugbetaling, -35 voor boodschappen). Druk na elke transactie de huidige
stand af. Gebruik voor iedere transactie een **nieuwe variabele** met een
sprekende naam voor het bedrag.

## 8. 📝 Samenvatting

- Een **variabele** koppelt een naam aan een waarde. `=` is een toekenning.
- De vier basisgegevenstypen: **`int`**, **`float`**, **`str`**, **`bool`**.
- Het type van een waarde vraagt u op met **`type()`**.
- Python-variabelen kunnen van type veranderen; dat is krachtig maar vraagt
  discipline in benaming.
- Gebruik lowercase-met-underscores en sprekende namen.

## 9. ⏭️ Vooruitblik

In les 3 leert u de variabelen **dynamisch** te vullen: niet meer hardgecodeerd
in uw programma, maar via **invoer van de gebruiker** met `input()`. Tegelijk
maken we de uitvoer een stuk eleganter met **f-strings**.
