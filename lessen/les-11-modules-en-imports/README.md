# Les 11 — Modules en imports

## 🎯 Leerdoelen

Na deze les kan u:

- uitleggen wat een **module** is en waarom Python er mee werkt;
- code uit de **standaardbibliotheek** gebruiken met **`import`**;
- de vier schrijfwijzen van import uit elkaar houden;
- de modules **`random`**, **`math`**, **`datetime`**, **`statistics`** en
  **`pathlib`** toepassen;
- uw eigen code over **meerdere bestanden** verdelen.

## 1. Wat is een module?

Een **module** is een bestand met Python-code dat u in een ander bestand
kan gebruiken. Python wordt geleverd met een uitgebreide
**standaardbibliotheek** — honderden modules die u "gratis" kan
aanspreken. Later installeert u externe pakketten met `uv add` — maar dat
is voorlopig voor later.

## 2. Importeren, in vier stijlen

### 2.1 De hele module importeren

```python
import math

print(math.pi)             # 3.141592653589793
print(math.sqrt(2))        # 1.4142135623730951
```

De namen blijven *binnen* `math.` — dat is duidelijk maar soms langdradig.

### 2.2 Specifieke namen importeren

```python
from math import pi, sqrt

print(pi)
print(sqrt(2))
```

Korter, maar u ziet niet meer dat `pi` uit `math` komt.

### 2.3 Met een alias

```python
import statistics as stats

print(stats.mean([1, 2, 3, 4]))
```

Handig voor lange modulenamen (`import pandas as pd` ziet u later overal).

### 2.4 Alles in één keer — **niet doen**

```python
from math import *    # ❌
```

Dit sleept alle namen mee, u weet niet meer waar iets vandaan komt en u
loopt het risico bestaande namen te overschrijven.

**Aanbeveling:** gebruik 2.1 (`import module`) of 2.2 (`from module import x`)
bewust, en 2.3 enkel voor afkortingen die conventie zijn.

## 3. `random` — toevalsgetallen

```python
import random

random.randint(1, 6)         # geheel getal tussen 1 en 6 (inclusief)
random.random()              # float tussen 0.0 en 1.0
random.choice(["kop", "munt"])
random.shuffle([1, 2, 3, 4]) # lijst in-place door elkaar gooien
random.sample(range(100), 5) # 5 unieke willekeurige getallen 0..99
```

### Reproduceerbaarheid

Voor leeroefeningen en tests is het vaak nuttig dat de "willekeur"
**voorspelbaar** is:

```python
import random

random.seed(42)
print(random.randint(1, 100))   # altijd dezelfde waarde bij seed=42
```

## 4. `math` en `statistics`

### `math`

```python
import math

math.sqrt(16)         # 4.0
math.floor(3.7)       # 3
math.ceil(3.2)        # 4
math.log(100, 10)     # 2.0
math.pi, math.e
```

### `statistics`

```python
import statistics

metingen = [18.2, 19.0, 21.5, 17.8, 20.1]

statistics.mean(metingen)
statistics.median(metingen)
statistics.stdev(metingen)    # standaardafwijking
```

Voor eenvoudige gegevensverwerking hoeft u niet meteen naar `pandas` of
`numpy` — `statistics` volstaat vaak.

## 5. `datetime` — data en tijden

```python
from datetime import datetime, date, timedelta

nu = datetime.now()
vandaag = date.today()
gisteren = vandaag - timedelta(days=1)
volgende_week = vandaag + timedelta(weeks=1)

print(vandaag.isoformat())           # 2026-05-02
print(nu.strftime("%d/%m/%Y %H:%M")) # 02/05/2026 14:30
```

### Een datum parsen uit tekst

```python
gebouwd = datetime.strptime("2026-05-02", "%Y-%m-%d")
```

`strptime` verwacht exact de opgegeven indeling. Loopt dat mis, krijgt u
een `ValueError` — in les 12 vangt u die netjes op.

## 6. `pathlib` — bestandspaden

Moderne manier om met paden te werken. Werkt op Windows, macOS en Linux.

```python
from pathlib import Path

hier = Path(__file__).parent
data_map = hier / "data"
bestand = data_map / "metingen.csv"

print(bestand)              # .../data/metingen.csv
print(bestand.exists())
print(bestand.suffix)       # '.csv'
print(bestand.stem)         # 'metingen'

data_map.mkdir(exist_ok=True)        # maak map aan indien nog niet aanwezig
```

