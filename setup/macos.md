# Installatie op macOS

Deze gids gaat uit van **macOS 13 (Ventura) of recenter**. We gebruiken
[Homebrew](https://brew.sh/) als pakketbeheerder — dat is de standaard-
manier om ontwikkelsoftware op macOS te installeren.

## 1. De terminal openen

Druk op `Command` + `Spatie`, tik `Terminal` en druk op Enter. Er verschijnt
een venster met een prompt zoals:

```
uwnaam@computer ~ %
```

### Enkele basiscommando's

| Commando | Wat doet het? |
|---|---|
| `pwd` | Toont de huidige map. |
| `ls` | Toont de inhoud van de huidige map. |
| `cd mapnaam` | Gaat naar een submap. |
| `cd ..` | Gaat één map omhoog. |
| `clear` | Leegt het terminalvenster. |

## 2. Homebrew installeren (eenmalig)

Controleer eerst of Homebrew al aanwezig is:

```bash
brew --version
```

Als u een versienummer ziet, kan u dit punt overslaan. Anders:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Volg de instructies op het scherm. Op het einde toont Homebrew twee extra
commando's die u moet uitvoeren om Homebrew aan uw PATH toe te voegen. Voer
die uit en sluit daarna de terminal.

## 3. Python 3.14 installeren

```bash
brew install python@3.14
```

### Verifiëren

Open een nieuwe terminal:

```bash
python3.14 --version
```

U moet iets zien als `Python 3.14.0`.

## 4. uv installeren

```bash
brew install uv
```

### Verifiëren

```bash
uv --version
```

## 5. Visual Studio Code installeren

```bash
brew install --cask visual-studio-code
```

### De Python-extensie installeren

Start VS Code (via Launchpad of `open -a "Visual Studio Code"`). Druk daarna op
`Cmd` + `Shift` + `X`, tik `Python` in de zoekbalk en installeer de extensie
van **Microsoft** (die heet gewoon *Python*).

### Het `code`-commando activeren

Om VS Code voortaan vanuit de terminal te kunnen starten:

1. Open VS Code.
2. Druk op `Cmd` + `Shift` + `P`.
3. Tik `Shell Command: Install 'code' command in PATH` en druk op Enter.

Daarna kunt u in elke terminal `code .` tikken om VS Code in de huidige map te
openen.

## 6. De cursus binnenhalen

```bash
cd ~
mkdir -p projecten
cd projecten
```

### Optie A — met git (standaard aanwezig op macOS)

```bash
git clone https://github.com/TaliaMarine/learning-python-course.git
cd learning-python-course
```

### Optie B — als ZIP-bestand

1. Ga naar <https://github.com/TaliaMarine/learning-python-course>.
2. Klik op de groene knop **Code** en daarna op **Download ZIP**.
3. Pak het bestand uit in uw projectenmap.
4. In de terminal:

```bash
cd learning-python-course-main
```

## 7. Alles samen testen

Vanuit de map `learning-python-course`:

```bash
uv run python --version
```

De eerste keer zal uv Python 3.14 ophalen en een afgezonderde omgeving
aanmaken. Dit duurt even. Daarna moet u `Python 3.14.x` zien.

Open vervolgens VS Code:

```bash
code .
```

U bent klaar om met [les 1](../lessen/les-01-eerste-programma/) te beginnen.
