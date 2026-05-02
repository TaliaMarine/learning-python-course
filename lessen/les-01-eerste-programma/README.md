# Les 1 — Uw eerste Python-programma

## 🎯 Leerdoelen

Na deze les kan u:

- de rol van Python en van uw editor uitleggen;
- een eenvoudig Python-bestand aanmaken in Visual Studio Code;
- dat bestand uitvoeren vanuit de terminal met `uv run`;
- tekst naar het scherm sturen met `print`;
- commentaar aan uw code toevoegen;
- het onderscheid maken tussen een **bestand** en een **interactieve sessie**.

## 1. Wat is programmeren?

Programmeren is **een computer in precieze stappen vertellen wat hij moet
doen**. U schrijft die stappen in een tekstbestand. De computer begrijpt die
tekst niet rechtstreeks — er zit een vertaler tussen: de **Python-interpreter**.

```mermaid
flowchart LR
    U[U schrijft tekst] --> B[Een .py-bestand]
    B --> P[Python-interpreter]
    P --> R[Resultaat in de terminal]
```

Python is een **hoogniveautaal**: u schrijft wat u wil bereiken, en Python
regelt de laagniveau-details met het geheugen en de processor. Dat maakt
Python uitermate geschikt voor gegevensverwerking, automatisering en
data-analyse.

## 2. Waar werken we in?

| Onderdeel | Rol |
|---|---|
| **Visual Studio Code** | De editor waarin u uw `.py`-bestanden schrijft. |
| **Terminal** | Het venster waarin u uw programma start. |
| **uv** | De projectbeheerder die uw code uitvoert met de juiste Python-versie. |
| **Python 3.14** | De interpreter die uw code omzet in handelingen. |

In deze cursus gebruikt u de terminal **binnen** VS Code. Dat houdt alles op
één plek.

### De terminal in VS Code openen

1. Open de cursusmap `learning-python-course` in VS Code: `code .` vanuit de
   terminal, of **File → Open Folder…**.
2. Druk op `` Ctrl ` `` (Windows/Linux) of `` Cmd ` `` (macOS).
   Onderaan verschijnt een terminal.

## 3. Uw eerste programma

### Stap 1 — Een bestand aanmaken

1. Klik in VS Code op **File → New File**, of druk op `Ctrl`/`Cmd` + `N`.
2. Sla het bestand op als `hallo.py` in de map
   `lessen/les-01-eerste-programma/voorbeelden/`.

> **Belangrijk.** De extensie `.py` vertelt de computer dat het om een
> Python-bestand gaat.

### Stap 2 — Een regel code schrijven

Typ in het bestand:

```python
print("Hallo, wereld!")
```

Sla op met `Ctrl`/`Cmd` + `S`.

### Stap 3 — Het programma uitvoeren

Typ in de geïntegreerde terminal (en zorg dat u in de hoofdmap van de cursus
staat):

```bash
uv run lessen/les-01-eerste-programma/voorbeelden/hallo.py
```

In de terminal verschijnt:

```
Hallo, wereld!
```

Gefeliciteerd — u heeft uw eerste programma geschreven.

### Wat is er gebeurd?

```mermaid
sequenceDiagram
    participant U as U
    participant T as Terminal
    participant UV as uv
    participant P as Python
    U->>T: uv run hallo.py
    T->>UV: start uv
    UV->>P: start Python 3.14 met hallo.py
    P-->>T: Hallo, wereld!
    T-->>U: toont resultaat
```

## 4. De functie `print`

`print` is een **functie**: een stukje kant-en-klare code dat een taak
uitvoert wanneer u het met haakjes `()` aanroept. Tussen die haakjes geeft u
de gegevens door die de functie moet verwerken — de **argumenten**.

```python
print("Hallo, wereld!")
print("Ik leer Python.")
print("Vandaag is een mooie dag.")
```

Elke `print`-oproep schrijft zijn tekst op een eigen regel.

### Meerdere waarden in één oproep

U mag meerdere argumenten doorgeven, gescheiden door komma's. Python plaatst
er automatisch een spatie tussen:

```python
print("De temperatuur is", 21, "graden.")
```

Uitvoer:

```
De temperatuur is 21 graden.
```

## 5. Commentaar

**Commentaar** is tekst in uw bestand die Python negeert. U gebruikt
commentaar om aan uzelf (of aan een collega) uit te leggen *waarom* een stuk
code er staat. Laat uw code vertellen *wat* ze doet; laat commentaar vertellen
*waarom*.

### Eenregelige commentaar

