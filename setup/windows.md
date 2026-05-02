# Installatie op Windows

Deze gids gaat uit van **Windows 10 of 11**. U heeft beheerdersrechten nodig
om software te installeren.

## 1. De terminal (PowerShell) openen

Druk op de **Windows-toets**, tik `powershell` en druk op Enter. Er verschijnt
een venster met een tekstprompt zoals:

```
PS C:\Users\uwnaam>
```

Dit is de terminal waarin u de volgende commando's zult uittypen.

### Enkele basiscommando's

| Commando | Wat doet het? |
|---|---|
| `pwd` | Toont de huidige map (*print working directory*). |
| `ls` | Toont de inhoud van de huidige map. |
| `cd mapnaam` | Gaat naar een submap. |
| `cd ..` | Gaat één map omhoog. |
| `cls` | Leegt het terminalvenster. |

## 2. Python 3.14 installeren

Windows heeft geen centrale pakketbeheerder zoals Linux, maar **winget** is
sinds Windows 10 ingebouwd. U kan kiezen tussen winget of een klassiek
installatiebestand.

### Optie A — winget (aanbevolen)

```powershell
winget install --id Python.Python.3.14 -e
```

Sluit de terminal na de installatie en open een **nieuwe** terminal zodat de
wijzigingen actief worden.

### Optie B — installatiebestand van python.org

1. Ga naar <https://www.python.org/downloads/>.
2. Klik op de gele knop **Download Python 3.14.x**.
3. Open het gedownloade bestand.
4. **Vink de optie "Add python.exe to PATH" aan** onderaan het installatievenster.
5. Klik op **Install Now** en volg de stappen.

### Verifiëren

Open een nieuwe terminal en typ:

```powershell
python --version
```

U moet iets zien als `Python 3.14.0`. Ziet u een foutmelding, controleer dan
of de optie "Add to PATH" effectief was aangevinkt.

## 3. uv installeren

### Optie A — winget (aanbevolen)

```powershell
winget install --id=astral-sh.uv -e
```

### Optie B — officieel installatiescript

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Verifiëren

Sluit en heropen de terminal, en typ:

```powershell
uv --version
```

U moet een versienummer zien.

## 4. Visual Studio Code installeren

### Optie A — winget (aanbevolen)

```powershell
winget install --id Microsoft.VisualStudioCode -e
```

### Optie B — installatiebestand

1. Ga naar <https://code.visualstudio.com/>.
2. Klik op **Download for Windows**.
3. Open het installatiebestand.
4. Belangrijk: vink tijdens de installatie **Add to PATH** aan.

### De Python-extensie installeren

1. Start VS Code.
2. Druk op `Ctrl` + `Shift` + `X` om het paneel **Extensions** te openen.
3. Tik `Python` in de zoekbalk.
4. Installeer de extensie van **Microsoft** (die heet gewoon *Python*).

## 5. De cursus binnenhalen

Kies zelf een map waarin u wil werken, bijvoorbeeld `C:\Users\uwnaam\projecten`.
Open een terminal en typ:

```powershell
cd $HOME
mkdir projecten -Force
cd projecten
```

Haal vervolgens de cursus op. Dit kan op twee manieren:

### Optie A — met git (vereist [Git for Windows](https://git-scm.com/download/win))

```powershell
winget install --id Git.Git -e
git clone https://github.com/TaliaMarine/learning-python-course.git
cd learning-python-course
```

### Optie B — als ZIP-bestand

1. Ga naar <https://github.com/TaliaMarine/learning-python-course>.
2. Klik op de groene knop **Code** en daarna op **Download ZIP**.
3. Pak het bestand uit in uw projectenmap.
4. In de terminal:

```powershell
cd learning-python-course-main
```

## 6. Alles samen testen

Vanuit de map `learning-python-course` typt u:

```powershell
uv run python --version
```

De eerste keer zal uv Python 3.14 downloaden en een afgezonderde omgeving
aanmaken. Dit duurt even. Daarna moet u `Python 3.14.x` zien.

Open vervolgens VS Code in deze map:

```powershell
code .
```

U bent klaar om met [les 1](../lessen/les-01-eerste-programma/) te beginnen.
