# Les 3 — Invoer en uitvoer

## 🎯 Leerdoelen

Na deze les kan u:

- informatie van de gebruiker opvragen met **`input()`**;
- begrijpen waarom `input()` **altijd** een string teruggeeft, en die indien
  nodig omzetten naar een `int` of `float`;
- tekst opmaken met **f-strings**;
- waarden afronden in een f-string met een formaatspecificatie.

## 1. Uitvoer hebben we al — nu ook invoer

Tot nu toe stond alles wat uw programma verwerkte **in de code**. Dat werkt
voor een oefening, maar echte programma's verwerken gegevens van buitenaf.
De eenvoudigste bron: de gebruiker zelf.

## 2. De functie `input`

`input(prompt)` toont de `prompt` op het scherm, wacht tot de gebruiker iets
intypt en op Enter drukt, en geeft dat terug als een **string**.

```python
naam = input("Wat is uw naam? ")
print("Hallo,", naam)
```

Voer uit en typ iets in:

```
Wat is uw naam? Sofie
Hallo, Sofie
```

### `input()` geeft altijd een string

Dit is de meest voorkomende verrassing voor beginners:

```python
leeftijd = input("Uw leeftijd? ")
print(type(leeftijd))   # <class 'str'>, zelfs als u 34 intypte
```

Vermenigvuldigen werkt dus niet zoals u hoopt:

```python
leeftijd = input("Uw leeftijd? ")
print(leeftijd * 2)    # '3434', geen 68
```

## 3. Omzetten naar het juiste type

Gebruik **`int()`** of **`float()`** om een string om te zetten naar een getal:

```python
leeftijd = int(input("Uw leeftijd? "))
print(leeftijd * 2)    # 68
```

```python
temperatuur = float(input("Temperatuur in °C? "))
print(temperatuur + 273.15)
```

**Valkuil.** Als de gebruiker iets tikt dat geen getal is (zoals `drieëndertig`),
geeft Python een `ValueError`. Netjes opvangen leert u in les 12; voorlopig
gaan we ervan uit dat de gebruiker correct antwoordt.

## 4. Uitvoer opmaken met f-strings

Tekst samenstellen uit losse variabelen met komma's werkt, maar wordt snel
lomp. Met een **f-string** (van *formatted string*) plaatst u variabelen
rechtstreeks tussen de tekst.

```python
naam = "Sofie"
leeftijd = 34
print(f"Hallo {naam}, u bent {leeftijd} jaar.")
```

Uitvoer:

```
Hallo Sofie, u bent 34 jaar.
```

De regels:

- Plaats een `f` (of `F`) **direct vóór** de aanhalingstekens.
- Alles tussen `{` en `}` is een **uitdrukking** die Python uitrekent en
  invoegt.

U mag dus ook berekenen binnen een f-string:

```python
aantal = 3
prijs = 2.50
print(f"Totaal: {aantal * prijs} euro")
```

### Getallen opmaken

Binnen de accolades komt na een dubbele punt `:` een **formaatspecificatie**.
De drie die u het vaakst nodig heeft:

```python
bedrag = 1234.5678
print(f"{bedrag:.2f}")        # 1234.57   — afronden op 2 decimalen
print(f"{bedrag:,.2f}")       # 1,234.57  — met duizendtalscheiding
print(f"{bedrag:>10.2f}")     #    1234.57 — rechts uitlijnen op 10 tekens
```

Een volledig overzicht vindt u in de Python-documentatie onder
*Format Specification Mini-Language*; bovenstaande volstaan ruimschoots voor
deze cursus.

### Tekst opmaken

```python
woord = "ok"
print(f"[{woord:<10}]")   # [ok        ] — links uitlijnen, 10 breed
print(f"[{woord:>10}]")   # [        ok] — rechts uitlijnen
print(f"[{woord:^10}]")   # [    ok    ] — centreren
```

Nuttig voor nette tabellen in de terminal.

## 5. Wanneer wel, wanneer niet

### F-strings versus oudere methoden

| ✅ Wel | ❌ Niet |
|---|---|
| `f"Totaal: {bedrag:.2f}"` — duidelijk, compact, snel. | `"Totaal: " + str(bedrag)` — omslachtig, foutgevoelig bij opmaak. |
| F-strings voor eigen uitvoer. | `"%s kost %d" % (...)` — het oude procent-formaat: verouderd. |
| F-strings voor logberichten in klein script. | F-strings in **echte** logging: gebruik daar `logger.info("...", var)`. |

### `input()` gebruiken

| ✅ Wel | ❌ Niet |
|---|---|
| Voor kleine leerprogramma's en oefeningen. | Voor gevoelige invoer zoals wachtwoorden — gebruik later `getpass`. |
| Vraag altijd een duidelijke prompt met spatie op het einde. | Hardcodeer waarden die in de praktijk zouden veranderen (stel ze als invoer voor). |

## 6. 🔍 Code om te analyseren

Lees onderstaande code. Beantwoord voor uzelf:

1. Wat gebeurt er als de gebruiker `3` intypt?
2. Wat gebeurt er als de gebruiker `3,5` intypt met een komma?
3. Waarom staat er `float(input(...))` en niet `input(float(...))`?

```python
# voorbeelden/berekening.py
aantal_uren = float(input("Hoeveel uren heeft u gewerkt? "))
uurloon = 15.50
brutoloon = aantal_uren * uurloon
print(f"Brutoloon: {brutoloon:.2f} euro")
```

Controleer door uit te voeren:

```bash
uv run lessen/les-03-invoer-en-uitvoer/voorbeelden/berekening.py
```

## 7. ✏️ Oefeningen

### Oefening 1 — Begroetingskaart

Vraag naar de voornaam en naar de leeftijd van de gebruiker. Toon daarna in
één f-string een begroeting van de vorm:

```
Dag Sofie, u bent 34 jaar.
```

### Oefening 2 — Temperatuuromrekening

Vraag een temperatuur in °C en toon de waarde in °F. De formule is
`°F = °C × 9/5 + 32`. Rond het resultaat af op één decimaal met een f-string.

### Oefening 3 — Uitdaging: productbon

Vraag de gebruiker een productnaam, een aantal (geheel getal) en een
eenheidsprijs (kommagetal). Toon een nette bon zoals hieronder, met bedragen
op 2 decimalen en rechts uitgelijnd in een kolom van 8 tekens breed:

```
Product         : appelsap
Aantal          :        3
Prijs per stuk  :     2.40
Totaal          :     7.20
```

## 8. 📝 Samenvatting

- **`input(prompt)`** vraagt invoer aan de gebruiker en geeft een **string** terug.
- Zet om naar **`int()`** of **`float()`** als u een getal verwacht.
- **F-strings** (`f"..."`) laten u variabelen rechtstreeks in tekst zetten.
- Met `:.2f`, `:,.2f`, `:<10`, `:>10`, `:^10` bepaalt u **opmaak**.

## 9. ⏭️ Vooruitblik

U kan nu invoer opvragen en netjes tonen. In les 4 gaan we **rekenen** met
die invoer: rekenkundige operatoren, deling met rest, machtsverheffing en
de voorrangsregels.
