<img src="docs/assets/blitz-logo.png" alt="Blitz" width="200">

# Netflix-backend

Je bouwt de backend van een videodienst zoals Netflix, in Python. Er is geen frontend: je roept je API aan met Postman en de gegevens staan in een PostgreSQL-database in Microsoft Azure. Deze repository is je werkplek: hier bouw je de applicatie laag voor laag op.

## Begin hier

1. Lees de [introductie](docs/opdrachten/00-introductie.md).
2. Lees het [MVP-document](docs/netflix-mvp.md): wat de applicatie moet kunnen.
3. Lees de [uitleg over de architectuur](docs/architectuur.md): hoe de code in elkaar zit.
4. Start met [laag 0 – Werkplek](docs/opdrachten/laag-0-werkplek.md).

## Lagen

Elke laag levert een werkende applicatie op. Je werkt ze op volgorde af en stopt waar je tijd op is.

| Laag | Onderwerp | Soort |
|---|---|---|
| 0 | [Werkplek](docs/opdrachten/laag-0-werkplek.md) | Basis |
| 1 | [Postman en het skelet](docs/opdrachten/laag-1-postman-en-skelet.md) | Basis |
| 2 | [Films](docs/opdrachten/laag-2-films.md) | Basis |
| 3 | [Hexagonal architecture](docs/opdrachten/laag-3-hexagonal.md) | Uitbreiding |
| 4 | [Modular monolith](docs/opdrachten/laag-4-modular-monolith.md) | Uitbreiding |
| 5 | [Data en events](docs/opdrachten/laag-5-data-en-events.md) | Uitbreiding |
| 6 | [Schaal, security en deployment](docs/opdrachten/laag-6-schaal-security-deployment.md) | Uitbreiding |

## Handleidingen

| Handleiding | Gebruik je bij |
|---|---|
| [Azure – de basis](docs/azure/00-azure-basis.md) | Altijd: begrippen, kosten en opruimen |
| [Azure – account aanmaken](docs/azure/01-account-aanmaken.md) | Laag 0 |
| [Azure – PostgreSQL-database](docs/azure/02-postgresql.md) | Laag 0 |
| [Git in PyCharm](docs/git/00-git-in-pycharm.md) | Laag 0 en verder |
| [Postman – uitleg](docs/postman/00-postman-uitleg.md) | Laag 1 en verder |

## Structuur

Zo ziet het skelet eruit. In [laag 3](docs/opdrachten/laag-3-hexagonal.md) bouw je het om naar hexagonal architecture, met een map per feature. Hoe dat eruitziet, staat in de [architectuur](docs/architectuur.md).

```
netflix-backend/
├── README.md
├── requirements.txt
├── env.example         ← voorbeeld; je eigen .env komt nooit in git
├── run.py              ← hiermee start je de app
├── app/
│   ├── main.py         ← start de app en koppelt alles aan elkaar
│   ├── config.py       ← leest de instellingen uit .env
│   ├── database.py     ← de Peewee-verbinding
│   ├── exceptions.py   ← eigen fouten
│   ├── controllers/    ← HTTP: routes, requests en responses
│   ├── services/       ← business rules en transacties
│   ├── repositories/   ← alle queries
│   ├── models/         ← Peewee-modellen: de tabellen
│   └── schemas/        ← Pydantic-schema's: wat er in en uit de API gaat
└── docs/
```

## Lokaal starten

Je hebt hiervoor geen terminal nodig. Alles gaat via PyCharm.

**De eerste keer**

1. Clone je repository in PyCharm, met [stap 1 van de handleiding](docs/git/00-git-in-pycharm.md).
2. Maak een virtual environment. Biedt PyCharm dat zelf aan, kies dan **Create a virtual environment using requirements.txt**. Anders: druk op `Ctrl+Alt+S`, ga naar **Python** → **Interpreter** en kies **Add Interpreter** → **Add Local Interpreter** → **Virtualenv**. Kies Python 3.13 als basis, zet de map op `.venv` in je project en klik op **OK**.
3. Open `requirements.txt`. Klik in de balk bovenin op **Install requirements** en wacht tot dat klaar is.
4. Klik met rechts op de hoofdmap van je project en kies **New** → **File**. Noem het bestand `.env` en kopieer de inhoud van `env.example` erin.
5. Vul je gegevens in. Stap 4 van de [Azure-handleiding](docs/azure/02-postgresql.md) laat zien hoe.

**Elke keer**

1. Klik met rechts op `run.py` en kies **Run 'run'**. Daarna kan het ook met de groene pijl rechtsboven of `Shift+F10`.
2. In het venster **Run** onderin zie je wat de app doet. Staat er `Application startup complete`, dan draait de API op `http://127.0.0.1:8000`.
3. Sla je een Python-bestand op, dan herstart de app vanzelf. Na een wijziging in `.env` moet je zelf herstarten.
4. Stoppen doe je met het rode vierkantje of `Ctrl+F2`.

## Mijn fouten en oplossingen

1. psycopg2.OperationalError: connection to server at "netflix-db-jeipe.postgres.database.azure.com" (20.234.11.220), port 5432 failed: FATAL:  password authentication failed for user "netflixadmin_jeipe"
2. peewee.OperationalError: connection to server at "netflix-db-jeipe.postgres.database.azure.com" (20.234.11.220), port 5432 failed: timeout expired
3. File "C:\Users\jeipe\PycharmProjects\netflix-backend\.venv\Lib\site-packages\pydantic\main.py", line 280, in __init__ validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for Settings
db_host
Field required [type=missing]