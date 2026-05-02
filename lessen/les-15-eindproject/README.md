# Les 15 — Eindproject

## 🎯 Leerdoelen

Na deze les kan u:

- alles uit de voorgaande lessen in één samenhangend programma samenbrengen;
- een programma opsplitsen in functies met een duidelijke taak;
- uw code netjes structureren volgens de richtlijnen uit **bijlage A**;
- uw oplossingen testen en vervolgens verfijnen.

## 1. Wat verwachten we?

Kies **één** van de drie projecten hieronder. Elk project raakt aan
verschillende lessen. U werkt in een nieuwe submap
[`eigen-project/`](eigen-project/) — die is voor u alleen.

Minimumeisen voor elk project:

- Minstens **vier functies** met duidelijke namen en docstrings.
- Minstens één functie verwerkt een lijst of dictionary.
- Minstens één functie gebruikt `try`/`except`.
- Een `if __name__ == "__main__":` die het programma start.
- Een korte README (in de map `eigen-project/`) die uitlegt wat het doet en
  hoe u het uitvoert.
- Commentaar waar nuttig, **niet overal**.

## 2. Project A — Budgettracker (CLI)

Een klein programma dat inkomsten en uitgaven bijhoudt in een CSV-bestand.

**Functies:**

- `voeg_transactie_toe(bestand, datum, categorie, bedrag, omschrijving)` —
  voegt een regel toe aan `budget.csv`.
- `lees_transacties(bestand)` — geeft een lijst van dictionaries terug.
- `totaal_per_categorie(transacties)` — geeft een dictionary terug
  `categorie -> totaal`.
- `rapport(transacties)` — drukt een leesbare samenvatting af.

**Menu bij uitvoeren:** `toevoegen`, `rapport`, `export`, `stop`.

**Uitdaging:** voorzie een optie `filter maand <JJJJ-MM>` die enkel
transacties in die maand toont.

## 3. Project B — Woordfrequentie-analyse (data)

Een programma dat een tekstbestand leest en statistieken genereert — bv.
op een artikel uit Wikipedia of op een klassiek boek uit Project Gutenberg.

**Functies:**

- `lees_tekst(bestand)` — geeft de volledige tekst terug.
- `normaliseer(tekst)` — zet om naar lowercase, haalt leestekens weg,
  splitst op witruimte.
- `frequenties(woorden)` — geeft een dictionary terug `woord -> aantal`.
- `top(frequenties, n)` — geeft de `n` meest voorkomende woorden terug,
  als lijst van tuples.

**Uitvoer:** schrijf de top-20 weg naar `top20.csv` en druk ze ook af.

**Uitdaging:** voeg een **stopwoordenlijst** toe (de, het, een, …) die u
uit de analyse weglaat. Lees ze uit een apart bestand
`stopwoorden.txt`.

## 4. Project C — CSV-analyse met statistiek (data-analyse)

Een programma dat een CSV-bestand met numerieke gegevens (bv.
[`data/temperaturen.csv`](data/temperaturen.csv) dat u meegeleverd vindt)
analyseert.

**Functies:**

- `lees_gegevens(bestand, kolom)` — geeft een lijst van floats terug.
- `samenvat(getallen)` — geeft een dictionary terug met `min`, `max`,
  `gemiddelde`, `mediaan`, `stdev`.
- `groepeer_per_maand(rijen)` — geeft een dict `JJJJ-MM -> lijst`.
- `toon_rapport(samenvattingen)` — drukt een nette tabel af.

**Bijkomend:** genereer een tekst-histogramm in de terminal met `*`-tekens,
bv. één `*` per hele graad boven 0:

```
2026-01: ******
2026-02: ********
```

**Uitdaging:** voeg een optie toe die een **gefilterde** CSV wegschrijft
met alleen de maanden waarvoor het gemiddelde boven een bepaalde drempel
ligt.

## 5. Werkwijze

```mermaid
flowchart LR
    A["Schrijf eerst de README"] --> B["Definieer de functies met lege body (placeholder `pass`)"]
    B --> C["Implementeer één functie, test ze afzonderlijk"]
    C --> D["Integreer in main"]
    D --> E["Test met echte gegevens"]
    E --> F["Verfijn en documenteer"]
```

### Tip: commit vaak

Werkt u met git? Commit elke voltooide stap. Een slechte refactor kan u zo
terugdraaien zonder iets te verliezen.

### Tip: gebruik de debugger

Zeker bij project B en C komt u onverwachte gegevens tegen. Zet een
breakpoint en kijk **wat** er precies in uw variabelen zit voor u er
lang over nadenkt.

## 6. Evaluatie — voor uzelf

Stel uzelf na afronding de volgende vragen:

- [ ] Zou een collega binnen 10 minuten begrijpen wat dit programma doet?
- [ ] Zijn de functies klein en zelfstandig testbaar?
- [ ] Handel ik de voorzienbare fouten netjes af?
- [ ] Rondt mijn programma af met een zinvolle boodschap en niet een crash?
- [ ] Heb ik `eval()`, `except:` en andere anti-patronen vermeden?
- [ ] Staat mijn code op GitHub of een andere backup?

## 7. 📝 Samenvatting

- U heeft in 14 lessen alle bouwstenen gekregen.
- Een goed eindproject is **klein** maar **af**.
- Beter een afgewerkt budgettracker dan een half werkende "alles-in-een".

## 8. ⏭️ En nu?

Bekijk [`WHATSNEXT.md`](../../WHATSNEXT.md) in de hoofdmap voor de
vervolgmodules. Twee suggesties om eerst te bekijken:

1. **Tests schrijven** met `pytest`. Eén keer de smaak te pakken, en u wil
   niet meer zonder.
2. **Typechecking** met `ruff` en `mypy`. Uw editor wordt strenger én
   behulpzamer.

Veel succes, en aangename ontdekkingen in uw verdere Python-avontuur.
