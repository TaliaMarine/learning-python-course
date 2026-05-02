# Les 13 — Bestanden lezen en schrijven

## 🎯 Leerdoelen

Na deze les kan u:

- tekstbestanden openen in verschillende **modes** (`r`, `w`, `a`);
- **`with open(...) as f:`** gebruiken om het bestand automatisch te sluiten;
- bestanden **regel per regel** en in één geheel lezen;
- regels schrijven met `.write()` en `.writelines()`;
- een eenvoudig **CSV-bestand** inlezen en schrijven met de `csv`-module;
- paden correct samenstellen met **`pathlib`**.

## 1. Waarom bestanden?

Invoer via `input()` is prima voor kleine oefeningen, maar in de praktijk
komen gegevens uit **bestanden**: CSV-exports, logbestanden, tekstdumps.
Bestanden **blijven bestaan** nadat uw programma eindigt — een tweede
geheugen voor uw programma.

## 2. Een bestand openen met `open`

De eenvoudigste vorm:

```python
bestand = open("metingen.txt", "r")
inhoud = bestand.read()
bestand.close()
```

- Het eerste argument is het **pad** naar het bestand.
- Het tweede is de **mode**: `r` voor *read*, `w` voor *write*, `a` voor
  *append*.
- **Vergeet niet te sluiten** — anders blijft het bestand bezet.

### De betere manier: `with`

De bovenstaande vorm heeft een probleem: als er tussen `open` en `close`
een fout optreedt, blijft het bestand open. De **oplossing** is een
**context manager** met `with`. Die zorgt dat het bestand **altijd**
gesloten wordt, ook bij een fout.

```python
with open("metingen.txt", "r", encoding="utf-8") as bestand:
    inhoud = bestand.read()

# Hier buiten is bestand automatisch gesloten.
print(inhoud)
```

**Vanaf hier gebruiken we altijd `with`.**

### Waarom `encoding="utf-8"`?

Tekst wordt op schijf opgeslagen als **bytes**. `utf-8` is de wereldwijde
standaard die werkt met alle tekens, ook é, ç, €. Zonder expliciete
`encoding` kiest Python een standaard die op Windows anders kan zijn —
met rare karakters tot gevolg. **Geef de encoding altijd op.**

## 3. De modes

| Mode | Betekenis | Bestaat bestand niet | Bestaat bestand wel |
|---|---|---|---|
| `"r"` | Lezen | `FileNotFoundError` | Inhoud lezen |
| `"w"` | Schrijven | Wordt aangemaakt | **Leeggemaakt** en overschreven |
| `"a"` | Toevoegen (append) | Wordt aangemaakt | Nieuwe inhoud achter bestaande |
| `"x"` | Exclusief aanmaken | Wordt aangemaakt | `FileExistsError` |

Mode `"r"` is de standaard — u mag ze weglaten.

## 4. Lezen — drie manieren

### 4.1 Alles in één keer

```python
with open("metingen.txt", encoding="utf-8") as f:
    tekst = f.read()
```

Handig voor kleine bestanden.

### 4.2 Als lijst van regels

```python
with open("metingen.txt", encoding="utf-8") as f:
    regels = f.readlines()
```

Elke regel eindigt op `"\n"`. Gebruik `.strip()` om die eraf te halen.

### 4.3 Regel per regel (aanbevolen voor grote bestanden)

```python
with open("metingen.txt", encoding="utf-8") as f:
    for regel in f:
        print(regel.rstrip("\n"))
```

U doorloopt het bestand als een `for`-lus. Geheugenefficiënt, zelfs voor
grote logbestanden.

## 5. Schrijven

```python
with open("uitvoer.txt", "w", encoding="utf-8") as f:
    f.write("Eerste regel\n")
    f.write("Tweede regel\n")
```

Let op: u moet zelf `\n` toevoegen — `write` plaatst geen regelscheidingen.

Voor een lijst van regels:

```python
regels = ["appel\n", "peer\n", "kers\n"]
with open("fruit.txt", "w", encoding="utf-8") as f:
    f.writelines(regels)
```

Regels achtertoe aanvullen:

```python
with open("logboek.txt", "a", encoding="utf-8") as f:
    f.write("Nieuwe gebeurtenis\n")
```

## 6. `pathlib` herbezocht

Voor paden gebruikt u `pathlib` (les 11). Eén groot voordeel:
platformonafhankelijkheid.

```python
from pathlib import Path

map_data = Path(__file__).parent / "data"
map_data.mkdir(exist_ok=True)

bestand = map_data / "metingen.txt"

# Directe helpers:
bestand.write_text("Eenvoudig!\n", encoding="utf-8")
tekst = bestand.read_text(encoding="utf-8")
```

`read_text` en `write_text` zijn kortere varianten voor kleine bestanden.
Voor regel-per-regel of voor grote bestanden blijft `with open(...)` beter.

## 7. CSV-bestanden

Een **CSV** (*Comma-Separated Values*) bestand is platte tekst waarbij
velden van elkaar gescheiden zijn door een komma (of puntkomma).
Python heeft daar een eigen module voor: `csv`.

### Lezen

Voorbeeldbestand `data/metingen.csv`:

```
datum,temperatuur,regen_mm
2026-05-01,18.2,0.0
2026-05-02,19.0,1.5
2026-05-03,21.5,0.0
```