U gebruikt `/` om paden op te bouwen — ook op Windows. Pathlib zet dat zelf
om naar de juiste scheidingstekens. `pathlib` komt terug in les 13.

## 7. Uw eigen modules

Een **eigen module** is niets anders dan een `.py`-bestand naast uw hoofdprogramma.

Stel, u heeft twee bestanden in dezelfde map:

```python
# bestandstructuur:
#   hulpmiddelen.py
#   hoofd.py
```

```python
# hulpmiddelen.py
def groet(naam):
    return f"Hallo, {naam}!"
```

```python
# hoofd.py
from hulpmiddelen import groet

print(groet("Sofie"))
```

U roept uit de map met beide bestanden op:

```bash
uv run hoofd.py
```

> **Let op voor deze cursus.** Omdat lessen onder `lessen/les-.../...` staan,
> blijven imports binnen dezelfde submap gemakkelijkst. Zie
> [`voorbeelden/`](voorbeelden/) voor een werkend voorbeeld.

### De `if __name__ == "__main__":`-regel

Als u een module ook als script wil kunnen draaien, maar niet automatisch
bij het importeren, gebruikt u:

```python
def groet(naam):
    return f"Hallo, {naam}!"


if __name__ == "__main__":
    print(groet("wereld"))
```

`__name__` is een speciale variabele die Python u geeft. Bij rechtstreeks
uitvoeren krijgt ze de waarde `"__main__"`; bij importeren de modulenaam.
Meer over deze conventie leest u in **bijlage A**.

## 8. Wanneer wel, wanneer niet

### Importstijl kiezen

| ✅ Wel | ❌ Niet |
|---|---|
| `import math` + `math.sqrt` — duidelijk. | `from math import *` — verbergt herkomst. |
| `from datetime import date` voor één veelgebruikte naam. | Dertig losse `from ... import ...` boven elkaar. |
| `import pandas as pd` (conventie). | Zelf een alias verzinnen voor standaardmodules. |

### Wat in een module steken?

| ✅ Wel in een module | ❌ Niet in een module |
|---|---|
| Verwante functies (bv. alles rond datums). | Losse kleine functies die maar op één plek worden gebruikt. |
| Constanten die u elders opnieuw nodig heeft. | Grote stukken scriptlogica die per run anders zijn. |

## 9. 🔍 Code om te analyseren

```python
# voorbeelden/verjaardagen.py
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
```

Vragen:

1. Welke rol speelt de tuple-vergelijking `(maand, dag) >= (maand, dag)`?
2. Waarom trekken we één jaar af als ze nog niet verjaard is?
3. Hoe zou u een lijst maken van wie **deze maand** verjaart?

Uitvoeren:

```bash
uv run lessen/les-11-modules-en-imports/voorbeelden/verjaardagen.py
```

## 10. ✏️ Oefeningen

### Oefening 1 — Dobbelsteen

Gebruik `random` om 10 keer met een dobbelsteen te werpen. Druk de
resultaten af én het aantal keer dat elk getal verscheen.

### Oefening 2 — Pythagoras

Vraag twee rechthoekszijden (floats). Bereken de schuine zijde met
`math.sqrt`. Rond af op 2 decimalen.

### Oefening 3 — Uitdaging: leeftijd in dagen

Vraag de gebruiker naar een geboortedatum in de vorm `jjjj-mm-dd`. Bereken
en druk af:

- Leeftijd in hele jaren.
- Leeftijd in dagen (gebruik `(date.today() - geboortedatum).days`).
- Dag van de week van de geboortedatum in het Nederlands.

Tip: gebruik de lijst `["maandag", "dinsdag", ..., "zondag"]` en
`geboortedatum.weekday()`.

## 11. 📝 Samenvatting

- Een **module** is een `.py`-bestand met herbruikbare code.
- Met **`import`** krijgt u toegang tot andermans (of uw eigen) functies.
- `random`, `math`, `statistics`, `datetime`, `pathlib` zijn uw dagelijkse
  gereedschapskist.
- Vermijd `from module import *`.
- **`if __name__ == "__main__":`** scheidt "als script uitgevoerd" van
  "als module geïmporteerd".

## 12. ⏭️ Vooruitblik

Echte invoer is zelden perfect: de gebruiker typt iets fout, het bestand
ontbreekt, de netwerkverbinding valt weg. In les 12 leert u dat netjes
opvangen met **`try` / `except`**.
