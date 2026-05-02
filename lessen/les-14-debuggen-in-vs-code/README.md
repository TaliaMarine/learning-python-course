# Les 14 — Debuggen in Visual Studio Code

## 🎯 Leerdoelen

Na deze les kan u:

- een **breakpoint** zetten in VS Code;
- een Python-programma starten in **debug-modus**;
- stap voor stap door uw code wandelen met de debugger-knoppen;
- variabelen live inspecteren in het paneel **Variables** en **Watch**;
- een foutmelding lezen als een **traceback**;
- het verschil uitleggen tussen **`print`**-debugging en een echte debugger.

## 1. Waarom debuggen?

Uw programma draait, maar het resultaat klopt niet. Twee strategieën:

1. **`print`-debugging** — overal `print(...)` zetten en de waarden volgen.
   Werkt, maar u vervuilt uw code en u moet alles weer verwijderen.
2. **De debugger** — uw programma laten *pauzeren* op een bepaalde plek en
   dan rondkijken in het geheugen.

Voor de meeste fouten is de debugger sneller én leerzamer.

## 2. De debugger klaarzetten

U heeft VS Code met de Python-extensie (zie [setup](../../setup/)).

1. Open een `.py`-bestand in VS Code.
2. Open het paneel **Run and Debug** aan de linkerkant
   (icoontje met een play-knop en insect), of druk op
   `Ctrl`/`Cmd` + `Shift` + `D`.
3. Klik op **Run and Debug** → kies **Python File**.

VS Code start uw huidig bestand in debug-modus. Als u niet paused bent, is
er niets speciaals te zien — dus eerst: een breakpoint zetten.

## 3. Een breakpoint zetten

Een **breakpoint** is een rode stip naast een regel code. Wanneer de
uitvoering die regel bereikt, **pauzeert** Python er — vóór de regel
uitgevoerd wordt.

- Klik links van een regelnummer. Een rode stip verschijnt.
- Of zet de cursor op de regel en druk op **F9**.
- Klik opnieuw om het breakpoint te verwijderen.

## 4. De bedieningsknoppen

Als uw programma gepauzeerd is, verschijnt bovenaan een balkje met vijf
knoppen:

| Knop | Sneltoets | Effect |
|---|---|---|
| ▶ **Continue** | F5 | Doorgaan tot het volgende breakpoint of tot het einde. |
| ↷ **Step Over** | F10 | Voer de huidige regel uit — ga **niet** in functies binnen. |
| ↳ **Step Into** | F11 | Voer de huidige regel uit en ga **in** een functieaanroep. |
| ⇧ **Step Out** | Shift + F11 | Maak de huidige functie af en pauzeer weer in de aanroeper. |
| ◼ **Stop** | Shift + F5 | Stop de hele debugsessie. |

Regel om te onthouden: **Step Over** gaat *over* een functieaanroep,
**Step Into** *in* de functie. Kies op basis van wat u wil inspecteren.

## 5. Variabelen inspecteren

Links verschijnen drie panelen:

- **Variables** — alle variabelen in de huidige scope, met hun actuele
  waarde. Klik op een lijst of dictionary om uit te klappen.
- **Watch** — expressies die u zelf wil volgen (`len(mandje)`,
  `totaal > 100`). Klik op **+** en typ een expressie.
- **Call Stack** — welke functie roept welke? Klik om naar een ander
  niveau te springen.

U kan ook met de **muis boven een variabele hoveren** in de editor — VS Code
toont dan haar huidige waarde.

## 6. De REPL in debug-modus

Onderaan verschijnt een **Debug Console**. Daar mag u **elke** Python-
uitdrukking intikken met de huidige staat van uw programma:

```
> len(mandje)
7
> mandje[-1]
'brood'
> sorted(frequentie.items(), key=lambda p: p[1], reverse=True)[:3]
[('brood', 3), ('melk', 2), ('kaas', 1)]
```

Extreem krachtig: u experimenteert **binnen** uw lopende programma zonder
het te herstarten.

## 7. Een traceback lezen

Niet elke fout geeft u een gepauzeerd breakpoint — sommige crashen gewoon.
De **traceback** die dan verschijnt, is uw routekaart:

```
Traceback (most recent call last):
  File ".../oefening_3.py", line 5, in <module>
    totaal = int(aantal) * float(prijs)
             ^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'drie'
```

