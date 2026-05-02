# Les 7 — Werken met tekst

## 🎯 Leerdoelen

Na deze les kan u:

- karakters en deelstukken uit een string halen met **indexering** en
  **slicing**;
- veelgebruikte **stringmethoden** toepassen: `lower`, `upper`, `strip`,
  `replace`, `split`, `join`, `startswith`, `endswith`, `in`;
- `len()` gebruiken om de lengte van een string op te vragen;
- escape-sequences (`\n`, `\t`, `\\`) herkennen;
- begrijpen dat strings **onveranderlijk** zijn en dat methoden een
  **nieuwe** string teruggeven.

## 1. Een string is een reeks karakters

```python
tekst = "Python"
print(len(tekst))   # 6
```

Elk karakter heeft een positie, de **index**. Net als bij `range` begint
Python te tellen bij **0**.

| Karakter | `P` | `y` | `t` | `h` | `o` | `n` |
|---|---|---|---|---|---|---|
| Positieve index | 0 | 1 | 2 | 3 | 4 | 5 |
| Negatieve index | -6 | -5 | -4 | -3 | -2 | -1 |

```python
tekst = "Python"
print(tekst[0])    # P
print(tekst[5])    # n
print(tekst[-1])   # n
print(tekst[-2])   # o
```

## 2. Slicing — een deelstring nemen

De notatie `tekst[start:stop]` geeft u de karakters **van `start` tot en
met `stop - 1`**.

```python
tekst = "Python"
print(tekst[0:3])   # Pyt
print(tekst[2:5])   # tho
print(tekst[:3])    # Pyt   — van begin
print(tekst[3:])    # hon   — tot einde
print(tekst[-3:])   # hon   — laatste drie
```

Met een derde waarde krijgt u een **stap**:

```python
print(tekst[::2])   # Pto     — elk 2e karakter
print(tekst[::-1])  # nohtyP  — omgekeerde volgorde
```

## 3. Strings zijn onveranderlijk

U kan geen karakter vervangen via de index:

```python
tekst = "Python"
tekst[0] = "J"     # TypeError!
```

Stringmethoden **maken een nieuwe string** en laten het origineel intact.
Als u de nieuwe waarde wil bewaren, moet u ze **opnieuw toekennen**:

```python
tekst = "python"
tekst = tekst.upper()
print(tekst)    # PYTHON
```

## 4. De meest gebruikte stringmethoden

### Hoofdletters / kleine letters

```python
"Python".upper()    # 'PYTHON'
"Python".lower()    # 'python'
"python".title()    # 'Python'
"Python".casefold() # 'python'   — robuuster dan lower() voor vergelijkingen
```

### Witruimte verwijderen

```python
"  hallo  ".strip()      # 'hallo'
"  hallo  ".lstrip()     # 'hallo  '
"  hallo  ".rstrip()     # '  hallo'
```

`strip()` zonder argument verwijdert spaties en tabs; met een argument
verwijdert het andere karakters: `"***klant***".strip("*")` → `'klant'`.

### Vervangen, splitsen, samenvoegen

```python
"een,twee,drie".replace(",", " en ")   # 'een en twee en drie'

"een,twee,drie".split(",")             # ['een', 'twee', 'drie']

woorden = ["Python", "is", "leuk"]
" ".join(woorden)                      # 'Python is leuk'
```

`split` en `join` zijn onmisbaar bij gegevensverwerking — u splitst een
ruwe regel in velden, of bouwt een regel op uit losse waarden.

### Controleren

```python
"Python".startswith("Py")   # True
"bestand.csv".endswith(".csv")  # True
"o" in "Python"             # True
"xyz" in "Python"           # False
```

### Vinden en tellen

```python
"Python".find("th")    # 2  — index van de eerste match, -1 indien niet gevonden
"aabaa".count("a")     # 4
```

### Opvulling

```python
"7".zfill(4)          # '0007'   — handig voor IDs
"Jan".ljust(10, ".")  # 'Jan.......'
"3".rjust(5)          # '    3'
```

## 5. Escape-sequences

Binnen een string hebben sommige tekens een bijzondere betekenis:

