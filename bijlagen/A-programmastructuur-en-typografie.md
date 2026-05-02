# Bijlage A — Programmastructuur en typografie

## 🎯 Wat leert u hier?

Tot nu toe heeft u kleine losse programma's geschreven. Deze bijlage laat
zien hoe u een **groter** programma netjes opbouwt — zodat het leesbaar,
onderhoudbaar en herbruikbaar blijft.

## 1. De klassieke opbouw van een Python-bestand

Een goed gestructureerd bestand volgt steevast dezelfde volgorde:

```python
"""Korte beschrijving van wat dit bestand doet.

Eventueel wat meer uitleg op volgende regels.
"""

# 1. Standaardbibliotheek-imports
from datetime import date
from pathlib import Path

# 2. Externe pakketten (indien aanwezig)
# import pandas as pd

# 3. Eigen modules
# from hulpmiddelen import groet

# 4. Constanten (ALLES IN HOOFDLETTERS)
BTW_TARIEF = 0.21
STANDAARD_MAP = Path("data")


# 5. Functiedefinities
def bereken_bruto(netto):
    """Geeft het brutobedrag inclusief btw."""
    return netto * (1 + BTW_TARIEF)


def groet(naam):
    """Geeft een persoonlijke begroeting terug."""
    return f"Hallo, {naam}!"


# 6. Het hoofdprogramma
def main():
    """Start hier — het eigenlijke programma."""
    print(groet("wereld"))
    print(f"Bruto van 100: {bereken_bruto(100):.2f}")


# 7. De klassieke voorwaarde voor het aanroepen
if __name__ == "__main__":
    main()
```

## 2. Waarom `if __name__ == "__main__":`

Python zet in elk bestand een speciale variabele `__name__`. Die krijgt:

- de waarde `"__main__"` als het bestand **rechtstreeks** wordt uitgevoerd
  (bv. `uv run mijn_script.py`);
- de naam van de module als het **geïmporteerd** wordt vanuit een ander
  bestand.

Dankzij de `if`-constructie kan u van hetzelfde bestand:

- een uitvoerbaar script maken;
- én een module waar andere bestanden functies uit importeren,

**zonder** dat uw `main()` automatisch afgaat bij het importeren.

```mermaid
flowchart LR
    R["uv run script.py"] --> G["Python laadt bestand<br/>__name__ = '__main__'"]
    G --> M["main() wordt uitgevoerd"]

    I["from script import groet"] --> H["Python laadt bestand<br/>__name__ = 'script'"]
    H --> S["main() wordt NIET uitgevoerd<br/>enkel functiedefinities ingelezen"]
```

## 3. PEP 8 in het kort

PEP 8 is **de** stijlgids voor Python. U hoeft het document niet uit het
hoofd te kennen — de regels die u dagelijks gebruikt, staan hieronder.

### Inspringing

- **4 spaties** per niveau.
- **Nooit** tabs en spaties door elkaar.
- VS Code met de Python-extensie doet dat vanzelf goed.

### Regellengte

- Maximaal **79 à 99 karakters** per regel.
- Moderne conventie (via `ruff format`): **88**.

### Lege regels

- **2** lege regels tussen functies en klassen op topniveau.
- **1** lege regel tussen methoden in een klasse (later).
- Gebruik lege regels binnen een functie om logische blokken te
  scheiden — spaarzaam.

### Naamgeving

| Type | Stijl | Voorbeeld |
|---|---|---|
| Variabele | `snake_case` | `aantal_klanten` |
| Functie | `snake_case` | `bereken_bruto` |
| Constante | `UPPER_SNAKE_CASE` | `BTW_TARIEF` |
| Klasse (later) | `CamelCase` | `Klant` |
| Module | `kort_snake_case` | `hulpmiddelen.py` |

### Haakjes en spaties

```python
# ✅ goed
if x == 5:
    totaal = prijs + btw
functie(arg_1, arg_2)

# ❌ slecht
if x==5 :
    totaal=prijs+btw
functie( arg_1 ,arg_2 )
```

- Geen spatie **binnen** haakjes.
- Wel spatie **rondom** operatoren.
- Wel spatie **na** een komma.

### Imports

- Elk op een eigen regel.
- In drie groepen (standaard, extern, eigen), gescheiden door één lege
  regel.
- Alfabetisch binnen elke groep.

```python
import csv
import os
from datetime import date

import pandas as pd

from hulpmiddelen import groet
```

### String-aanhalingstekens

Zowel `'` als `"` mag. **Wees consistent** binnen een project. De meeste
moderne formatters kiezen dubbele aanhalingstekens als standaard.

## 4. Commentaar

Het onderscheid:

- **Commentaar** (`#`) — voor de lezer van de code. Niet uitgevoerd.
- **Docstring** (`"""..."""`) — verbonden aan een module, functie of klasse.
  Kan opgevraagd worden via `help()` of tools zoals **Sphinx**.

### Regel voor commentaar

> Leg **waarom** uit, niet **wat**.

```python
# ❌ ruis — de code zegt al wat er gebeurt
teller = 0              # teller initialiseren op 0

# ✅ nuttig — legt de reden uit
# Skip de header-regel uit de CSV; de echte data begint daaronder.
volgende(bestand)
```

### Docstrings

Voor elke functie die niet triviaal is: een docstring van één regel volstaat
vaak. Bij langere functies:

```python
def normaliseer(tekst):
    """Zet een stuk tekst om naar gestandaardiseerde woordenreeks.

    Stappen:
    - zet om naar lowercase
    - verwijdert leestekens
    - splitst op witruimte
    Geeft een lijst van woorden terug.
    """
    ...
```

## 5. Typografie — kleine dingen die veel schelen

### Getallen

- Python staat **underscores** toe als duizendtalscheiding: `1_000_000`.
- In f-strings kan u `{:,}` gebruiken: `f"{bedrag:,.2f}"`.

### Woordkeuze in variabelen

| ✅ Duidelijk | ❌ Vaag |
|---|---|
| `aantal_klanten` | `n` |
| `prijs_per_stuk` | `p` |
| `geldig_e_mail_adres` | `x` |
| `verwerkt` | `flag` |

Uitzonderingen: `i`, `j`, `k` mogen als lusteller; `x`, `y`, `z` voor
coördinaten; `f` voor een bestandshandle binnen `with open(...) as f:`.

### Een bool heet als een vraag

```python
# ✅
is_student = True
heeft_toegang = False
mag_bewerken = True

# ❌
student = True        # is 'student' een naam of een bool?
```

## 6. Structuur van een project

Zodra een programma uit meer dan één bestand bestaat, houdt u aan:

```
mijn_project/
├── pyproject.toml           # uv / pip config
├── README.md                # wat doet het project?
├── src/
│   └── mijn_project/
│       ├── __init__.py
│       ├── hulpmiddelen.py
│       └── hoofd.py
├── data/                    # invoergegevens (niet in git als ze groot zijn)
└── tests/                   # tests (later)
```

## 7. Samenvatting

- Één vaste structuur per bestand: docstring, imports, constanten,
  functies, `main()`, `if __name__ == "__main__":`.
- **PEP 8** is uw kompas; `ruff format` past het automatisch toe.
- Commentaar legt **waarom** uit, niet **wat**.
- Duidelijke namen en consistente opmaak zijn goedkoop en leveren veel op.

Veel sneller dan een formatter kan niemand dit toepassen — laat de editor
het werk doen, en blijf leesbaar.
