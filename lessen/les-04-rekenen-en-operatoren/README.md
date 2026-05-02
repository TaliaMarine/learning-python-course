# Les 4 — Rekenen en operatoren

## 🎯 Leerdoelen

Na deze les kan u:

- de rekenkundige operatoren van Python correct gebruiken;
- het verschil uitleggen tussen gewone deling `/`, gehele deling `//` en
  modulo `%`;
- de voorrangsregels toepassen en waar nodig haakjes gebruiken;
- getallen afronden met `round()` en een absolute waarde bepalen met
  `abs()`;
- samengestelde toekenning (`+=`, `-=`, …) gebruiken waar dat leesbaarder is.

## 1. De rekenkundige operatoren

| Symbool | Betekenis | Voorbeeld | Resultaat |
|---|---|---|---|
| `+` | Optellen | `3 + 4` | `7` |
| `-` | Aftrekken | `10 - 6` | `4` |
| `*` | Vermenigvuldigen | `3 * 5` | `15` |
| `/` | Delen (resultaat is altijd een `float`) | `9 / 2` | `4.5` |
| `//` | Gehele deling (afgekapt naar beneden) | `9 // 2` | `4` |
| `%` | Rest van de deling (modulo) | `9 % 2` | `1` |
| `**` | Machtsverheffing | `2 ** 10` | `1024` |

```python
print(9 / 2)    # 4.5
print(9 // 2)   # 4
print(9 % 2)    # 1
print(2 ** 10)  # 1024
```

### Even of oneven?

Met `%` bepaalt u eenvoudig of een getal even is:

```python
getal = 14
rest = getal % 2
print(rest)             # 0 → even
```

## 2. Voorrangsregels

Python volgt dezelfde rekenvolgorde als de wiskunde:

1. Haakjes `( )`
2. Machtsverheffing `**`
3. Vermenigvuldiging `*` en deling `/ // %`
4. Optelling `+` en aftrekking `-`

```python
print(2 + 3 * 4)       # 14, niet 20
print((2 + 3) * 4)     # 20
print(2 ** 3 ** 2)     # 512, machtsverheffing leest van rechts naar links
```

**Twijfelt u?** Zet haakjes. Haakjes maken uw intentie expliciet en kosten
niets aan snelheid.

## 3. Handige ingebouwde functies

### `round(waarde, aantal_decimalen)`

```python
print(round(3.14159, 2))    # 3.14
print(round(3.5))           # 4
print(round(2.5))           # 2  — bankiersafronding: even getallen worden
                            #     voorkeurswijs gekozen bij .5
```

> **Merk op.** `round()` met .5 geeft soms verrassende resultaten door de
> *banker's rounding*. Voor geldbedragen gebruikt men in productie
> `decimal.Decimal` (zie bijlage B).

### `abs(waarde)`

```python
print(abs(-7))     # 7
print(abs(3.5))    # 3.5
```

## 4. Samengestelde toekenning

In plaats van:

```python
saldo = saldo + 100
```

kunt u korter schrijven:

```python
saldo += 100
```

De hele familie:

| Operator | Betekenis |
|---|---|
| `+=` | `x = x + ...` |
| `-=` | `x = x - ...` |
| `*=` | `x = x * ...` |
| `/=` | `x = x / ...` |
| `//=` | `x = x // ...` |
| `%=` | `x = x % ...` |
| `**=` | `x = x ** ...` |

```python
teller = 0
teller += 1
teller += 1
teller += 1
print(teller)   # 3
```

## 5. Wanneer wel, wanneer niet

### `/` versus `//`

| Gebruik `/` wanneer … | Gebruik `//` wanneer … |
|---|---|
| u een nauwkeurig resultaat wil, inclusief decimalen. | u een **aantal volledige eenheden** wil (doosjes, pagina's, minuten). |
| u met metingen werkt. | u indexen berekent. |

### `round()`

| ✅ Wel | ❌ Niet |
|---|---|
| Voor **weergave** aan de gebruiker (`f"{x:.2f}"` is vaak een beter alternatief). | Voor financiële berekeningen — gebruik `Decimal`. |
| Om een `float` te vereenvoudigen in een samenvatting. | Om *vroeg* in een berekening af te ronden — dat geeft cumulatieve fouten. Rond alleen **op het einde** af. |

### Samengestelde toekenning

| ✅ Wel | ❌ Niet |
|---|---|
| `teller += 1` in een lus. | `saldo += saldo` — leest raar; gewoon `saldo *= 2`. |
| Bedragen bijhouden: `totaal += prijs`. | Wanneer de lezer de oorspronkelijke vorm `x = x + 1` duidelijker vindt. |

## 6. 🔍 Code om te analyseren

Lees het onderstaande programma:

```python
# voorbeelden/winkel.py
prijs_per_stuk = 2.75
aantal = 17
btw_tarief = 0.21

subtotaal = prijs_per_stuk * aantal
btw_bedrag = subtotaal * btw_tarief
totaal = subtotaal + btw_bedrag

print(f"Subtotaal : {subtotaal:.2f}")
print(f"Btw       : {btw_bedrag:.2f}")
print(f"Totaal    : {totaal:.2f}")
```

Vragen:

1. Wat is het type van `totaal`? Waarom?
2. Wat zou er gebeuren als u `aantal` op `17.0` zou zetten?
3. Waarom wordt er pas in de `print`-regel op 2 decimalen afgerond?

Uitvoeren:

```bash
uv run lessen/les-04-rekenen-en-operatoren/voorbeelden/winkel.py
```

## 7. ✏️ Oefeningen

### Oefening 1 — BMI-calculator

Vraag de gebruiker naar zijn/haar gewicht in kilogram en lengte in meter.
Bereken de BMI met de formule `BMI = gewicht / (lengte ** 2)` en toon het
resultaat afgerond op één decimaal.

### Oefening 2 — Minuten naar uren en minuten

Vraag een aantal minuten. Bereken het overeenkomstig aantal volle uren én
het aantal overblijvende minuten. Toon bijvoorbeeld voor invoer `137`:

```
137 minuten = 2 uur en 17 minuten
```

### Oefening 3 — Uitdaging: boodschappen delen

Drie mensen doen samen boodschappen. Vraag het totale bedrag. Bereken
hoeveel elke persoon betaalt én wat de afronding is (het bedrag aan
overschot in centen dat één persoon "extra" neemt als de deling niet
opgaat). Gebruik `//` en `%` op de geldwaarde **in centen** om afrondfouten
te vermijden.

Voorbeeld-uitvoer voor `10.00`:

```
Elk betaalt : 3.33 euro
Overschot   : 1 cent(en)
```

## 8. 📝 Samenvatting

- De rekenkundige operatoren van Python gedragen zich zoals in de
  wiskunde, met één duidelijk onderscheid: `/` geeft een `float`, `//` een
  `int`, `%` de rest.
- Gebruik **haakjes** als u twijfelt aan de voorrang.
- `round()` en `abs()` zijn dagelijks werk.
- **Samengestelde toekenning** (`+=`, …) vervangt de omslachtige vorm
  `x = x + ...`.

## 9. ⏭️ Vooruitblik

U kan nu rekenen, maar uw programma's nemen nog geen beslissingen. In les 5
leert u **vergelijken** (`==`, `<`, `>`, …) en **beslissen** met
`if`/`elif`/`else`.