Gebruik een hekje `#`. Alles na het hekje op diezelfde regel is commentaar:

```python
# Bereken het weekbudget voor boodschappen
print("Weekbudget: 120 euro")

print("Deze regel werkt wel.")  # commentaar mag ook na code
```

### Meerregelige commentaar

Python kent geen echt "commentaarblok" — we zetten gewoon meerdere regels
achter elkaar met elk een `#`:

```python
# Dit programma toont een begroeting.
# Het is bedoeld als eerste kennismaking met Python.
# Auteur: Talia Marine
print("Hallo, wereld!")
```

> **Let op.** U zal in andere cursussen tekstblokken zien tussen drievoudige
> aanhalingstekens (`"""..."""`). Technisch gezien zijn dat **strings**, geen
> commentaar. Voor commentaar blijven we bij `#`. Waarom, leest u in
> **bijlage A**.

## 6. Wanneer wel, wanneer niet

### `print` gebruiken

| ✅ Wel | ❌ Niet |
|---|---|
| Uitvoer tonen aan een gebruiker. | Debug-boodschappen die in productie-code blijven staan. Gebruik daarvoor later `logging`. |
| Tussenresultaten zichtbaar maken tijdens het leren. | Gevoelige gegevens zoals wachtwoorden. |

### Commentaar schrijven

| ✅ Wel | ❌ Niet |
|---|---|
| Leg uit **waarom** een stukje code er staat, wanneer dat niet evident is. | Herhaal niet **wat** de code doet (`# variabele x wordt 5` bij `x = 5`). |
| Vermeld bronnen, formules of zakelijke afspraken. | Laat oude code niet als commentaar staan — verwijder ze. Uw versiebeheer onthoudt ze wel. |
| Gebruik commentaar om tijdelijk een regel uit te schakelen tijdens het debuggen. | Gebruik commentaar niet als vervanger voor duidelijke namen. |

## 7. 🔍 Code om te analyseren

Lees onderstaand programma en beantwoord voor uzelf:

1. Wat zal er op het scherm verschijnen?
2. Waarom staat er een lege regel tussen de twee blokken uitvoer?
3. Wat is het verschil tussen wat de computer doet en wat een lezer ziet?

```python
# Programma: begroeting.py
# Toont een korte begroeting in twee talen.

print("Nederlands:")
print("Goedemorgen.")
print()            # lege regel
print("Engels:")
print("Good morning.")
```

Voer het bestand uit ter controle:
[`voorbeelden/begroeting.py`](voorbeelden/begroeting.py)

```bash
uv run lessen/les-01-eerste-programma/voorbeelden/begroeting.py
```

## 8. ✏️ Oefeningen

De oplossingen staan in [`oplossingen/`](oplossingen/). **Probeer eerst
zelf.**

### Oefening 1 — Uw naamkaartje

Maak een bestand `oefening_1.py` in
[`oefeningen/`](oefeningen/). Laat het programma op drie opeenvolgende regels
tonen:

```
Naam: <uw naam>
Woonplaats: <uw woonplaats>
Ik leer Python.
```

### Oefening 2 — Een boodschappenlijst

Maak een bestand `oefening_2.py`. Toon een eenvoudige boodschappenlijst met
een kop en drie items, ongeveer zo:

```
Boodschappenlijst:
- brood
- melk
- kaas
```

### Oefening 3 — Uitdaging: een factuur op één regel

Maak een bestand `oefening_3.py`. Zorg dat één enkele `print`-oproep
onderstaande uitvoer produceert. Gebruik hiervoor meerdere argumenten in
dezelfde oproep.

```
Artikel: brood | Aantal: 2 | Prijs per stuk: 3.20
```

## 9. 📝 Samenvatting

- Een **Python-programma** is een tekstbestand met de extensie `.py`.
- U schrijft het in **VS Code** en voert het uit met `uv run bestand.py`.
- De functie `print(...)` stuurt tekst naar de terminal.
- **Argumenten** staan tussen de haakjes, gescheiden door komma's.
- **Commentaar** begint met `#` en wordt door Python genegeerd.
  Commentaar legt uit *waarom*, niet *wat*.
- De terminal is het **venster** waarin u commando's geeft. Maakt deel uit
  van uw dagelijkse werkinstrumentarium.

## 10. ⏭️ Vooruitblik

In de volgende les leert u hoe u informatie **bijhoudt** in een programma
door middel van **variabelen**, en welke **gegevenstypen** Python kent —
getallen, tekst, waarheid-of-onwaarheid. Zo krijgt uw code een geheugen.
