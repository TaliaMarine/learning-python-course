# Bijlage B — Best practices en verbeteringen

## 🎯 Wat leert u hier?

Tijdens de cursus hebben we bewust sommige dingen **vereenvoudigd** om u
niet te overweldigen. Deze bijlage toont per onderwerp wat u in een
echte werkomgeving beter doet en waarom.

Deze bijlage is **vrijblijvend**: alles wat u in de lessen geleerd heeft,
werkt. Maar de gewoontes hieronder maken uw code **veiliger**, **sneller
te onderhouden** en **samenwerkingsvriendelijker**.

## 1. Bestanden — altijd `with open(...)`

**In de cursus:** we gebruiken vanaf les 13 `with open(...)`.

**Waarom?** Oudere cursussen (en voorgangers van deze) gebruiken:

```python
bestand = open("x.txt", "r")
# ...
bestand.close()
```

Als er tussen die twee regels een fout optreedt, blijft het bestand
open. Dat kan:

- geheugen slurpen (handles lopen op);
- op Windows verhinderen dat u het bestand nog kan verplaatsen;
- een incomplete schrijfbewerking achterlaten.

**De oplossing:**

```python
with open("x.txt", "r", encoding="utf-8") as bestand:
    ...
# Hier is bestand gegarandeerd gesloten, zelfs bij een fout.
```

Voor elke resource die "open" en "dicht" moet (bestanden, netwerkverbindingen,
databases): gebruik `with`.

## 2. `encoding` altijd expliciet

```python
# ❌ mogelijk verschillend gedrag op Windows/macOS/Linux
with open("x.txt") as f:
    ...

# ✅ altijd hetzelfde
with open("x.txt", encoding="utf-8") as f:
    ...
```

Zonder expliciete `encoding` kiest Python een platformafhankelijke
standaard. Het werkt ... tot u uw script doorstuurt en het bij een collega
kapot gaat.

## 3. `eval()` — bijna nooit

**In oudere cursussen:** `eval(regel)` om een tekst als een uitdrukking uit
te voeren.

**Het probleem:** `eval` voert *willekeurige Python-code* uit. Als de tekst
uit een bestand of van een gebruiker komt, heeft u een ingang voor
aanvallen:

```python
eval("__import__('os').system('rm -rf /')")
```

**Alternatieven:**

| Doel | Veilige aanpak |
|---|---|
| Getal uit string | `int(tekst)`, `float(tekst)` |
| Literaal (lijst, dict, tuple) | `ast.literal_eval(tekst)` |
| Berekening van gebruiker | Zelf een mini-parser, of niet toelaten |

## 4. Uitzonderingen — specifiek en zinvol

```python
# ❌ vangt alles — ook uw bugs én KeyboardInterrupt
try:
    ...
except:
    ...

# ⚠️ beter, maar nog steeds breed
try:
    ...
except Exception:
    ...

# ✅ specifiek
try:
    ...
except (ValueError, KeyError) as fout:
    logger.warning("Ongeldig record: %s", fout)
```

**Fail fast** — laat een onverwachte fout liever **crashen** tijdens
ontwikkeling dan ze te verdoezelen. Elke `except` moet een antwoord geven
op de vraag: *"wat doe ik hier zinvol mee?"*.

## 5. Financiële berekeningen — `Decimal`

**In de cursus:** we rekenen met `float` omdat het bekend is.

**Het probleem:**

```python
>>> 0.1 + 0.2
0.30000000000000004
```

Floats zijn benaderingen. Voor geldbedragen kan dat u centen kosten.

**De oplossing:**

```python
from decimal import Decimal

btw = Decimal("0.21")
prijs = Decimal("19.95")
bruto = prijs * (1 + btw)   # exact, geen afrondingsfout
```

Merk op: de waarden worden als **string** aan `Decimal` gegeven, anders
erft u alsnog de float-onnauwkeurigheid.

## 6. Type hints — voor u én voor uw editor

```python
# cursus-stijl
def gemiddelde(getallen):
    return sum(getallen) / len(getallen)

# met type hints
def gemiddelde(getallen: list[float]) -> float:
    return sum(getallen) / len(getallen)
```

**Wat levert het op?**

- VS Code geeft betere autoaanvulling en detecteert fouten in de editor.
- Een tool als **mypy** of **pyright** kan een hele codebase doorlopen
  op type-inconsistenties.
- Uw code documenteert zichzelf.

**Niet verplicht**, maar in professionele codebases intussen de norm.

## 7. `logging` in plaats van `print` voor debug