```python
import csv
from pathlib import Path

bestand = Path(__file__).parent / "data" / "metingen.csv"

with open(bestand, encoding="utf-8", newline="") as f:
    lezer = csv.DictReader(f)
    for rij in lezer:
        print(rij["datum"], "->", rij["temperatuur"])
```

`csv.DictReader` geeft elke rij terug als een **dictionary**, met de
kolomnamen uit de eerste regel als sleutels.

> **Detail.** Geef `newline=""` mee bij CSV om platformverschillen op
> regels te vermijden. De `csv`-module vraagt er expliciet om.

### Schrijven

```python
import csv

rijen = [
    {"naam": "Sofie", "score": 87},
    {"naam": "Jan", "score": 64},
    {"naam": "Rudi", "score": 92},
]

with open("scores.csv", "w", encoding="utf-8", newline="") as f:
    schrijver = csv.DictWriter(f, fieldnames=["naam", "score"])
    schrijver.writeheader()
    schrijver.writerows(rijen)
```

## 8. Wanneer wel, wanneer niet

### Lezen in één keer versus regel per regel

| ✅ In één keer (`read` / `readlines`) | ✅ Regel per regel |
|---|---|
| Klein bestand, u wil erover springen. | Groot bestand — efficiënt qua geheugen. |
| U moet de tekst als geheel verwerken. | U verwerkt elke regel onafhankelijk. |

### `open` versus `pathlib.read_text`

| ✅ `with open(...)` | ✅ `Path.read_text()` |
|---|---|
| Groot bestand, regel-per-regel. | Kort bestand, u heeft de volledige tekst in één keer. |
| Samen met `csv` of andere modules die een bestandshandle verwachten. | Snel iets wegschrijven of inlezen zonder context. |

### `eval()` — **niet** doen

In sommige oude cursussen ziet u:

```python
regel = "3 + 4"
print(eval(regel))       # 7
```

Dat werkt, maar voert **elke** Python-uitdrukking uit de tekst uit. Als de
tekst uit een bestand of van een gebruiker komt, heeft u een groot
veiligheidslek. Zie **bijlage B** voor veilige alternatieven (`int()`,
`float()`, `ast.literal_eval`).

### Paden

| ✅ Wel | ❌ Niet |
|---|---|
| Samenstellen met `pathlib.Path(...)/...`. | Hardgecodeerde `"C:\\Users\\ik\\..."` of `/home/ik/...`. |
| Uw eigen bestand lokaliseren via `Path(__file__).parent`. | Ervan uitgaan dat het huidige werkpad correct is. |

## 9. 🔍 Code om te analyseren

Kijk naar het voorbeeld:

- Databestand: [`voorbeelden/data/metingen.csv`](voorbeelden/data/metingen.csv)
- Code: [`voorbeelden/analyseer_metingen.py`](voorbeelden/analyseer_metingen.py)

```python
# voorbeelden/analyseer_metingen.py
import csv
from pathlib import Path

bron = Path(__file__).parent / "data" / "metingen.csv"

temperaturen = []
with open(bron, encoding="utf-8", newline="") as f:
    lezer = csv.DictReader(f)
    for rij in lezer:
        temperaturen.append(float(rij["temperatuur"]))

gemiddelde = sum(temperaturen) / len(temperaturen)
print(f"Aantal dagen   : {len(temperaturen)}")
print(f"Gemiddelde     : {gemiddelde:.1f} °C")
print(f"Maximum        : {max(temperaturen):.1f} °C")
print(f"Minimum        : {min(temperaturen):.1f} °C")
```

Vragen:

1. Waarom zetten we elke `rij["temperatuur"]` om met `float()`?
2. Wat gebeurt er als het bestand ontbreekt? Hoe zou u dat netjes vangen?
3. Hoe zou u ook de **totale neerslag** erbij berekenen?

Uitvoeren:

```bash
uv run lessen/les-13-bestanden/voorbeelden/analyseer_metingen.py
```

## 10. ✏️ Oefeningen

### Oefening 1 — Woorden tellen

Schrijf een programma dat het tekstbestand
[`oefeningen/data/citaat.txt`](oefeningen/data/citaat.txt) inleest en het
aantal regels, woorden en karakters afdrukt.

### Oefening 2 — Logboek bijhouden

Schrijf een programma dat telkens u het uitvoert één regel toevoegt aan
`oefeningen/output/logboek.txt` in het formaat `JJJJ-MM-DD HH:MM - <boodschap>`.
De boodschap vraagt u aan de gebruiker.

### Oefening 3 — Uitdaging: CSV filteren

Gegeven `oefeningen/data/verkopen.csv` met kolommen `datum,product,aantal,prijs`.
Lees het bestand in en schrijf een nieuw bestand
`oefeningen/output/grote_verkopen.csv` met alleen de rijen waarvoor
`aantal * prijs > 50`. Vergeet de header niet.

## 11. 📝 Samenvatting

- Gebruik **`with open(...) as f:`** — dan sluit het bestand vanzelf.
- Geef altijd **`encoding="utf-8"`** mee bij tekstbestanden.
- Modes: **`r`** lezen, **`w`** overschrijven, **`a`** aanvullen.
- Voor CSV: **`csv.DictReader`** en **`csv.DictWriter`**.
- Voor paden: **`pathlib.Path`**.
- **Gebruik `eval()` niet** op tekst uit externe bronnen.

## 12. ⏭️ Vooruitblik

In les 14 leert u hoe u **fouten opspoort** in uw eigen code, niet met
`print` maar met de **debugger** van VS Code — de beste manier om uw
programma stap voor stap te volgen.
