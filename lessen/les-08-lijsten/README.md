# Les 8 — Lijsten

## 🎯 Leerdoelen

Na deze les kan u:

- een **lijst** aanmaken en elementen benaderen via een index;
- een lijst **doorlopen** met een `for`-lus;
- de belangrijkste **lijstmethoden** gebruiken: `append`, `extend`, `insert`,
  `remove`, `pop`, `sort`, `reverse`, `index`, `count`;
- **slicing** toepassen op lijsten;
- het verschil uitleggen tussen methoden die een lijst **wijzigen** en
  functies die een **nieuwe** lijst geven (`sort` vs `sorted`).

## 1. Wat is een lijst?

Een **lijst** is een geordende verzameling waarden onder één naam. U maakt
er een aan met vierkante haken:

```python
temperaturen = [18.2, 19.0, 21.5, 17.8, 20.1]
steden = ["Gent", "Antwerpen", "Brugge"]
leeg = []
```

Lijsten mogen (technisch) verschillende types bevatten, maar in de praktijk
houdt u ze **homogeen** — dat maakt uw code voorspelbaarder.

### Lengte

```python
print(len(steden))     # 3
```

### Indexeren

Net zoals strings: **nul-gebaseerd**. Negatieve indexen tellen van achter
naar voor.

```python
steden[0]       # 'Gent'
steden[-1]      # 'Brugge'
```

### Slicing

```python
temperaturen[0:3]    # eerste drie
temperaturen[-2:]    # laatste twee
temperaturen[::2]    # elk 2e element
```

## 2. Een lijst doorlopen

Meestal gebruikt u `for`:

```python
for stad in steden:
    print(stad)
```

Soms heeft u **ook de index** nodig. Dan biedt `enumerate` uitkomst:

```python
for index, stad in enumerate(steden):
    print(index, stad)
```

## 3. Lijsten wijzigen (in-place)

Anders dan strings zijn lijsten **veranderbaar**. De volgende methoden
passen de lijst aan:

| Methode | Effect | Voorbeeld |
|---|---|---|
| `append(x)` | Voegt `x` achteraan toe. | `steden.append("Leuven")` |
| `extend(rij)` | Voegt alle elementen van `rij` toe. | `steden.extend(["Hasselt", "Namen"])` |
| `insert(i, x)` | Voegt `x` toe op positie `i`. | `steden.insert(0, "Oostende")` |
| `remove(x)` | Verwijdert de **eerste** voorkomst van `x`. | `steden.remove("Brugge")` |
| `pop()` / `pop(i)` | Verwijdert het laatste element (of op positie `i`) **en geeft het terug**. | `laatst = steden.pop()` |
| `sort()` | Sorteert de lijst ter plaatse. | `temperaturen.sort()` |
| `reverse()` | Keert de volgorde om. | `steden.reverse()` |
| `clear()` | Maakt de lijst leeg. | `steden.clear()` |

### Zoekmethoden (wijzigen niet)

| Methode | Effect |
|---|---|
| `index(x)` | Positie van de eerste voorkomst. Fout indien afwezig. |
| `count(x)` | Aantal keer dat `x` voorkomt. |
| `in` | `"Gent" in steden` → `True` / `False`. |

## 4. `sort` versus `sorted`

```python
getallen = [3, 1, 4, 1, 5, 9, 2, 6]

getallen.sort()             # wijzigt getallen zelf
print(getallen)             # [1, 1, 2, 3, 4, 5, 6, 9]

origineel = [3, 1, 4, 1, 5]
nieuwe = sorted(origineel)   # laat origineel intact
print(origineel)            # [3, 1, 4, 1, 5]
print(nieuwe)               # [1, 1, 3, 4, 5]
```

Zowel `sort` als `sorted` kennen `reverse=True` en `key=` voor aangepaste
sortering:

```python
woorden = ["banaan", "appel", "kers"]
print(sorted(woorden, key=len))   # ['kers', 'appel', 'banaan']
```

## 5. Gevarieerde bewerkingen

### De som, het gemiddelde, het maximum

```python
temperaturen = [18.2, 19.0, 21.5, 17.8, 20.1]
print(sum(temperaturen))                 # 96.6
print(sum(temperaturen) / len(temperaturen))   # gemiddelde
print(max(temperaturen))                 # 21.5
print(min(temperaturen))                 # 17.8
```

