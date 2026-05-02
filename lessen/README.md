# Lessen

De lessen zijn bedoeld om in volgorde doorgenomen te worden. Elke les volgt
dezelfde opbouw, zodat u altijd weet waar u iets kan terugvinden.

## Vaste opbouw van een les

1. **Leerdoelen** — wat u na deze les moet kennen en kunnen.
2. **Uitleg** — de theorie, stap voor stap, met kleine codevoorbeelden.
3. **Wanneer wel, wanneer niet** — voor elk concept: typische gebruiksgevallen
   en valkuilen.
4. **Code om te analyseren** — een stuk code dat u eerst zelf probeert te
   doorgronden voor u de oplossing bekijkt.
5. **Oefeningen** — minstens twee kleine oefeningen en één uitdaging.
6. **Samenvatting** — in één oogopslag wat u geleerd heeft.
7. **Vooruitblik** — een korte aanloop naar de volgende les.

## Mappen per les

- `voorbeelden/` — de codevoorbeelden die in de tekst voorkomen.
- `oefeningen/` — de startbestanden voor de oefeningen.
- `oplossingen/` — de uitgewerkte oplossingen. **Raadpleeg pas nadat u het
  zelf geprobeerd heeft.**

## Een lesprogramma uitvoeren

Vanuit de hoofdmap van de cursus:

```bash
uv run lessen/les-01-eerste-programma/voorbeelden/hallo.py
```

## Overzicht

| Nr. | Les | Kernbegrippen |
|---|---|---|
| 1 | [Eerste programma](les-01-eerste-programma/) | `print`, uitvoeren met `uv run`, commentaar |
| 2 | [Variabelen en gegevenstypen](les-02-variabelen-en-gegevenstypen/) | `int`, `float`, `str`, `bool`, `type()` |
| 3 | [Invoer en uitvoer](les-03-invoer-en-uitvoer/) | `input()`, conversie, f-strings |
| 4 | [Rekenen en operatoren](les-04-rekenen-en-operatoren/) | `+ - * / // % **`, voorrangsregels |
| 5 | [Vergelijken en beslissen](les-05-vergelijken-en-beslissen/) | `==`, `<`, `and`/`or`/`not`, `if`/`elif`/`else` |
| 6 | [Herhalen met lussen](les-06-herhalen-met-lussen/) | `for`, `while`, `range()`, `break`, `continue` |
| 7 | [Werken met tekst](les-07-werken-met-tekst/) | stringmethoden, slicing, f-strings geavanceerd |
| 8 | [Lijsten](les-08-lijsten/) | `append`, `sort`, slicing, itereren |
| 9 | [Tuples, sets en dictionaries](les-09-tuples-sets-dictionaries/) | wanneer welk type |
| 10 | [Functies](les-10-functies/) | `def`, parameters, `return`, docstrings |
| 11 | [Modules en imports](les-11-modules-en-imports/) | `import`, `random`, `math`, `datetime`, `pathlib` |
| 12 | [Fouten en uitzonderingen](les-12-fouten-en-uitzonderingen/) | `try`/`except`/`else`/`finally` |
| 13 | [Bestanden lezen en schrijven](les-13-bestanden/) | `with open(...)`, modes, CSV |
| 14 | [Debuggen in VS Code](les-14-debuggen-in-vs-code/) | breakpoints, stappen, watch |
| 15 | [Eindproject](les-15-eindproject/) | drie projectkeuzes |
