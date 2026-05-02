# Les 12 — Fouten en uitzonderingen

## 🎯 Leerdoelen

Na deze les kan u:

- het verschil uitleggen tussen **syntaxisfouten**, **logische fouten** en
  **uitzonderingen**;
- de veelvoorkomende uitzonderingen herkennen: `ValueError`,
  `ZeroDivisionError`, `TypeError`, `IndexError`, `KeyError`,
  `FileNotFoundError`;
- een risicovol stuk code afschermen met **`try` / `except`**;
- de clausules **`else`** en **`finally`** gebruiken;
- zelf een uitzondering opgooien met **`raise`**;
- bewust kiezen wanneer u een fout **wel** en wanneer u ze **niet** vangt.

## 1. Drie soorten fouten

```mermaid
flowchart TB
    F["Fout"] --> S["Syntaxisfout"]
    F --> L["Logische fout"]
    F --> R["Runtime-fout (uitzondering)"]
    S -->|Python start zelfs niet| S1["Typefout, ontbrekende `:`, verkeerde inspringing"]
    L -->|Geen foutmelding| L1["Programma draait, maar geeft verkeerd resultaat"]
    R -->|Python stopt met een traceback| R1["Delen door nul, bestand ontbreekt, verkeerde invoer, ..."]
```

- **Syntaxisfouten** lost u op vóór u uitvoert (VS Code helpt).
- **Logische fouten** ontdekt u door te **testen** en te **debuggen** (les 14).
- **Uitzonderingen** ontstaan tijdens het uitvoeren. Die zijn het
  onderwerp van deze les.

## 2. Een uitzondering zien

```python
getal = int(input("Geef een geheel getal: "))
print(100 / getal)
```

Als de gebruiker `nul` typt, krijgt u een `ZeroDivisionError`. Als hij
`abc` typt, een `ValueError`. Als u dat niet opvangt, stopt uw programma
met een **traceback**:

```
Traceback (most recent call last):
  File "...", line 2, in <module>
    print(100 / getal)
ZeroDivisionError: division by zero
```

Lees een traceback **van onder naar boven**: de laatste regel zegt *wat*
er misging, de lijnen erboven waar.

## 3. `try` / `except`

```python
try:
    getal = int(input("Geef een geheel getal: "))
    print(100 / getal)
except ValueError:
    print("Dat was geen geheel getal.")
except ZeroDivisionError:
    print("Delen door nul gaat niet.")
```

De regels:

- Plaats het **risicovolle** stuk in `try`.
- Per te verwachten uitzondering één `except`.
- Python gaat van boven naar beneden en kiest de **eerste** passende.

### Meerdere types in één `except`

```python
try:
    ...
except (ValueError, ZeroDivisionError) as fout:
    print(f"Ongeldige invoer: {fout}")
```

### `else` — "het ging goed"

Code die enkel mag draaien **als er geen fout optrad**:

```python
try:
    getal = int(input("Geef een geheel getal: "))
except ValueError:
    print("Dat was geen geheel getal.")
else:
    print(f"U typte {getal}.")
```

Waarom? Als u die `print` in de `try` zet, zou een fout in de `print` ook
in de `except` belanden — en u wil alleen invoerfouten vangen.

### `finally` — "hoe dan ook"

Code die **altijd** draait, of er nu een fout was of niet. Klassiek
gebruikt om middelen op te ruimen (les 13).

```python
try:
    ...
except ...:
    ...
finally:
    print("Einde.")
```

## 4. Specifieke uitzonderingen in één oogopslag

| Uitzondering | Wanneer typisch? |
|---|---|
| `ValueError` | Een waarde past niet bij de bewerking — bv. `int("abc")`. |
| `TypeError` | Het **type** past niet — bv. `"3" + 5`. |
| `ZeroDivisionError` | Delen of modulo door nul. |
| `IndexError` | Index buiten het bereik van een lijst/string. |
| `KeyError` | Sleutel niet in dictionary. |
| `FileNotFoundError` | Bestand bestaat niet. |
| `PermissionError` | Geen rechten op het bestand. |

## 5. Zelf een fout opgooien

Wanneer u zelf een ongeldige situatie **detecteert**, is het beter
duidelijk te zijn:

