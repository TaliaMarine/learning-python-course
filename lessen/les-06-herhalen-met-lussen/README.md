# Les 6 — Herhalen met lussen

## 🎯 Leerdoelen

Na deze les kan u:

- **`for`**-lussen schrijven met **`range()`** en met een reeks waarden;
- **`while`**-lussen schrijven en een oneindige lus vermijden;
- de clausules **`break`** en **`continue`** gebruiken;
- beslissen wanneer `for` beter past dan `while`, en omgekeerd.

## 1. Waarom lussen?

Stel: u wil de getallen 1 tot 5 afdrukken. U kan dat met vijf
`print`-oproepen. Maar voor 1 tot 100? Voor 1 tot een onbekend aantal? Daar
heeft u een **lus** voor nodig — een constructie die een stuk code
**herhaalt**.

Python kent twee soorten lussen:

- **`for`** — als het **aantal herhalingen bekend** is (of als u een
  verzameling items afgaat);
- **`while`** — als u herhaalt **zolang een voorwaarde waar is**.

## 2. De `for`-lus met `range()`

```python
for i in range(5):
    print(i)
```

Uitvoer:

```
0
1
2
3
4
```

- `range(5)` produceert **5 getallen**: 0, 1, 2, 3, 4. Merk op dat 5 **niet**
  meedoet: `range(stop)` loopt tot **net vóór** stop.
- `i` is de **loopvariabele**. U mag die naam zelf kiezen.

### `range` met start, stop en stap

```python
for i in range(1, 6):          # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 11, 2):      # 0, 2, 4, 6, 8, 10
    print(i)

for i in range(10, 0, -1):     # 10, 9, 8, …, 1
    print(i)
```

### `for` over een reeks waarden

U kan ook itereren over tekst of later over lijsten:

```python
for letter in "Python":
    print(letter)
```

```
P
y
t
h
o
n
```

In les 8 doen we hetzelfde met een lijst.

## 3. De `while`-lus

```python
saldo = 100
while saldo > 0:
    print(f"Saldo: {saldo}")
    saldo -= 30
print("Leeg.")
```

Uitvoer:

```
Saldo: 100
Saldo: 70
Saldo: 40
Saldo: 10
Leeg.
```

De voorwaarde wordt **vóór elke ronde** getest.

### De oneindige lus

```python
while True:
    print("voor eeuwig...")
```

Dit blijft draaien tot u het programma afbreekt met `Ctrl` + `C` in de
terminal. U gebruikt deze vorm alleen met een **bewuste uitstapklep** —
zie `break` hieronder.

## 4. `break` en `continue`

### `break` — stop de lus

```python
for i in range(100):
    if i == 5:
        break
    print(i)      # 0, 1, 2, 3, 4
```

### `continue` — sla deze ronde over

```python
for i in range(10):
    if i % 2 == 0:
        continue      # sla even getallen over
    print(i)          # 1, 3, 5, 7, 9
```

### Typische combinatie: `while True` met `break`

```python
while True:
    antwoord = input("Typ 'stop' om te stoppen: ")
    if antwoord == "stop":
        break
    print(f"U typte: {antwoord}")
```

## 5. Lusvariabele en **accumulator**

Veel lussen houden een getal bij dat evolueert: een **accumulator**.

```python
som = 0
for i in range(1, 11):
    som += i
print(som)        # 55 (1+2+…+10)
```

Gebruik `round()`, `abs()` en `%` die u al kent om daarmee vanaf nu
interessantere berekeningen te doen.

## 6. Wanneer wel, wanneer niet

### `for` versus `while`

| Gebruik `for` wanneer … | Gebruik `while` wanneer … |
|---|---|
| het aantal iteraties vastligt. | u herhaalt zolang een voorwaarde geldt. |
| u een reeks of lijst afgaat. | u op een gebeurtenis wacht (gebruikerinvoer, bestand leeg, …). |
| u met `range()` een teller wil. | de stopvoorwaarde niet op voorhand te bepalen is. |

**Vuistregel:** als u twijfelt, begin met `for`. 80 % van de lussen in een
doorsnee programma is een `for` over een verzameling.

### `break`

| ✅ Wel | ❌ Niet |
|---|---|
| Om een zoekactie te stoppen zodra u de match vond. | Als vervanger voor een duidelijke `while`-voorwaarde. |
| In combinatie met `while True:`. | In een `for`-lus als de voorwaarde ook in `range()` te passen is. |

### `continue`

| ✅ Wel | ❌ Niet |
|---|---|
| Om een rij records over te slaan (bv. header, ongeldige data). | Als de `if` gewoon "de rest niet uitvoeren" betekent — gebruik dan `if/else`. |

### Oneindige lussen vermijden

Drie vragen voor elke `while`-lus:

1. Wat zorgt ervoor dat de voorwaarde ooit `False` wordt?
2. Wijzigt die toestand binnen de lus?
3. Heb ik een noodstop (`break`)?

## 7. 🔍 Code om te analyseren

```python
# voorbeelden/priemgetal.py
getal = int(input("Welk getal controleren? "))
is_priem = getal >= 2

deler = 2
while deler * deler <= getal:
    if getal % deler == 0:
        is_priem = False
        break
    deler += 1

if is_priem:
    print(f"{getal} is een priemgetal.")
else:
    print(f"{getal} is geen priemgetal.")
```

Vragen:

1. Waarom testen we tot `deler * deler <= getal` en niet tot `deler < getal`?
2. Wat gebeurt er voor `getal = 1`?
3. Waarom een `while` en niet een `for`?

Uitvoeren:

```bash
uv run lessen/les-06-herhalen-met-lussen/voorbeelden/priemgetal.py
```

## 8. ✏️ Oefeningen

### Oefening 1 — Tafel van vermenigvuldiging

Vraag een geheel getal `n` en druk de tafel van `n` af, van 1 tot en met 10,
met `for`:

```
1 x 7 = 7
2 x 7 = 14
...
10 x 7 = 70
```

### Oefening 2 — Som van invoer

Vraag de gebruiker herhaaldelijk om getallen. Bij invoer van `0` stopt u en
toont u de som van alle voorgaande getallen. Gebruik een `while True:` met
een `break`.

### Oefening 3 — Uitdaging: FizzBuzz

Druk de getallen 1 t.e.m. 30 af. Vervang elk veelvoud van 3 door `Fizz`,
elk veelvoud van 5 door `Buzz`, en elk veelvoud van beide door `FizzBuzz`.

## 9. 📝 Samenvatting

- **`for`** doorloopt een reeks; gebruik **`range()`** voor tellers.
- **`while`** draait zolang een voorwaarde waar is — let op oneindige lussen.
- **`break`** verlaat de lus; **`continue`** slaat de huidige ronde over.
- **Accumulators** bouwen een resultaat op doorheen de iteraties.

## 10. ⏭️ Vooruitblik

U heeft lussen gezien die werken op **tekst**. In les 7 gaan we
stringbehandeling grondiger bekijken: slicing, zoeken, vervangen, splitsen —
de werkpaarden voor gegevensverwerking.