| Sequentie | Betekenis |
|---|---|
| `\n` | Nieuwe regel |
| `\t` | Tab |
| `\\` | Een echte backslash |
| `\"` | Dubbel aanhalingsteken binnen een dubbel-gequote string |
| `\'` | Enkel aanhalingsteken binnen een enkel-gequote string |

```python
print("regel 1\nregel 2")
print("kolom 1\tkolom 2")
print("pad: C:\\Users\\ik")
```

### Raw strings

Om niets te laten ontsnappen plaatst u een `r` vóór de string — nuttig voor
bestandspaden en reguliere expressies:

```python
print(r"C:\Users\ik\nieuw")   # gedrukt zonder speciale betekenis van \n
```

## 6. Wanneer wel, wanneer niet

### Hoofdletters negeren bij vergelijken

| ✅ Wel | ❌ Niet |
|---|---|
| `a.casefold() == b.casefold()` voor robuuste vergelijking. | Twee keer `if` met `upper()` en `lower()` — onduidelijk. |
| `trefwoord.lower() in tekst.lower()` voor substring-zoekopdracht. | Alleen `==` zonder normaliseren bij gebruikersinvoer. |

### Strings combineren

| ✅ Wel | ❌ Niet |
|---|---|
| F-strings voor **eigen** output. | `+` om variabelen in tekst te plakken (leidt snel tot `TypeError` bij getallen). |
| `" ".join(items)` om een reeks in één tekst te krijgen. | Herhaald `s += ...` in een grote lus — traag, al is het in kleine gevallen prima. |

### Wanneer `strip` nuttig is

| ✅ Wel | ❌ Niet |
|---|---|
| Bij invoer uit `input()` — gebruikers zetten vaak een spatie extra. | Wanneer de spaties in het midden van de tekst zitten — daarvoor is `replace` of `split`. |
| Bij het lezen van bestandsregels (die eindigen op `\n`). | Blind op getallen — `"   3.14   ".strip()` is nog steeds een string. |

## 7. 🔍 Code om te analyseren

```python
# voorbeelden/csv_rij.py
rij = "  Sofie, 34, Gent  \n"

rij = rij.strip()
velden = rij.split(",")
naam = velden[0].strip()
leeftijd = int(velden[1].strip())
stad = velden[2].strip()

print(f"Naam    : {naam}")
print(f"Leeftijd: {leeftijd}")
print(f"Stad    : {stad}")
```

Vragen:

1. Wat gebeurt er bij de eerste `strip()`?
2. Waarom staat er na `split(",")` nog een `.strip()` op elk veld?
3. Wat gebeurt er als de invoer maar twee velden bevat?

Uitvoeren:

```bash
uv run lessen/les-07-werken-met-tekst/voorbeelden/csv_rij.py
```

## 8. ✏️ Oefeningen

### Oefening 1 — E-mailcontrole

Vraag een e-mailadres. Druk `geldig` af als het `@` bevat én eindigt op
`.be` of `.com`. Anders `ongeldig`.

### Oefening 2 — Initialen

Vraag een volledige naam (voor- en achternaam). Druk de **initialen** af in
hoofdletters, gescheiden door een punt, bv. `Talia Marine` → `T.M.`

### Oefening 3 — Uitdaging: simpele tekstanalyse

Vraag een zin. Druk af:

- het aantal karakters,
- het aantal woorden,
- het meest frequente woord (vergelijking hoofdletterongevoelig; bij
  gelijkstand mag u een willekeurig kiezen).

Tip: `.split()` zonder argumenten splitst op willekeurige witruimte en
laat lege velden weg.

## 9. 📝 Samenvatting

- Een string is een **reeks karakters**; u spreekt ze aan met een index
  (nul-gebaseerd) of via slicing `[start:stop:stap]`.
- Strings zijn **onveranderlijk**: methoden geven een **nieuwe** string
  terug.
- Kern: `lower`, `upper`, `strip`, `replace`, `split`, `join`, `in`,
  `startswith`, `endswith`.
- Gebruik **escape-sequences** of een **raw string** voor bijzondere tekens.

## 10. ⏭️ Vooruitblik

In les 8 ontmoet u uw eerste **verzameling**: de lijst. Daarmee bewaart u
meerdere waarden onder één naam — onmisbaar zodra uw programma met meer
dan één element werkt.