```python
def vierkantswortel(x):
    if x < 0:
        raise ValueError("Kan geen wortel van een negatief getal nemen.")
    return x ** 0.5
```

De aanroeper van uw functie kan dan zelf kiezen wat te doen.

## 6. Een vangpatroon voor invoer

Een klassieker: vraag de gebruiker herhaaldelijk tot de invoer klopt.

```python
while True:
    try:
        getal = int(input("Geef een geheel getal: "))
    except ValueError:
        print("Ongeldige invoer, probeer opnieuw.")
        continue
    if getal <= 0:
        print("Moet positief zijn.")
        continue
    break

print(f"U koos {getal}.")
```

Dit patroon ziet u overal waar mensen gegevens intypen.

## 7. Wanneer wel, wanneer niet

### Wanneer wél vangen?

| ✅ Wel | ❌ Niet |
|---|---|
| Fouten die **voorzienbaar** zijn (gebruiker typt iets fout, bestand ontbreekt). | Alle uitzonderingen in één `except:` — u verbergt echte programmeerfouten. |
| Wanneer u een zinvolle **actie** heeft: hertypen, standaardwaarde, loggen. | "Gewoon om geen foutmelding te krijgen" — dat is verdoezelen. |
| Op het **laagste** niveau waar u herstel kan doen. | Helemaal **bovenaan** als vangnet zonder doel. |

### Bare `except:` — niet doen

```python
try:
    ...
except:        # ❌ vangt zelfs KeyboardInterrupt
    ...
```

Minstens `except Exception:` — of nog beter, het **specifieke** type.

### Fail fast

In veel gevallen is het **niet** vangen de beste keuze. Een **onverwachte**
fout die u toch probeert te verhullen, geeft later erger resultaat dan een
duidelijke crash tijdens de ontwikkeling. Zie **bijlage B**.

## 8. 🔍 Code om te analyseren

```python
# voorbeelden/validatie.py
def vraag_positief_geheel(prompt):
    while True:
        try:
            waarde = int(input(prompt))
        except ValueError:
            print("  -> geen geheel getal")
            continue
        if waarde <= 0:
            print("  -> moet strikt positief zijn")
            continue
        return waarde


aantal = vraag_positief_geheel("Hoeveel items? ")
prijs = vraag_positief_geheel("Prijs per stuk (euro, geheel)? ")
print(f"Totaal: {aantal * prijs} euro")
```

Vragen:

1. Welke waarden worden afgewezen? (Probeer `"abc"`, `"-3"`, `"0"`, `"5"`.)
2. Waarom staat `continue` in de `except` én in de `if`?
3. Wat is het voordeel van de logica in een aparte functie te zetten?

Uitvoeren:

```bash
uv run lessen/les-12-fouten-en-uitzonderingen/voorbeelden/validatie.py
```

## 9. ✏️ Oefeningen

### Oefening 1 — Veilige deling

Schrijf een programma dat twee getallen vraagt en hun deling toont. Vang
zowel `ValueError` als `ZeroDivisionError` op met een gepaste boodschap.

### Oefening 2 — Tot het klopt

Vraag een percentage (float). Herhaal tot de invoer in het interval
**[0, 100]** ligt. Gebruik `while True` + `try`/`except` + `continue`/`break`.

### Oefening 3 — Uitdaging: leeftijd inlezen

Schrijf de functie `vraag_leeftijd()` die herhaaldelijk vraagt tot de
invoer:

- een geheel getal is;
- positief is;
- kleiner dan 130.

Gooi zelf een duidelijke `ValueError` op als de leeftijd 130 of meer is,
en vang ze onmiddellijk in dezelfde lus op met een duidelijke melding.
Geef de correcte leeftijd terug.

## 10. 📝 Samenvatting

- **Uitzonderingen** zijn fouten die *tijdens* de uitvoering optreden.
- Met **`try`/`except`** vangt u ze op. `else` en `finally` vullen aan.
- Vang enkel wat u **kan** of **wil** herstellen; laat echte bugs gerust
  crashen tijdens ontwikkeling.
- Met **`raise`** gooit u zelf een passende uitzondering op.

## 11. ⏭️ Vooruitblik

In les 13 gebruikt u `try`/`except` om echte **bestanden** veilig te
lezen en te schrijven — en leert u waarom `with open(...)` de norm is.
