# Python leren — een Nederlandstalige cursus voor volwassenen

Een volledige inleiding tot het programmeren in Python, in het Nederlands, met
nadruk op **gegevensverwerking** en met **praktische oefeningen** in elke les.
De cursus veronderstelt geen voorkennis van programmeren of van de terminal.

De werkomgeving is **Visual Studio Code** met **uv** als projectbeheerder en
**Python 3.14**.

## Voor wie is deze cursus?

- Voor volwassenen die nog nooit geprogrammeerd hebben.
- Voor mensen die weinig of geen ervaring hebben met de terminal.
- Voor wie Python wil gebruiken om gegevens te verwerken, bestanden te
  automatiseren en kleine tools te schrijven.

## Hoe is de cursus opgebouwd?

| Map | Inhoud |
|---|---|
| [`setup/`](setup/) | Installatie-instructies voor Windows, macOS en Ubuntu. **Start hier.** |
| [`lessen/`](lessen/) | Vijftien lessen, in volgorde door te nemen. |
| [`bijlagen/`](bijlagen/) | Twee bijlagen over programmastructuur en over verbeteringen op de lesstof. |
| [`WHATSNEXT.md`](WHATSNEXT.md) | Mogelijke vervolgmodules (OOP, tests, API's, …). |

## Het leerpad

```mermaid
flowchart TD
    S[Installatie] --> L1[Les 1: Eerste programma]
    L1 --> L2[Les 2: Variabelen en gegevenstypen]
    L2 --> L3[Les 3: Invoer en uitvoer]
    L3 --> L4[Les 4: Rekenen en operatoren]
    L4 --> L5[Les 5: Vergelijken en beslissen]
    L5 --> L6[Les 6: Herhalen met lussen]
    L6 --> L7[Les 7: Werken met tekst]
    L7 --> L8[Les 8: Lijsten]
    L8 --> L9[Les 9: Tuples, sets en dictionaries]
    L9 --> L10[Les 10: Functies]
    L10 --> L11[Les 11: Modules en imports]
    L11 --> L12[Les 12: Fouten en uitzonderingen]
    L12 --> L13[Les 13: Bestanden lezen en schrijven]
    L13 --> L14[Les 14: Debuggen in VS Code]
    L14 --> L15[Les 15: Eindproject]
    L15 --> B[Bijlagen A en B]
```

## Overzicht van de lessen

| Nr. | Les | Kernbegrippen |
|---|---|---|
| 1 | [Eerste programma](lessen/les-01-eerste-programma/) | `print`, uitvoeren met `uv run`, commentaar |
| 2 | Variabelen en gegevenstypen | `int`, `float`, `str`, `bool`, `type()` |
| 3 | Invoer en uitvoer | `input()`, type-conversie, f-strings |
| 4 | Rekenen en operatoren | `+ - * / // % **`, voorrangsregels |
| 5 | Vergelijken en beslissen | `==`, `<`, `and`/`or`/`not`, `if`/`elif`/`else` |
| 6 | Herhalen met lussen | `for`, `while`, `range()`, `break`, `continue` |
| 7 | Werken met tekst | stringmethoden, slicing, f-strings geavanceerd |
| 8 | Lijsten | `append`, `sort`, slicing, itereren |
| 9 | Tuples, sets, dictionaries | wanneer welk type gebruiken |
| 10 | Functies | `def`, parameters, `return`, docstrings |
| 11 | Modules en imports | `import`, `random`, `math`, `datetime`, `pathlib` |
| 12 | Fouten en uitzonderingen | `try`/`except`/`else`/`finally` |
| 13 | Bestanden | `with open(...)`, modes, CSV |
| 14 | Debuggen in VS Code | breakpoints, stappen, watch |
| 15 | Eindproject | drie projectopties, waarvan één data-analyse |

## Werken met deze cursus

1. Volg de installatie in [`setup/`](setup/).
2. Open deze map in VS Code: `code .`
3. Werk de lessen in volgorde door. Elke les staat op zichzelf, maar bouwt
   voort op de vorige.
4. Probeer de oefeningen eerst zelf. De oplossingen staan in een aparte map
   per les.

### Een lesprogramma uitvoeren

Vanuit de hoofdmap van de cursus:

```bash
uv run lessen/les-01-eerste-programma/voorbeelden/hallo.py
```

Meer uitleg vindt u in de eerste les.

## Licentie

Deze cursus wordt vrijgegeven onder de [MIT-licentie](LICENSE). U mag de
inhoud gebruiken, aanpassen en delen, mits u de oorspronkelijke
vermelding behoudt.

## Bijdragen

Verbeteringen, typefouten en suggesties zijn welkom via een
[issue](https://github.com/TaliaMarine/learning-python-course/issues) of een
pull request.
