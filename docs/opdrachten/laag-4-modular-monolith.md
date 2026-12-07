<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 4 – Modular monolith

*Uitbreiding*

**Leerdoel:** je maakt van je app een modular monolith. Films en abonnementen worden twee modules met dezelfde opbouw, in hetzelfde proces en dezelfde database. De grenzen tussen die modules leg je vast in contracten, en een tool controleert die contracten.

**Eindresultaat:** de app doet precies hetzelfde als na laag 3, en alle Postman-tests zijn nog groen. De oude CSR-mappen zijn weg. `lint-imports` controleert dat films en abonnementen elkaars binnenkant niet kennen.

**Branch:** `laag-4-modular-monolith`

**Vorm:** je doet deze laag **zelfstandig**, met Claude Code. Jij stuurt de agent, en jij bewaakt de grenzen met je contracten.

**Bronnen:** [Architectuur, deel 2](../architectuur.md) en de [documentatie van import-linter](https://import-linter.readthedocs.io/en/stable/). Daarin vind je de contracttypes [`forbidden`](https://import-linter.readthedocs.io/en/stable/contract_types/forbidden/), [`layers`](https://import-linter.readthedocs.io/en/stable/contract_types/layers/) en [`independence`](https://import-linter.readthedocs.io/en/stable/contract_types/independence/). Bij de stappen staan artikelen, video's en docs die erbij horen, en onderaan staat wat je na de oplevering leest.

**Voor je begint:** deze laag bouwt voort op deel 1 van de opdracht *Architectuurstijlen*. Daar heb je je eerste `.importlinter` gemaakt. Heb je dat deel nog niet gedaan, doe het dan eerst.

Een modular monolith is nog steeds **één proces met één database**. Je start hem met `run.py` en je zet hem in één keer naar Azure. Het verschil met een gewone monolith zit binnenin. Elke module heeft een eigen map, en er zijn afspraken over wie wat mag importeren. Een map is pas een module als je de deur kunt bewaken.

Dit is weer een **refactor**: de code verandert, het gedrag niet. Draai na elke stap je Postman-collectie én `lint-imports`, en commit na elke stap.

---

## Werken met Claude Code

In deze laag geldt een uitzondering op [Werken met AI](00-introductie.md#werken-met-ai): **Claude Code mag alle code en alle contracten schrijven.** Jij stuurt de agent, reviewt elke wijziging en kunt elke regel uitleggen.

1. Maak de branch `laag-4-modular-monolith`.
2. Zet in `CLAUDE.md` wat de agent moet weten. Na elke stap moeten `lint-imports` en je Postman-collectie groen zijn, en de agent commit na elke stap. Hoe `CLAUDE.md` werkt, lees je in [Claude Code – Memory](https://code.claude.com/docs/en/memory).
3. Start in **plan mode**. Lees het plan, pas het aan, en keur het pas daarna goed. Hoe plan mode werkt, staat in [Claude Code – Common workflows](https://code.claude.com/docs/en/common-workflows).
4. Lees na elke stap de diff. Snap je een regel niet, vraag het dan aan de agent voordat je verdergaat.
5. Doe 4.0 en 4.1 zelf. Vanaf 4.2 mag de agent het werk doen.
6. Bij 4.4 laat je de agent per punt iets stukmaken. Voorspel eerst zelf wat er gebeurt, en kijk dan of je gelijk had.

Meer tips: [Claude Code – Best practices](https://code.claude.com/docs/en/best-practices).

---

## 4.0 Voorbereiding

### Opdracht

1. Kijk en lees:
   - [CodeOpinion – The Modular Monolith: Scale Without Microservices](https://www.youtube.com/watch?v=bm_sBM4XVm8) (video, 12 min). Logische en fysieke grenzen, en waarom twintig microservices voor vijfhonderd gebruikers een val is.
   - [Kraken – How we organise our very large Python monolith](https://blog.europython.eu/kraken-technologies-how-we-organize-our-very-large-pythonmonolith/) (6 min). Schrijf op hoeveel ontwikkelaars er aan die ene Python-app werken, en hoe ze voorkomen dat modules door elkaar gaan lopen.
   - [David Seddon – Meet Import Linter](https://seddonym.me/2019/05/20/meet-import-linter/) (4 min). Geschreven door de maker van de tool: waarom hij bestaat.
2. Open je `.importlinter` uit deel 1 en draai `lint-imports` in de terminal van PyCharm, vanuit de root van de repo. Hoe dat werkt, staat in [import-linter – Run](https://import-linter.readthedocs.io/en/stable/get_started/run/).
3. Probeer een contract te schrijven dat zegt: "niets buiten abonnementen mag de binnenkant van abonnementen importeren". Lukt dat niet, schrijf dan op waarom niet.

### Klaar als

- [ ] Je kunt het verschil uitleggen tussen een **codegrens** en een **deploybare eenheid**, met een voorbeeld uit je eigen app.
- [ ] Je kunt uitleggen waarom het contract voor abonnementen nu nog niet te schrijven is.
- [ ] `lint-imports` draait, en je contracten voor films zijn groen.

---

## 4.1 De check vastleggen

### Opdracht

In deel 1 draaide je `lint-imports` één keer. Nu leg je de check vast in de repo, zodat iedereen die de repo clonet hem ook kan draaien.

1. Zet `import-linter` in je requirements ([Install](https://import-linter.readthedocs.io/en/stable/get_started/install/)). Kies: zet je hem in `requirements.txt`, of maak je een apart `requirements-dev.txt`? Er is meer dan één goed antwoord, maar je moet je keuze kunnen uitleggen.
2. Zorg dat `.importlinter` in de root van de repo staat ([Configure](https://import-linter.readthedocs.io/en/stable/get_started/configure/)) en deze drie contracten heeft:

| Contract | Type | Wat het bewaakt |
|---|---|---|
| Films importeren niets uit de CSR-mappen | `forbidden` | `app.movies` importeert niets uit `app.controllers`, `app.services`, `app.repositories`, `app.models` of `app.schemas` |
| De lagen van films | `layers` | `adapters` → `application` → `domain`, en nooit andersom |
| De kern kent geen frameworks | `forbidden` | `app.movies.domain` en `app.movies.application` importeren geen `fastapi`, `pydantic` of `peewee` |

3. Zet in `README.md` hoe je de check draait.

### Klaar als

- [ ] `lint-imports` geeft drie keer `KEPT`.
- [ ] In de README staat in één regel hoe je de check draait.
- [ ] Je kunt uitleggen waarom het derde contract `include_external_packages = True` nodig heeft.

---

## 4.2 Abonnementen naar `app/plans/`

### Opdracht

Zet nu de abonnementen om naar `app/plans/`, met dezelfde opbouw als films. Dus ook met een entity, een port, een Peewee-adapter, DTO's, drie mappers (`PlanSchemaMapper`, `PlanDtoMapper` en `PlanModelMapper`) en de `UnitOfWork` uit `app/shared/`. Dit keer krijg je geen stappenplan: alles wat je nodig hebt, heb je bij films al gedaan. Kijk bij twijfel terug in [laag 3](laag-3-hexagonal.md).

> **Let op.** Zet bij **Refactor** → **Move** en **Rename** het vinkje **Search for text occurrences** weer uit.

**Ter inspiratie:** [HomeFlix](https://github.com/lucaschf/homeflix) is een zelfgehoste "Netflix" in FastAPI, opgebouwd als modular monolith. Bekijk de mappen in `src/modules/`: elke module heeft daar `domain`, `application`, `infrastructure` en `presentation`. Wat komt overeen met jouw `app/movies/`, en wat noemen zij anders? Netflix zelf schreef over dezelfde opbouw in [Ready for changes with Hexagonal Architecture](https://netflixtechblog.com/ready-for-changes-with-hexagonal-architecture-b315ec967749) (Netflix Tech Blog, 9 min).

Er zijn vier dingen die bij films niet voorkwamen:

- **De entity heeft regels die nu nergens staan.** In [§3.1 van het MVP](../netflix-mvp.md) staat dat `monthly_price` 0 of hoger is en `max_profiles` 1 of hoger. Op dit moment controleert geen enkel bestand dat. Die regels komen in de entity. En `name` moet uniek zijn: hoort die regel in de entity, of ergens anders?
- **`seed_default_plans` maakt bij het starten drie abonnementen aan.** Waar hoort die code nu?
- **`get_cheapest_plan` bevat echte logica.** Hoort die in de service, in de entity of in de repository? Er is meer dan één goed antwoord.
- **De naam van de tabel.** Peewee leidt de naam van een tabel af van de naam van de class. Open DBeaver en kijk welke tabellen er voor films staan. Wat gebeurde er toen je `Movie` hernoemde naar `MovieModel`? Zorg dat de abonnementen in hun bestaande tabel blijven staan, ook als je de Peewee-class een andere naam geeft. Zoek in de [Peewee-documentatie over modellen](https://docs.peewee-orm.com/en/latest/peewee/models.html) op hoe je de naam van een tabel vastzet.

### Klaar als

- [ ] Alle Postman-tests zijn groen, ook `GET /plans/cheapest`.
- [ ] Een abonnement met een negatieve prijs kan niet bestaan.
- [ ] In DBeaver staat nog steeds één tabel met abonnementen, met de drie standaardabonnementen erin.
- [ ] Je kunt je keuzes voor `get_cheapest_plan` en voor de uniekheid van `name` uitleggen.

---

## 4.3 Oude mappen weg, nieuwe contracten

### Opdracht

1. Als alles verhuisd is, zijn de mappen `controllers`, `services`, `repositories`, `models` en `schemas` leeg. Gooi ze weg.
2. Het eerste contract uit 4.1 bewaakt nu niets meer. Vervang het door contracten die bij een modular monolith horen:

| Contract | Type | Wat het bewaakt |
|---|---|---|
| Films en abonnementen zijn onafhankelijk | `independence` | `app.movies` en `app.plans` importeren niets van elkaar |
| De lagen van elke module | `layers` | `adapters` → `application` → `domain`, voor films **en** voor abonnementen |
| De kern kent geen frameworks | `forbidden` | `domain` en `application` van beide modules importeren geen `fastapi`, `pydantic` of `peewee` |
| Shared kent geen modules | `forbidden` | `app.shared` importeert niets uit `app.movies` of `app.plans` |

Tip voor het tweede contract: zoek op de pagina over [`layers`](https://import-linter.readthedocs.io/en/stable/contract_types/layers/) naar `containers`. Dan schrijf je de lagen één keer op, voor alle modules.

3. Draai `lint-imports`. Is er een contract rood, lees dan de keten die de tool laat zien. Los het op in je code, niet in het contract.
4. Leg je `.importlinter` naast het blok `[tool.importlinter]` in de [`pyproject.toml` van HomeFlix](https://github.com/lucaschf/homeflix/blob/main/pyproject.toml). Zij gebruiken dezelfde contracttypes, maar dan voor elf modules. Kijk vooral naar `ignore_imports`: hoe gaan zij om met een import die eigenlijk niet mag, maar die ze nog niet hebben opgelost? Lees daarna [David Seddon – Six lines of code to prevent Python spaghetti](https://seddonym.me/2025/11/12/six-lines-of-code/) (5 min). Waarom zou zo'n lijst met uitzonderingen alleen korter mogen worden?
5. Kijk [CodeOpinion – You're Building Modular Monoliths All Wrong](https://www.youtube.com/watch?v=I4dC_lqS_I8) (video, 10 min). Een groene `lint-imports` betekent nog niet dat je modules goed gekozen zijn. Welk punt uit de video geldt ook voor jouw films en abonnementen?

### Klaar als

- [ ] De oude mappen zijn weg.
- [ ] `lint-imports` geeft vier keer `KEPT`.
- [ ] `main.py` is het enige bestand dat zowel films als abonnementen importeert. Je kunt uitleggen waarom dat mag, en waarom `main.py` in geen enkel contract als bron staat.
- [ ] Alle Postman-tests zijn groen.

---

## 4.4 Maak het stuk

### Opdracht

Doe dit één voor één en herstel het daarna.

1. Zet bovenaan `movie_service.py` een import van `PeeweePlanRepository`. Draai `lint-imports`. Welke contracten breken er, en welke keten laat de tool zien?
2. Zet in `main.py` de regel uit die de router van abonnementen aan de app hangt. Werken de films nog? Wat had je moeten deployen om abonnementen uit te zetten? Wat zegt dat over het verschil tussen een module en een service?
3. Maak in de root van de repo een tijdelijk script `proef_transactie.py`, dus buiten `app/` en buiten de contracten. Open daarin één `with PeeweeUnitOfWork():`-blok. Sla binnen dat blok via `PeeweeMovieRepository` een film op en via `PeeweePlanRepository` een abonnement. Gooi vóór het einde van het blok een `Exception`. Draai het script en kijk in DBeaver: wat staat er nu in de database? Wat zou er gebeuren als abonnementen een aparte service waren, met een eigen database? Gooi het script daarna weg.
4. **Denkvraag, niet bouwen.** Stel dat er een regel bijkomt: een film van 18+ mag je alleen kijken met een abonnement van minstens 4 profielen. Dan moet films iets weten van abonnementen. Hoe laat je dat toe zonder het `independence`-contract weg te gooien? Denk aan wat je in laag 3 hebt geleerd over ports.

### Klaar als

- [ ] Je kunt per punt uitleggen wat er gebeurt en waarom.
- [ ] Je code is weer hersteld, en `lint-imports` en Postman zijn groen.

---

## Bonus A – Abonnementen als microservice

*Optioneel. Werk op een aparte branch, bijvoorbeeld `bonus-microservice`, en merge die niet.* Het doel is voelen wat een procesgrens kost, niet je app echt opsplitsen.

### Opdracht

1. **Eerst in de monolith.** Geef films een port `PlanLookup`, met een adapter die `PlanService` aanroept. Maak een endpoint dat zegt of een 18+-film kijkbaar is met een bepaald abonnement (minstens 4 profielen). Sta in `ignore_imports` precies die ene import van de adapter toe, zoals HomeFlix dat doet.
2. **Abonnementen als eigen proces.** Laat abonnementen draaien als een tweede FastAPI-app op poort 8001, met een eigen database (een SQLite-bestand) en een nieuw endpoint `POST /plans`. Vervang bij films de adapter door een HTTP-adapter. Dat is één nieuw bestand en één regel in `main.py`. De port blijft hetzelfde.
3. **Proef 1.** Zet de service van abonnementen uit. Wat geeft het kijkbaar-endpoint dan terug? Zorg voor een timeout en een nette 503.
4. **Proef 2.** Herhaal de transactieproef uit 4.4, maar nu over twee processen. Sla een film op via de API en een abonnement via de service van abonnementen, en gooi daarna een fout. Wat blijft er in de databases staan? Waarom is dat anders dan in 4.4?
5. **Proef 3.** Start de frontend. Wat ziet een kijker als de service van abonnementen plat ligt?

### Klaar als

- [ ] Bij stap 1 zijn alle contracten groen, met één uitzondering in `ignore_imports`.
- [ ] Bij stap 2 heb je voor de overstap naar HTTP alleen een adapter en `main.py` aangepast.
- [ ] Je hebt een notitie van vijf regels: wat je moest bouwen, wat je kwijtraakte, en wanneer je dit wél zou doen.

**Bronnen:** [microservices.io – Database per service](https://microservices.io/patterns/data/database-per-service.html) (5 min), [Requests – Timeouts](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts), [Peewee – Database](https://docs.peewee-orm.com/en/latest/peewee/database.html) (voor de SQLite-database van abonnementen), [FastAPI – Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/) (routers over apps verdelen).

---

## Bonus B – Serverless

*Optioneel. Werk in netflix-ai, op een aparte branch.* Het doel is ervaren waar serverless goed in is: kort werk, betalen per aanroep. En waar het lastig is: cold starts, en geen verbinding die blijft openstaan.

### Opdracht

1. Installeer Azure Functions Core Tools en maak lokaal een Python-functie. Azure Functions ondersteunt Python 3.13.
2. Zet `scripts/films_laden.py` uit netflix-ai om naar een functie met een HTTP-trigger. De functie laadt de films via je API.
3. Start de functie met `func start`. Meet hoe lang de eerste aanroep duurt, en hoe lang de tweede. Wat is een cold start?
4. Zet de functie niet zelf naar Azure. Dat kost geld, dus daarvoor vraag je eerst toestemming aan Rens.

### Klaar als

- [ ] De functie laadt de films lokaal.
- [ ] Je hebt een notitie van vijf regels. Daarin staat waarom je `GET /movies`, met je `UnitOfWork` en je databaseverbinding, níet serverless maakt. En voor welk ander werk uit je project serverless wél zou passen. Denk aan het bijwerken van embeddings.

**Bronnen:** [Azure Functions – Je eerste Python-functie vanaf de command line](https://learn.microsoft.com/en-us/azure/azure-functions/create-first-function-cli-python), [Lokaal draaien met Core Tools](https://learn.microsoft.com/en-us/azure/azure-functions/functions-run-local), [CodeOpinion – You DON'T Need Microservices for Serverless!](https://www.youtube.com/watch?v=tUjDXOWruQ4) (video, 10 min), [Mike Roberts – Serverless Architectures](https://martinfowler.com/articles/serverless.html) (lees de intro en "Drawbacks").

---

## Oplevering laag 4

- **Pull request** met de verhuizing van abonnementen, de contracten, de aangepaste README en je `CLAUDE.md`.
- **Bonus**, als je die gedaan hebt: de branches `bonus-microservice` en/of `bonus-serverless` (niet mergen), met je notitie.
- **Antwoorden in je pull request.** Van buiten is er weer niets veranderd. Laat daarom in de beschrijving van je pull request zien dat je de code van Claude Code begrijpt. Beantwoord deze vragen in je eigen woorden:
  - "Is dit een monolith of zijn dit microservices? Hoe weet je dat?"
  - "Teken je app. Waar zit de grens die `lint-imports` bewaakt, en waar zou een procesgrens komen?"
  - "Welke fout vangt `lint-imports` niet? Denk aan de database die films en abonnementen delen."
  - "We willen abonnementen als aparte service. Wat moet je bouwen, en wat raak je kwijt?"
  - "Waarom staat `main.py` in geen enkel contract?"
  - "Wat is je antwoord op de denkvraag uit 4.4?"
  - "Wijs de plek aan waar de transactie brak in bonus A."
  - "Welk deel van je eigen Netflix zou je serverless maken, en welk deel nooit?"

---

## Na de oplevering

Kijk of lees deze bronnen pas als je de vragen bij de oplevering zelf hebt beantwoord. Ze geven de antwoorden op vragen die je eerst zelf moet bedenken. Vergelijk ze daarna met je eigen antwoorden.

| Bron | Waarover | Tijd |
|---|---|---|
| [CodeOpinion – Stop Joining Tables In Your "Modular" Monolith](https://www.youtube.com/watch?v=XrmqMsd-FCY) (video) | Een fout die `lint-imports` niet vangt: een SQL-join over twee modules heen | 10 min |
| [David Seddon – Three Techniques for Inverting Control, in Python](https://seddonym.me/2019/08/03/ioc-techniques/) | Hoe één module een andere kan gebruiken zonder hem te importeren. Vergelijk met je antwoord op de denkvraag uit 4.4. | 8 min |
| [HomeFlix – ADR's](https://github.com/lucaschf/homeflix/tree/main/docs/adr) | ADR-009 laat zien hoe hun modules elkaar via een port lezen. De ADR's zijn in het Portugees, laat ze vertalen. | 10 min |
| [Chris Richardson – How modular can your monolith go? Deel 6: transactional commands](https://microservices.io/post/architecture/2023/11/13/how-modular-can-your-monolith-go-part-6-transactional-commands.html) | Eén transactie over twee modules: mag dat? Vergelijk met wat je in 4.4 in DBeaver zag. | 8 min |
| [Milan Jovanović – Modular Monolith Communication Patterns](https://www.milanjovanovic.tech/blog/modular-monolith-communication-patterns) | Modules die elkaar direct aanroepen, of berichten sturen. De voorbeelden zijn in C#. | 5 min |
| [Eileen Uchitelle – The Myth of the Modular Monolith](https://www.youtube.com/watch?v=olxoNDBp6Rg) (video, Rails World 2024) | Shopify zes jaar na het opdelen in modules: waarom een tool alleen niet genoeg is | 45 min |
| [Info Support – Is monolithische software terug van weggeweest?](https://www.infosupport.com/resources/is-monolithische-software-terug-van-weggeweest/) | Nederlandstalig overzicht van de modular monolith | 5 min |

Op weg naar system design 2 (events en queues): [Kate Steele – Modular Monolith in Python: Boundaries in CI with import-linter, Events via an Outbox](https://dev.to/kate_steeleeee/modular-monolith-in-python-boundaries-in-ci-with-import-linter-events-via-an-outbox-3ek1) (25 min, gevorderd). Dezelfde contracten als in deze laag, plus wat er verandert als modules via events met elkaar praten.

---

[← Laag 3 – Hexagonal architecture](laag-3-hexagonal.md) · [Terug naar de introductie](00-introductie.md) · [Laag 5 – Data en events →](laag-5-data-en-events.md)