### Een lijst opbouwen met een lus

```python
kwadraten = []
for i in range(1, 6):
    kwadraten.append(i * i)
print(kwadraten)     # [1, 4, 9, 16, 25]
```

> **Een tip voor later.** Dit patroon kan u eleganter schrijven met een
> **list comprehension**: `[i * i for i in range(1, 6)]`. Dat is geen
> examenstof nu, maar wel iets om naar uit te kijken.

## 6. Wanneer wel, wanneer niet

### `append` versus `extend` versus `+`

| Gebruik `append` wanneer … | Gebruik `extend` wanneer … | Gebruik `+` wanneer … |
|---|---|---|
| u **één** element toevoegt. | u **meerdere** elementen uit een andere rij toevoegt. | u een **nieuwe** lijst wil zonder het origineel te wijzigen. |

Veelgemaakte fout: `steden.append(["Leuven", "Mechelen"])` voegt één enkel
element toe dat zelf een lijst is. Gebruik `extend` om ze uit te pakken.

### `sort` versus `sorted`

| ✅ Wel `sort` | ✅ Wel `sorted` |
|---|---|
| Wanneer u de **originele volgorde niet meer nodig heeft**. | Wanneer u **beide** volgordes wil gebruiken. |
| Bij heel grote lijsten (geheugenbesparing). | Wanneer de brongegevens niet gewijzigd mogen worden. |

### `pop` versus `remove`

| Gebruik `pop` wanneer … | Gebruik `remove` wanneer … |
|---|---|
| u de positie kent én het verwijderde item wil bewaren. | u de waarde kent (niet de positie). |

## 7. 🔍 Code om te analyseren

```python
# voorbeelden/temperaturen.py
metingen = [18.2, 19.0, 21.5, 17.8, 20.1, 22.3, 16.5]

gemiddelde = sum(metingen) / len(metingen)
max_temp = max(metingen)
min_temp = min(metingen)

boven_gemiddeld = []
for t in metingen:
    if t > gemiddelde:
        boven_gemiddeld.append(t)

print(f"Gemiddelde       : {gemiddelde:.1f}")
print(f"Maximum          : {max_temp:.1f}")
print(f"Minimum          : {min_temp:.1f}")
print(f"Boven gemiddeld  : {boven_gemiddeld}")
```

Vragen:

1. Welke waarden staan in `boven_gemiddeld`?
2. Wat als `metingen` leeg is? Waarom is `sum / len` dan een probleem?
3. Hoe zou u de lijst van warmste naar koudste sorteren zonder het
   origineel te veranderen?

Uitvoeren:

```bash
uv run lessen/les-08-lijsten/voorbeelden/temperaturen.py
```

## 8. ✏️ Oefeningen

### Oefening 1 — Eenvoudige statistiek

Gegeven de lijst `[12, 7, 3, 19, 25, 14, 9, 2]`. Druk het minimum, maximum,
de som en het gemiddelde af.

### Oefening 2 — Filteren

Vraag de gebruiker herhaaldelijk naar getallen; stop bij `0`. Toon achteraf
twee lijsten: de positieve en de negatieve getallen.

### Oefening 3 — Uitdaging: winkelmandje

Maak een leeg winkelmandje (lijst). Laat de gebruiker in een lus kiezen:

- `toevoegen` — vraag een artikel en voeg toe.
- `verwijderen` — vraag een artikel en verwijder de eerste voorkomst (geef
  een melding als het artikel er niet in staat).
- `toon` — druk de alfabetisch gesorteerde lijst af zonder het mandje te
  wijzigen.
- `stop` — toon de finale inhoud en sluit af.

## 9. 📝 Samenvatting

- Een lijst bewaart meerdere waarden in een vaste volgorde.
- Indexering en slicing werken zoals bij strings.
- Lijsten zijn **veranderbaar** — methoden passen de lijst ter plaatse aan.
- **`sort`** wijzigt, **`sorted`** geeft een nieuwe lijst.
- Ingebouwde functies `len`, `sum`, `max`, `min` werken rechtstreeks op lijsten.

## 10. ⏭️ Vooruitblik

U kent nu één verzameling. In les 9 leert u er nog drie: **tuples**,
**sets** en **dictionaries** — elk met eigen sterktes. Het belangrijkste
wordt: *wanneer kiest u welke?*
