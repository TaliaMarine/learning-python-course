# Installatie op Ubuntu (en andere Linux-distributies)

Deze gids is geschreven voor **Ubuntu 22.04 of recenter**. Gebruikt u een
andere distributie? Vervang `apt` dan door uw eigen pakketbeheerder
(`dnf` voor Fedora, `pacman` voor Arch, …). De rest blijft geldig.

## 1. De terminal openen

Druk op `Ctrl` + `Alt` + `T`. Er verschijnt een venster met een prompt zoals:

```
uwnaam@computer:~$
```

### Enkele basiscommando's

| Commando | Wat doet het? |
|---|---|
| `pwd` | Toont de huidige map. |
| `ls` | Toont de inhoud van de huidige map. |
| `cd mapnaam` | Gaat naar een submap. |
| `cd ..` | Gaat één map omhoog. |
| `clear` | Leegt het terminalvenster. |

## 2. De pakketbeheerder bijwerken

```bash
sudo apt update
sudo apt upgrade -y
```

U zal uw wachtwoord moeten ingeven. Dat is normaal — `sudo` betekent dat u
een commando met beheerdersrechten uitvoert.

## 3. Python 3.14 installeren

Ubuntu 24.04 en ouder bevatten standaard geen Python 3.14. Gebruik daarom de
**deadsnakes**-software-afhankelijkheid:

```bash
sudo apt install -y software-properties-common
sudo add-apt-repository -y ppa:deadsnakes/ppa
sudo apt update
sudo apt install -y python3.14 python3.14-venv
```

Op Ubuntu 26.04 en recenter kan `python3.14` rechtstreeks uit de
standaardbronnen komen. Probeer dan eerst:

```bash
sudo apt install -y python3.14 python3.14-venv
```

### Verifiëren

```bash
python3.14 --version
```

U moet iets zien als `Python 3.14.0`.

> **Merk op.** uv kan zelf ook Python 3.14 downloaden. Als de bovenstaande
> stap lastig blijkt, kunt u die overslaan: uv zal bij het eerste gebruik
> automatisch een geschikte Python installeren.

## 4. uv installeren

De aanbevolen manier op Linux is het officiële script:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Sluit daarna de terminal en open een nieuwe, zodat uv beschikbaar wordt in
uw PATH.

### Verifiëren

```bash
uv --version
```

## 5. Visual Studio Code installeren

### Optie A — via de Microsoft-apt-bron (aanbevolen)

```bash
sudo apt install -y wget gpg
wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
sudo install -D -o root -g root -m 644 packages.microsoft.gpg /etc/apt/keyrings/packages.microsoft.gpg
echo "deb [arch=amd64,arm64,armhf signed-by=/etc/apt/keyrings/packages.microsoft.gpg] https://packages.microsoft.com/repos/code stable main" | sudo tee /etc/apt/sources.list.d/vscode.list > /dev/null
rm -f packages.microsoft.gpg
sudo apt update
sudo apt install -y code
```

### Optie B — via Snap

```bash
sudo snap install code --classic
```

### De Python-extensie installeren

Start VS Code met `code` in de terminal. Druk op `Ctrl` + `Shift` + `X`, tik
`Python` in de zoekbalk en installeer de extensie van **Microsoft**
(die heet gewoon *Python*).

## 6. De cursus binnenhalen

```bash
cd ~
mkdir -p projecten
cd projecten
```

### Optie A — met git

```bash
sudo apt install -y git   # enkel indien git nog niet aanwezig
git clone https://github.com/TaliaMarine/learning-python-course.git
cd learning-python-course
```

### Optie B — als ZIP-bestand

```bash
sudo apt install -y unzip
wget https://github.com/TaliaMarine/learning-python-course/archive/refs/heads/main.zip
unzip main.zip
cd learning-python-course-main
```

## 7. Alles samen testen

Vanuit de map `learning-python-course`:

```bash
uv run python --version
```

De eerste keer zal uv indien nodig Python 3.14 downloaden en een afgezonderde
omgeving aanmaken. Daarna moet u `Python 3.14.x` zien.

Open vervolgens VS Code:

```bash
code .
```

U bent klaar om met [les 1](../lessen/les-01-eerste-programma/) te beginnen.
