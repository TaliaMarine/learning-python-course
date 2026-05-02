# Wat kan u hierna leren?

Deze cursus legt de basis. Hieronder vindt u de logische volgende stappen,
gegroepeerd per thema. Elk thema kan als een vervolgmodule uitgewerkt worden.

## 1. Object-georiënteerd programmeren (OOP)

- Klassen en objecten (`class`, `__init__`, `self`)
- Instantie- en klassemethoden
- Overerving, samenstelling, polymorfisme
- Bijzondere methoden (`__str__`, `__repr__`, `__eq__`, context managers)
- `dataclasses` en `enum` uit de standaardbibliotheek

## 2. Tests schrijven

- `assert`-statements als eenvoudige controle
- `unittest` uit de standaardbibliotheek
- `pytest`: fixtures, parametrize, coverage
- Test-driven development (TDD) als werkwijze

## 3. Werken met externe pakketten en virtuele omgevingen

- Pakketten installeren met `uv add`
- Versiebeheer en lockfiles (`uv.lock`)
- Eigen pakketten publiceren op PyPI
- Semantische versienummering

## 4. Gegevens verwerken op grote schaal

- `pandas` voor tabelstructuren
- `polars` als modern alternatief
- `matplotlib` en `plotly` voor grafieken
- Jupyter notebooks voor exploratief werk

## 5. Webapplicaties en API's

- HTTP-verzoeken versturen met `httpx` of `requests`
- Webpagina's parsen met `beautifulsoup4`
- Een eigen API bouwen met `FastAPI`
- Authenticatie en API-sleutels veilig beheren

## 6. Databases

- SQLite uit de standaardbibliotheek (`sqlite3`)
- ORM's gebruiken (`SQLModel`, `SQLAlchemy`)
- Gegevens importeren en exporteren

## 7. Automatisering en scripts in productie

- Command-line argumenten met `argparse` of `typer`
- Logging in plaats van `print`
- Geplande taken (cron, Windows Task Scheduler)
- Omgevingsvariabelen en `.env`-bestanden

## 8. Typechecking en codekwaliteit

- Type hints grondig (`list[int]`, `dict[str, float]`, `Optional`, `Union`)
- `mypy` of `pyright` als type-checker
- Formatters: `ruff format`
- Linters: `ruff check`

## 9. Asynchroon programmeren

- `async` / `await`
- `asyncio` en event loops
- Wanneer asynchroon zinvol is (en wanneer niet)

## 10. Veilig programmeren

- Invoer valideren en saneren
- Geen `eval()` op externe data
- Gevoelige gegevens buiten de code houden
- Afhankelijkheden up-to-date houden

Bekijk ook **bijlage B** voor verbeteringen op de vereenvoudigingen die in deze
cursus werden toegepast om het leerproces eenvoudig te houden.