Lees van **onder naar boven**:

1. **Laatste regel**: het type van de fout + details (`ValueError: ...`).
2. **Regel(s) erboven**: de code-regel waar het gebeurde.
3. **Daarboven**: wie riep die regel aan. Handig bij geneste functies.

In VS Code is elk pad **klikbaar** — u springt rechtstreeks naar de
bewuste regel.

## 8. Voorwaardelijke breakpoints

Soms breekt de fout pas op de 200e rij. Een gewoon breakpoint pauzeert u
ook op rij 1, 2, 3 … Rechter-klik op een breakpoint → **Edit Breakpoint…**
→ **Expression**: `i == 200` pauzeert alleen dan.

Andere vorm: **Hit count** — pauzeer na de 200ste keer dat de regel
bereikt wordt.

## 9. Wanneer wel, wanneer niet

### Debugger versus `print`

| ✅ Debugger | ✅ `print` is ook oké |
|---|---|
| Complexe bug, veel variabelen tegelijk. | Heel eenvoudige controles. |
| U weet niet waar het fout loopt. | U wil bij elke iteratie één waarde zien. |
| Diepe aanroepen (callstack). | U debugt in een omgeving zonder debugger. |

### Breakpoints slim plaatsen

| ✅ Wel | ❌ Niet |
|---|---|
| **Juist vóór** de regel waar u iets verwacht mis te gaan. | Overal in een lus — u klikt zich de schouder uit. Gebruik een voorwaardelijk breakpoint. |
| Bij het binnenkomen van een functie. | Nét na het einde — te laat. |

## 10. 🔍 Code om te analyseren

In deze les doen we het omgekeerd: **u gebruikt de debugger** om een
programma te analyseren.

Bestand: [`voorbeelden/buggy_gemiddelde.py`](voorbeelden/buggy_gemiddelde.py).

```python
# voorbeelden/buggy_gemiddelde.py
def gemiddelde(getallen):
    totaal = 0
    for g in getallen:
        totaal += 1        # 👀 bug zit hier
    return totaal / len(getallen)


metingen = [18.2, 19.0, 21.5, 17.8, 20.1]
print(f"Gemiddelde: {gemiddelde(metingen):.2f}")
```

Opdracht:

1. Zet een breakpoint op de regel `totaal += 1`.
2. Start de debugger.
3. Kijk bij elke iteratie naar `g` en `totaal` in het paneel **Variables**.
4. Identificeer de fout, pas ze aan, en voer opnieuw uit.

## 11. ✏️ Oefeningen

### Oefening 1 — Fout opsporen met de debugger

Bestand [`oefeningen/oefening_1.py`](oefeningen/oefening_1.py) zou de
**som** van een lijst moeten teruggeven, maar geeft iets fouts. Gebruik
de debugger om de oorzaak te vinden **zonder** de code meteen te lezen;
leg in commentaar uit welke regel verkeerd was en waarom.

### Oefening 2 — Stap in een functie

Start [`oefeningen/oefening_2.py`](oefeningen/oefening_2.py) in de debugger,
zet een breakpoint bij de aanroep van `statistieken`, en gebruik **Step
Into** om in de functie te duiken. Noteer in commentaar welke waarde
`minimum` krijgt op het moment dat `else` bereikt wordt.

### Oefening 3 — Uitdaging: watch expressies

Maak [`oefeningen/oefening_3.py`](oefeningen/oefening_3.py) dat drie
lijsten filtert. Voeg in de debugger onder **Watch** de expressies
`len(resultaat)` en `resultaat[-1] if resultaat else None` toe. Draai het
programma met een breakpoint aan het einde van elke filter en beschrijf
(in commentaar) hoe die waarden evolueren.

## 12. 📝 Samenvatting

- Een **breakpoint** pauzeert uw programma op een zelfgekozen plek.
- Met **F10 (Over)**, **F11 (Into)**, **Shift+F11 (Out)** en **F5 (Continue)**
  wandelt u door uw code.
- De panelen **Variables**, **Watch**, **Call Stack** tonen de staat.
- Een **traceback** leest u van onder naar boven.
- Voor echte bugs is de debugger sneller dan `print`-debugging.

## 13. ⏭️ Vooruitblik

U heeft alles in handen om een echt programma te schrijven. In les 15
kiest u een eindproject uit drie opties — waaronder een eigen
data-analyse-project.
