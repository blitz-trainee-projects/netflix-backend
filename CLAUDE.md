# CLAUDE.md

Richtlijnen voor Claude Code in deze repository. Lees dit bestand voordat je iets doet.

## Doel van het project

Dit is een leerproject (Blitz-traject): een backend voor een simpele videodienst zoals Netflix, in Python met FastAPI, Peewee en PostgreSQL in Azure. De gebruiker leert software development door stappen met oefeningen te doorlopen, laag voor laag (zie `docs/opdrachten/`).

**Rolverdeling:** jij schrijft de code, de gebruiker controleert die en moet elke regel kunnen uitleggen. Schrijf dus kleine, overzichtelijke stappen, leg kort uit waarom je iets zo doet, en gebruik geen onnodige magie of abstracties die buiten de opdracht vallen. Volg bij een laag de opdracht en de "Klaar als"-lijst in het bijbehorende bestand.

## Harde regels

1. **Taal.** Tekst en commentaar in de code zijn Nederlands. Antwoorden aan de gebruiker zijn Nederlands. Namen van classes, methodes en variabelen zijn Engels (zie Naamgeving).
2. **Niets installeren zonder toestemming.** Dat geldt voor pip-packages, brew, npm, Terraform-providers, PyCharm-plugins en alles anders. Vraag eerst, en wacht op een duidelijk ja.
3. **Geen secrets in bestanden.** Zet nooit wachtwoorden, connection strings, API-keys of tokens in code, in `env.example`, in documentatie of in commits. Gebruik placeholders zoals `<wachtwoord>`.
4. **Nooit `.env` lezen.** Ook niet `.env.*` en `.secrets`. Voor de structuur van de instellingen kijk je naar `env.example` en `app/config.py`.
5. **Nooit `terraform apply` of `terraform destroy`.** `terraform init`, `validate`, `fmt` en `plan` mogen wel, maar voer `apply` en `destroy` nooit zelf uit. Laat de gebruiker die zelf draaien.
6. **Na elke stap een commit klaarzetten.** Stage de bestanden van die stap (`git add`), stel een commitbericht voor en vermeld dat Claude is gebruikt, met deze regel onderaan:

   ```
   Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
   ```

   Commit en push niet zelf. De gebruiker controleert de wijziging en commit zelf, tenzij de gebruiker expliciet zegt dat je dat moet doen.

## Commando's

- Starten: `python run.py` (of via PyCharm: rechtsklik op `run.py` → **Run**). De API draait dan op `http://127.0.0.1:8000`.
- Dependencies staan in `requirements.txt`. Installeren mag alleen na toestemming (zie regel 2).
- Configuratie komt uit `.env`, die de gebruiker zelf aanmaakt op basis van `env.example`. Zie regel 4.
- Er is nog geen testsuite. Voorstellen voor tests bespreek je eerst met de gebruiker.

## Architectuur

Het project heeft twee stijlen naast elkaar. Lees `docs/architectuur.md` voor de volledige uitleg. De belangrijkste punten:

- **CSR (Controller-Service-Repository)** staat in `app/controllers/`, `app/services/`, `app/repositories/`, `app/models/` en `app/schemas/`. Dit is de eerste opzet, voor abonnementen (`plans`).
- **Hexagonal architecture** staat per feature in `app/movies/` (en `app/shared/` voor gedeelde code). Daar geldt:
  - `domain/` bevat entities met regels. `application/` bevat services, ports (abstracte classes) en DTO's. Beide importeren **niets** van `adapters/`, `peewee`, `fastapi`, `pydantic` of `app.database`.
  - `adapters/inbound/` bevat controllers en Pydantic-schema's. `adapters/outbound/` bevat Peewee-modellen en repository-adapters.
  - `main.py` is de composition root: hier worden alle concrete classes aan elkaar gekoppeld.
- **Vier soorten datacontainers:** Schema (Pydantic, HTTP), DTO (service-input en -output), Entity (domain) en Model (Peewee, tabel). Tussen die lagen vertalen mappers de data.

## Afspraken in de code

- Elke controller, service en repository is een class. Dependencies komen binnen via de constructor.
- Mappers hebben alleen `@staticmethod`s en worden direct op de class aangeroepen. Methodenamen: `to_<wat eruit komt>`.
- Gebruik `def`, nooit `async def`, want Peewee is synchroon.
- Open de databaseverbinding en transactie in de service met `with self._uow:`. Gebruik geen `yield`-dependency voor de database.
- Repositories geven lijsten terug (`list(...)`), zodat de query uitgevoerd wordt terwijl de verbinding nog open is.
- Attributen die alleen de class zelf gebruikt, beginnen met `_`, zoals `self._repository`.
- Fouten zijn eigen classes die erven van `AppError` (`NotFoundError`, `BusinessRuleError`). De kern gooit ze, `main.py` vertaalt ze naar een statuscode.
- Elke map met Python-code krijgt een leeg `__init__.py`.

## Naamgeving

| Wat | Voorbeeld |
|---|---|
| Bestanden | `movie_service.py`, `peewee_movie_repository.py` |
| Classes | `MovieService`, `PeeweeMovieRepository` |
| Ports | Naam van wat het is, zonder techniek: `MovieRepository`, `UnitOfWork` |
| Adapters | Techniek ervoor: `PeeweeMovieRepository`, `PeeweeUnitOfWork` |
| Peewee-modellen | `MovieModel`, zodat de naam niet botst met de entity `Movie` |
| Schema's | `MovieCreate`, `MovieUpdate`, `MovieResponse` |
| DTO's | `MovieInput`, `MovieOutput` |
| URL's | Meervoud, kleine letters: `/movies`, `/movies/{id}` |

Namen in code en commits zijn Engels. Foutmeldingen en commentaar zijn Nederlands.

## Git-werkwijze

- Werk per laag op een eigen branch, bijvoorbeeld `laag-3-hexagonal`. Haal een feature-branch niet terug naar `main` zonder dat de gebruiker erom vraagt.
- Pull requests gaan naar `main`. De gebruiker reviewt ze.
- Commits zijn klein en per stap, met het commitbericht en de regel uit de harde regels.

## Let op

- `README.md` bevat persoonlijke notities van de gebruiker, zoals de sectie "Mijn fouten en oplossingen". Pas die niet aan zonder te vragen.
- `docs/` bevat de opdrachten en handleidingen. Lees de opdracht van de huidige laag voordat je code schrijft.
