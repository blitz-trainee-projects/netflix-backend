<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Welkom bij het Netflix-leertraject

In dit traject bouw je de **backend van een videodienst zoals Netflix**. Je maakt een API waarmee je abonnementen kunt opvragen en films kunt aanmaken, opvragen, wijzigen en verwijderen. Er is geen frontend: je test alles met **Postman**.

Het doel is niet om Netflix na te bouwen. Het doel is dat je leert hoe een echte backend in elkaar zit: hoe een request binnenkomt, door je code loopt en als rij in een database belandt.

## Wat je leert

- Een **REST API** bouwen met FastAPI en aanroepen met Postman.
- **CRUD**: Create, Read, Update en Delete.
- Code opdelen volgens het **Controller-Service-Repository-patroon** (CSR).
- Die code ombouwen naar **hexagonal architecture**: ports & adapters, dependency inversion en een kern die niets van HTTP of de database weet.
- **Objectgeoriënteerd programmeren** in een echt project: classes, constructors, overerving en eigen exceptions.
- Werken met een **ORM** (Peewee) in plaats van losse SQL.
- Een **clouddatabase** in Azure opzetten en beveiligd verbinden.
- **Validatie en foutafhandeling** met de juiste HTTP-statuscodes.
- Werken met **Git, branches en pull requests**.

## Wat je al moet kennen

- De basis van Python: variabelen, functies, lijsten, dictionaries, loops en exceptions.
- Wat een class en een object zijn.
- Een beetje SQL en Git is handig, maar niet nodig om te beginnen.

## Hoe het traject werkt

Je bouwt de applicatie **laag voor laag**. Elke laag levert een werkende applicatie op en bouwt voort op de vorige. Er zit geen planning in dagen aan vast: je gaat in je eigen tempo door en je trainer bepaalt samen met jou waar je stopt.

- **Basis (laag 0 tot en met 2):** dit doet iedereen. Hierna heb je een complete CRUD-API op een clouddatabase.
- **Uitbreiding (laag 3 en 4):** je bouwt je werkende app om naar hexagonal architecture, en daarna naar een modular monolith met bewaakte grenzen tussen modules. Van buiten verandert er niets, van binnen alles.
- **Uitbreiding (laag 5 en 6):** je app krijgt gezelschap. Eerst geeft hij gebeurtenissen door aan je filmadviseur. Daarna maak je hem sneller, veiliger en zichtbaar, en zet je hem op Azure.

**Per laag doe je dit:**

1. Maak een branch, bijvoorbeeld `laag-2-films`. In [Git in PyCharm](../git/00-git-in-pycharm.md) staat hoe.
2. Werk de opdrachten af. Elk onderdeel eindigt met een **Klaar als**-lijst. Ga pas door als alles klopt.
3. Open een **pull request** naar `main`. Je trainer reviewt je code.
4. Geef een korte **demo** aan je trainer in Postman, en beantwoord de vragen die erbij horen.
5. Verwerk de feedback, merge en begin aan de volgende laag.

## Werken met AI

Je **typt de code zelf**. AI gebruik je alleen als uitleg, net als een collega aan wie je iets vraagt. Zo leer je het echt.

1. **Laat geen code schrijven.** Vraag wel: “Wat betekent deze foutmelding?” of “Wat doet `backref` in Peewee?”
2. **Zet AI-codesuggesties uit** in je editor.
3. **Commit niets wat je niet kunt uitleggen.** In de demo kan elke regel ter sprake komen.

**Uitzondering: laag 4, 5 en 6.** Daar werk je met Claude Code, en mag de agent de code schrijven. Regel 3 geldt dan nog steeds. Zie [laag 4](laag-4-modular-monolith.md#werken-met-claude-code).

## Overzicht

| Laag | Onderwerp | Wat er nieuw is | Soort |
|---|---|---|---|
| 0 | [Werkplek](laag-0-werkplek.md) | Tools, Azure, database, `.env`, eerste pull request | Basis |
| 1 | [Postman en het skelet](laag-1-postman-en-skelet.md) | HTTP, Postman, de CSR-lagen volgen | Basis |
| 2 | [Films](laag-2-films.md) | Eerste volledige CRUD, validatie, foutafhandeling | Basis |
| 3 | [Hexagonal architecture](laag-3-hexagonal.md) | Ports & adapters, dependency inversion, entities, DTO's, Unit of Work | Uitbreiding |
| 4 | [Modular monolith](laag-4-modular-monolith.md) | Abonnementen als module, grenzen afdwingen met import-linter | Uitbreiding |
| 5 | [Data en events](laag-5-data-en-events.md) | Indexen meten, een outbox en een worker: een nieuwe film komt vanzelf in je filmadviseur | Uitbreiding |
| 6 | [Schaal, security en deployment](laag-6-schaal-security-deployment.md) | Een cache, een threat model, logs met een request-id, en deployen naar Azure met Terraform en GitHub Actions | Uitbreiding |

## Uitgangspunten

| Onderdeel | Keuze |
|---|---|
| Taal | Python 3.13 |
| API | FastAPI, met gewone `def`-functies |
| ORM | Peewee |
| Validatie | Pydantic |
| Database | Azure Database for PostgreSQL, vanaf het begin in de cloud. Er is geen lokale database. |
| Testen | Postman |
| Structuur | Controller-Service-Repository in laag 0 tot en met 2, hexagonal architecture vanaf laag 3. Allebei objectgeoriënteerd. Zie [Architectuur](../architectuur.md). |
| Startpunt | Een skelet met één werkend voorbeeld door alle lagen: de abonnementen. Films en de rest bouw je zelf. |
| Accounts | Je maakt zelf een gratis Azure-account aan (creditcard of debitcard en telefoonnummer nodig) en gratis accounts bij Postman en GitHub. |
| Inloggen | Zit niet in dit traject. De API heeft geen wachtwoorden en iedereen mag elk endpoint aanroepen. |
| Werkplek | Windows met PyCharm, zonder terminal. Je installeert alles via gecontroleerde downloadlinks en doet het bouwen, starten en Git-werk in PyCharm. |

## Bronnen

Deze bronnen gebruik je het hele traject als naslag. Ze zijn in het Engels.

| Bron | Soort | Waarvoor |
|---|---|---|
| [FastAPI-tutorial](https://fastapi.tiangolo.com/tutorial/) | Docs | Alles over routes, parameters en responses |
| [Peewee-quickstart](https://docs.peewee-orm.com/en/latest/peewee/quickstart.html) | Docs | Modellen en queries |
| [Peewee met frameworks](https://docs.peewee-orm.com/en/latest/peewee/framework_integration.html) | Docs | Verbindingen beheren in FastAPI |
| [Overzicht van HTTP (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) | Docs | Wat HTTP is |
| [HTTP-methodes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods) | Docs | GET, POST, PUT en DELETE |
| [HTTP-statuscodes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) | Docs | Wat elke statuscode betekent |
| [Postman Beginner's Course](https://www.youtube.com/watch?v=VywxIQ2ZXw4) | Video, ± 2 uur | Postman van begin tot eind. De video is ouder dan de huidige app, dus sommige schermen zien er anders uit. |
| [Python en Azure PostgreSQL](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/connect-python) | Docs | Hoe Python verbindt met Azure. Gebruikt geen Peewee, maar laat goed zien wat er onder de motorkap gebeurt. |

---

[Laag 0 – Werkplek →](laag-0-werkplek.md)