```python
# ❌ werkt, maar vervuilt de uitvoer en is moeilijk uit te schakelen
print(f"Bereken brutoloon voor {uren} uur")

# ✅ kan aan/uit met één configuratielijn, heeft niveaus
import logging

logger = logging.getLogger(__name__)
logger.debug("Bereken brutoloon voor %s uur", uren)
```

**Logging-niveaus:** DEBUG, INFO, WARNING, ERROR, CRITICAL.
U stelt het niveau centraal in en ziet alles erboven. `print` kent die
luxe niet.

## 8. Hardgecodeerde waarden → constanten → configuratie

```python
# ❌ magisch getal — wat betekent 0.21?
bruto = netto * 1.21

# ✅ iets beter — duidelijk én één plek om aan te passen
BTW_TARIEF = 0.21
bruto = netto * (1 + BTW_TARIEF)

# ✅✅ nog beter — configuratie leefbaar buiten de code
import os

btw_tarief = float(os.environ.get("BTW_TARIEF", "0.21"))
```

Voor echte projecten: gebruik een `.env`-bestand met een pakket zoals
`python-dotenv`, of een configuratie-object per omgeving.

## 9. `open(...).read()` / `open(...).write()` — niet chainen

```python
# ❌ sluit het bestand nooit expliciet
tekst = open("x.txt").read()
open("y.txt", "w").write(tekst)
```

Dit werkt dankzij garbage collection — uiteindelijk. Maar tot dan heeft u
een open handle. Gebruik `with`, of de kortere `Path.read_text` /
`Path.write_text`:

```python
from pathlib import Path

tekst = Path("x.txt").read_text(encoding="utf-8")
Path("y.txt").write_text(tekst, encoding="utf-8")
```

## 10. Mutabele standaardwaarden — een klassieker

```python
# ❌ verraderlijk — de lijst wordt GEDEELD tussen aanroepen
def voeg_toe(item, lijst=[]):
    lijst.append(item)
    return lijst

print(voeg_toe("a"))   # ['a']
print(voeg_toe("b"))   # ['a', 'b']  ← verrassing!

# ✅
def voeg_toe(item, lijst=None):
    if lijst is None:
        lijst = []
    lijst.append(item)
    return lijst
```

Waarom? Standaardwaarden worden **één keer** geëvalueerd, bij het
definiëren van de functie. Een veranderlijke waarde (lijst, dict, set)
blijft daarna hangen.

## 11. List/dict/set comprehensions — leesbaar en snel

```python
# cursus-stijl
kwadraten = []
for i in range(10):
    kwadraten.append(i * i)

# idiomatische Python
kwadraten = [i * i for i in range(10)]
```

```python
# filter
even = [x for x in getallen if x % 2 == 0]

# dict
prijs_per_product = {p: prijs[p] for p in producten}

# set
unieke = {w.lower() for w in woorden}
```

Eenmaal gewoon, zijn comprehensions duidelijker **en** sneller dan een
`for`-lus met `append`.

## 12. Formatteren en linten — automatisch

Installeer eenmaal:

```bash
uv add --dev ruff
```

Gebruik:

```bash
uv run ruff format .       # formatteert alle Python-bestanden
uv run ruff check .        # meldt veelvoorkomende fouten
uv run ruff check . --fix  # corrigeert wat automatisch kan
```

Automatische opmaak betekent dat u nooit meer discussies heeft over
spaties of regellengte.

## 13. Tests — de logische volgende stap

Niet in deze cursus, maar wel in [`WHATSNEXT.md`](../WHATSNEXT.md). Één
regeltje om bij te onthouden:

> Een functie die u niet kan testen, is waarschijnlijk te groot of te
> sterk gekoppeld aan bijwerkingen.

Functies die **input nemen en iets teruggeven** (geen `print`, geen
bestand openen) zijn direct testbaar. Dat is één van de redenen waarom
`return` beter is dan `print` in rekenfuncties.

## 14. Samenvatting

| In de lessen | In productie |
|---|---|
| `open(...)` en `.close()` | `with open(...) as f:` |
| geen `encoding` | altijd `encoding="utf-8"` |
| `eval()` op tekst | `int()`, `float()`, `ast.literal_eval` |
| `except:` | specifieke `except Uitzondering:` |
| `float` voor geld | `Decimal` |
| geen type hints | type hints + `ruff`/`mypy` |
| `print` voor debug | `logging` |
| magische waarden | constanten of configuratie |
| `for` + `append` | list comprehensions |
| handmatige opmaak | `ruff format` |

Ga deze lijst niet overal in één keer toepassen — neem één gewoonte per
week en laat ze in uw vingers zakken. Na een paar maanden zijn ze vanzelf
wat u doet.
