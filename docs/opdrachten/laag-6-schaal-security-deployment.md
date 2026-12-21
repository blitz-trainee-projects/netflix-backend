<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 6 – Schaal, security en deployment

*Uitbreiding*

**Leerdoel:** je maakt je API sneller met een cache en ziet wanneer die cache stukgaat. Je beveiligt je API op basis van een threat model. Je maakt zichtbaar wat je app doet. En je zet alles op Azure met Terraform en GitHub Actions, zonder dat er een wachtwoord in GitHub staat.

**Eindresultaat:** een push naar `main` zet je backend en je frontend live op Azure. Alles wat daar draait, staat als code in je repo. Je kunt één request terugvinden in de logs, ook als er twee kopieën van je backend draaien.

**Branches:** `laag-6-schaal-security-deployment` in netflix-backend, en `laag-5-deploy` in netflix-frontend.

**Vorm:** je doet deze laag **zelfstandig**, met Claude Code. Reken op drie tot vier dagen. 6.2 (het threat model) en de voorspellingen in 6.7 doe je zelf. De rest mag de agent schrijven.

**Voor je begint:** deze laag staat los van laag 4 en 5. Begin vanaf je nieuwste branch die werkt: de app start en je Postman-collectie is groen. Heb je de opdracht *Azure leren kennen* gedaan, dan ken je de web app, de container en de key vault al uit de portal. Hier maak je zulke dingen met code.

Vier zinnen om de hele laag bij de hand te houden:

- **Cache:** een kopie van een antwoord, dichter bij wie erom vraagt. Sneller, maar de kopie kan achterlopen.
- **Stateless:** je app onthoudt niets tussen twee requests. Alles wat bewaard moet blijven, staat in de database. Alleen dan kun je er twee van naast elkaar zetten.
- **Infrastructure as code:** je beschrijft in een bestand wat er moet bestaan. Een programma maakt de werkelijkheid gelijk aan dat bestand.
- **Least privilege:** iets of iemand krijgt precies de rechten die nodig zijn, en niet meer.

---

## Kosten en veiligheid

Lees dit voordat je iets aanmaakt.

- Alles wat je in deze laag aanmaakt, komt in een **nieuwe** resource group: `rg-netflix-app`. Je database blijft in `rg-netflix`.
- De Container Registry (Basic) kost ongeveer 5 euro per maand zolang hij bestaat. De rest is gratis of kost een paar cent, als je de plannen kiest die hier staan. Controleer de prijzen zelf in de [Azure-prijscalculator](https://azure.microsoft.com/en-us/pricing/calculator/).
- Twee replica's die altijd aan staan, kosten wel geld. Zet het aantal na 6.7 terug.
- Draai nooit `terraform apply` zonder het plan te lezen. Staat er `destroy` of `must be replaced` bij je database? Stop dan en vraag Rens.
- Zet nooit een wachtwoord, key of token in git, in een workflow-bestand of in een screenshot. Ook niet in een `.tfvars`-bestand dat je commit.
- Ben je klaar en gaat Rens akkoord? Dan ruim je op met `terraform destroy`. Dankzij `prevent_destroy` (6.5) weigert Terraform dan je database weg te gooien. Hoe je dat oplost, zoek je uit in 6.5.

**Mag je iets niet installeren op je laptop?** Dat kan, net als bij `lint-imports.exe`.

- Terraform: gebruik [Azure Cloud Shell](https://learn.microsoft.com/en-us/azure/cloud-shell/overview). Daar is Terraform al geïnstalleerd en ben je al ingelogd.
- Docker: sla het lokaal draaien in 6.4 over en laat GitHub Actions het image bouwen (6.6). Schrijf dan in je pull request dat je het lokaal niet kon testen.

---

## Werken met Claude Code

Net als in laag 4 en 5: **Claude Code mag de code schrijven.** Jij stuurt, je leest elke wijziging en je kunt elke regel uitleggen.

1. Vul je `CLAUDE.md` aan. Zet erin: geen secrets in bestanden, de agent draait zelf **geen** `terraform apply` en geen `terraform destroy`, en de agent commit na elke stap.
2. Start elke stap in **plan mode**. Keur het plan pas goed als je het snapt.
3. Terraform en YAML zijn nieuw voor je. Laat de agent bij elk blok uitleggen wat het doet, en zoek het blok daarna zelf op in de docs. Voorbeelden op internet zijn vaak oud. Klopt een voorbeeld niet met de docs? Dan hebben de docs gelijk.
4. `terraform plan` lees je zelf, van boven naar beneden. De agent mag het plan samenvatten, maar jij beslist over `apply`.

---

## 6.1 Een cache

`GET /movies` haalt bij elk verzoek alle films uit een database in Azure. De films veranderen zelden. Dat is een goede plek voor een cache.

### Opdracht

1. Kijk en lees:
   - [ByteByteGo – Cache Systems Every Developer Should Know](https://www.youtube.com/watch?v=dGAgxozNWFE) (video, 6 min).
   - [Azure Architecture Center – Cache-Aside pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) (10 min). Het codevoorbeeld is C#. Het gaat om het patroon.
   - [MDN – HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) (15 min), voor onderdeel 5.
2. **Meet eerst.** Roep `GET /movies` vijftig keer aan en schrijf de gemiddelde tijd op. Gebruik de Collection Runner in Postman of een klein script met `requests`.
3. **Bouw een cache in het geheugen** voor de lijst met films, volgens cache-aside:
   - Staat de lijst in de cache en is hij jonger dan 30 seconden (de TTL)? Geef hem dan terug.
   - Anders: haal hem uit de database, zet hem in de cache en geef hem terug.
   - Na `POST`, `PUT` en `DELETE` op een film gooi je de lijst uit de cache. Dat heet invalidatie.
4. **Waar zet je hem?** Je service kent alleen de port `MovieRepository`. Bedenk met de agent waar de cache hoort, zodat `MovieService` en je domein er niets van weten. Kijk ook wat `lint-imports` ervan vindt, als je laag 4 hebt.
5. **Meet opnieuw**, vijftig keer. Schrijf beide getallen in je pull request.
6. **HTTP-caching.** Dit is een tweede cache, in de browser. Laat `GET /movies` de header `Cache-Control: max-age=30` meesturen. Open je frontend, kijk in DevTools bij Network en ververs twee keer. Voeg daarna een film toe. Wanneer zie je hem?

### Vragen

1. Je voegt een film toe. Hoe lang kan een gebruiker de oude lijst zien, met alleen de cache in je backend? En met de `Cache-Control`-header erbij?
2. Je invalidatie wist de cache in je backend. Wie wist de cache in de browser?
3. FastAPI draait `def`-endpoints in meerdere threads. Twee requests komen tegelijk binnen op een lege cache. Wat gebeurt er? Is dat erg?
4. Je filmadviseur leest `data/embeddings.json` bij elke aanroep opnieuw in. Is dat bestand een cache? Wat is daar de invalidatie?

### Klaar als

- [ ] Je hebt twee metingen: zonder en met cache.
- [ ] Een nieuwe film staat direct in `GET /movies`, ook binnen de 30 seconden.
- [ ] `MovieService` en je domein importeren niets van de cache.
- [ ] Je Postman-collectie is groen.

---

## 6.2 Security by design

Security by design betekent: je bedenkt vóór het bouwen wat er mis kan gaan. Je API staat straks op internet. Iedereen die de URL kent, kan nu films verwijderen.

Deze stap begin je **zelf**, op papier, zonder agent.

### Opdracht

1. Kijk en lees:
   - [Netsec Explained – STRIDE Threat Modeling for Beginners](https://www.youtube.com/watch?v=rEnJYNkUde0) (video, 22 min).
   - [OWASP – Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) (15 min). Onthoud de vier vragen.
   - [OWASP Top 10:2025](https://owasp.org/Top10/2025/), alleen de lijst met de tien titels en de uitleg bij A01, A02 en A06.
   - [OWASP API Security Top 10 – 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/), de lijst (10 min).
   - Naslag: [Microsoft – STRIDE per letter](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats).
2. **Teken je systeem** zoals het straks draait: browser, frontend, backend, database, filmadviseur, GitHub en Azure. Trek een pijl voor elke verbinding. Zet een stippellijn op elke plek waar gegevens van buiten naar binnen gaan. Dat zijn je trust boundaries.
3. **Maak een tabel met STRIDE.** Zoek per letter minstens één dreiging in jouw systeem. Schrijf er per dreiging bij: hoe erg is het, en wat doe je eraan? Je mag ook kiezen: *niets, want…*.

   | Letter | Betekenis | Dreiging in mijn systeem | Maatregel |
   |---|---|---|---|
   | S | Spoofing: je voordoen als een ander | Iedereen met mijn pc of github account heeft volledige toegang tot de applicatie en kan mij immiteren| Meer authenticatie toevoegen met code of 2fa|
   | T | Tampering: gegevens veranderen | Data is niet geencrypt of beveiligd, dus makkelijk te onderscheppen| Encryptie of beveiliging op data zetten.|
   | R | Repudiation: ontkennen dat je iets deed | Er is geen logging ingebouwd om dit bij te houden | Logging toevoegen |
   | I | Information disclosure: gegevens lekken | Secrets uit .env kunnen lekken. Als je praat met Claude in adviseur kan gebruiker privegegevens opgeven | .env is al beveiliging, en zolang je waarschuwt dat gebruiker met Claude praat, kan je opgegeven persoonlijke gegevens niet voorkomen |
   | D | Denial of service: de dienst platleggen | Applicatie kan niet heel veel aanroepen aan. Vooral Voyage is snel rate beperkt.| Zet grens op aantal aanroepen per minuut|
   | E | Elevation of privilege: meer rechten krijgen | Er is geen systeem in de applicatie dat rechten bijhoudt, dus kan iemand makkelijk aanpassingen doen| Authorisatie toevoegen voor developer/admin|

4. **Bouw nu drie maatregelen**, met de agent:
   - **Een API-key op schrijven.** `PUT` en `DELETE` op films werken alleen met de header `X-API-Key`. De key komt uit je instellingen (`app/config.py`), en nooit uit je code. Zonder key krijg je een `401`. Zie [FastAPI – Security Tools](https://fastapi.tiangolo.com/reference/security/) (`APIKeyHeader`). Vergelijk de key met `secrets.compare_digest`, en zoek op waarom.
   - **CORS strak.** Alleen de origin van je eigen frontend mag je API aanroepen. Die origin komt uit een instelling, want lokaal is hij anders dan op Azure. Zie [FastAPI – CORS](https://fastapi.tiangolo.com/tutorial/cors/).
   - **Een rate limit.** Maximaal tien keer `POST /movies` per minuut per IP-adres. Zie [SlowApi](https://slowapi.readthedocs.io/en/latest/).
5. **Controleer je foutmeldingen.** Laat je app een fout maken die je niet afvangt, bijvoorbeeld door je database-wachtwoord tijdelijk te wijzigen in `.env`. Wat ziet de aanroeper? Staat er een stack trace of een servernaam in het antwoord?
6. Zet je tekening en je tabel in `docs/threat-model.md`.

### Vragen

1. De knop *verwijderen* in je frontend werkt niet meer. Kun je dat oplossen door de API-key in je frontend te zetten? Open de DevTools voordat je antwoordt.
2. CORS staat nu strak. Kan iemand met Postman je API nog aanroepen? Waartegen beschermt CORS dan wel?
3. Een API-key zegt: *dit programma mag schrijven*. Wat zegt hij niet? Welke letter van STRIDE blijft daardoor open?
4. Je rate limit telt in het geheugen van je app. Onthoud dit voor 6.7: wat gebeurt er met de limiet als er twee kopieën van je app draaien?
5. Bij welke nummers uit de OWASP Top 10:2025 horen je drie maatregelen?

### Klaar als

- [ ] `docs/threat-model.md` heeft een tekening en een tabel met minstens zes dreigingen.
- [ ] `DELETE /movies/{id}` geeft `401` zonder key en `204` met key.
- [ ] De elfde `POST /movies` binnen een minuut geeft `429`.
- [ ] De key staat in `.env` en in `env.example` staat alleen de naam.

---

## 6.3 Observability

Op je laptop zie je wat je app doet in het venster van PyCharm. Op Azure heb je dat venster niet. Observability betekent: van buitenaf kunnen zien wat er binnenin gebeurt. Dat doe je met drie soorten gegevens: logs, metrics en traces.

### Opdracht

1. Lees:
   - [OpenTelemetry – Observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) (5 min).
   - [Python – Logging HOWTO](https://docs.python.org/3/howto/logging.html), tot en met *Logging from multiple modules* (15 min).
   - [FastAPI – Middleware](https://fastapi.tiangolo.com/tutorial/middleware/) (5 min).
   - [Azure Architecture Center – Health Endpoint Monitoring pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring) (15 min).
2. **Logs als JSON.** Elke logregel is één regel JSON op de standaarduitvoer, met minstens tijd, niveau, bericht en de naam van de logger. Gebruik `logging` uit de standaardbibliotheek, of [structlog](https://www.structlog.org/en/stable/getting-started.html). Kies er één en schrijf op waarom.
3. **Een request-id.** Schrijf een middleware die:
   - de header `X-Request-ID` uit het verzoek overneemt, of zelf een id maakt als die ontbreekt;
   - dat id in **elke** logregel van dat verzoek zet;
   - het id terugstuurt in de response;
   - aan het eind één regel logt met methode, pad, statuscode en duur in milliseconden.

   Wil je zien hoe anderen dit doen? Kijk dan naar [asgi-correlation-id](https://github.com/snok/asgi-correlation-id). Je mag die bibliotheek gebruiken, als je kunt uitleggen wat hij doet.
4. **Log wat ertoe doet.** Log in je cache of het een hit of een miss was. Log een geweigerde API-key. Log nooit de key zelf, een wachtwoord of een hele request-body.
5. **Twee health-endpoints:**
   - `GET /health/live` geeft `200` zolang het proces draait.
   - `GET /health/ready` geeft `200` als de app de database kan bereiken, en anders `503`.
6. **Probeer het uit.** Stuur een verzoek met `X-Request-ID: test-123` en zoek alle regels van dat verzoek terug in je uitvoer.

### Vragen

1. Waarom JSON, en geen gewone zin zoals `print("film toegevoegd")`?
2. Je logt de duur van elk verzoek. Is dat een log, een metric of een trace? Wat mis je nog voor een echte trace?
3. Je database is tien minuten onbereikbaar. Wat doet `/health/live`, en wat doet `/health/ready`? Waarom wil je niet dat Azure je app dan steeds opnieuw start?
4. Welke dreiging uit je tabel in 6.2 kun je nu wel zien, en eerst niet?

### Klaar als

- [ ] Elke logregel is geldige JSON en heeft een request-id.
- [ ] De response heeft de header `X-Request-ID`.
- [ ] `/health/ready` geeft `503` met een fout wachtwoord in `.env`, zonder dat het wachtwoord in het antwoord of in de log staat.

---

## 6.4 Een container

Op Azure draait je app in een container. Een image is een pakket met je code, Python en al je packages. Een container is een draaiend image.

### Opdracht

1. Kijk en lees:
   - [Fireship – Learn Docker in 7 Easy Steps](https://www.youtube.com/watch?v=gAkwW2tuIqE) (video, 11 min). Het voorbeeld is Node. De begrippen zijn dezelfde.
   - [FastAPI – FastAPI in Containers](https://fastapi.tiangolo.com/deployment/docker/) (20 min).
   - Wil je meer oefenen: [Docker – Build and share your own images](https://docs.docker.com/learn/paths/build-and-share-your-own-images/) (75 min).
2. Schrijf een `Dockerfile` in de root van je backend. Volg de opbouw uit de FastAPI-docs: eerst `requirements.txt` kopiëren en installeren, daarna pas je code.
3. Start de app met `fastapi run` op poort 8000, met `--proxy-headers`. Zoek op wat die vlag doet. Je hebt hem nodig voor je rate limit.
4. Maak een `.dockerignore`. Zet er minstens `.env`, `.venv`, `.git` en `__pycache__` in.
5. Bouw het image en start het lokaal. Geef je instellingen mee als environment variables (`--env-file .env`). Draai je Postman-collectie tegen de container.

### Vragen

1. Waarom kopieer je `requirements.txt` vóór de rest van je code?
2. Wat gebeurt er als `.env` niet in `.dockerignore` staat? Wie kan je wachtwoord dan lezen?
3. Je cache staat in het geheugen van het proces. Wat gebeurt ermee als de container opnieuw start?
4. `reload=True` staat in `run.py`. Waarom gebruik je dat niet in de container?

### Klaar als

- [ ] `docker build` slaagt en je Postman-collectie is groen tegen de container.
- [ ] Je image bevat geen `.env`. Controleer het: open een shell in de container en kijk.

---

## 6.5 Terraform

Tot nu toe klikte je in de portal. Dat werkt, maar niemand weet later wat je hebt aangeklikt, en je kunt het niet reviewen. Met Terraform beschrijf je in bestanden wat er moet bestaan. `terraform plan` laat het verschil zien met wat er nu is. `terraform apply` voert dat verschil uit. Wat Terraform heeft gemaakt, onthoudt het in de **state**.

Deze stap doe je eerst vanaf je laptop of in Cloud Shell. De pipeline komt in 6.6.

### Wat je gaat maken

| Resource | Waarvoor | In Terraform |
|---|---|---|
| Resource group `rg-netflix-app` | Alles van deze laag | `azurerm_resource_group` |
| Log Analytics workspace | Hier komen je logs | `azurerm_log_analytics_workspace` |
| Container Registry (Basic) | Hier staat je image | `azurerm_container_registry` |
| Container Apps environment | De omgeving waarin container apps draaien | `azurerm_container_app_environment` |
| Container App | Je backend | `azurerm_container_app` |
| Static Web App (Free) | Je frontend | `azurerm_static_web_app` |
| Je bestaande PostgreSQL-server | Die is er al: importeren | `azurerm_postgresql_flexible_server` |

### Opdracht

1. Kijk en doe:
   - [TechWorld with Nana – Terraform explained in 15 mins](https://www.youtube.com/watch?v=l5k1ai_GBDE) (video, 18 min).
   - [HashiCorp – Get Started: Azure](https://developer.hashicorp.com/terraform/tutorials/azure-get-started) (41 min). Doe de tutorials tot en met *outputs* in de resource group `rg-az900` en ruim op met `terraform destroy`. De laatste tutorial over remote state sla je over. Jij gebruikt Azure Storage.
2. **Eén keer met de hand: de plek voor je state.** Terraform kan de opslag van zijn eigen state niet zelf aanmaken. Maak met de portal of met `az` een resource group `rg-netflix-tfstate`, met daarin een storage account en een container `tfstate`. Volg [Microsoft Learn – Store Terraform state in Azure Storage](https://learn.microsoft.com/en-us/azure/developer/terraform/store-state-in-azure-storage).

   > **Let op:** die pagina gebruikt een oude versie van de provider en logt in met een access key. Jij gebruikt de nieuwste `azurerm` en logt in met je eigen account (`use_azuread_auth`). Zie [HashiCorp – Backend azurerm](https://developer.hashicorp.com/terraform/language/backend/azurerm). Geef jezelf de rol *Storage Blob Data Contributor* op het storage account.

3. **Maak de map `infra/`** in je backend-repo. Verdeel je code over een paar bestanden, bijvoorbeeld `providers.tf`, `variables.tf`, `main.tf` en `outputs.tf`. Zet de versie van de provider vast. Voeg de bestanden van Terraform die niet in git horen toe aan `.gitignore`. Zoek op welke dat zijn.
4. **Bouw op in kleine stappen.** Na elke stap: `terraform fmt`, `terraform validate`, `terraform plan`, lezen, `terraform apply`, kijken in de portal, committen.
   1. De resource group en de Log Analytics workspace.
   2. De Container Registry. Zet het admin-account **uit**.
   3. De Container Apps environment en de Container App. Gebruik eerst een openbaar voorbeeld-image, want je eigen image staat nog niet in je registry. Maak van het image een variabele. Zet ingress aan op poort 8000.
   4. De Static Web App, met het gratis plan.
5. **Instellingen en secrets.** Je app heeft `DB_HOST`, `DB_PASSWORD`, je API-key en de origin van je frontend nodig.
   - Het wachtwoord en de API-key zijn `sensitive` variabelen. Je geeft ze mee via een environment variable (`TF_VAR_...`), en nooit via een bestand in git.
   - In de Container App worden het `secret`-blokken. Je environment variables verwijzen daarnaar.
   - De origin voor CORS is geen geheim. Die haal je uit de Static Web App in je Terraform-code.
6. **Het image ophalen zonder wachtwoord.** Geef de Container App een managed identity en geef die identity de rol `AcrPull` op je registry. Dit ken je uit opdracht 5 van *Azure leren kennen*: een app toegang geven zonder wachtwoord in je code.
7. **Je bestaande database importeren.** Je PostgreSQL-server is met de hand gemaakt. Terraform weet niet dat hij bestaat. Lees [HashiCorp – Import](https://developer.hashicorp.com/terraform/language/import) en doe de [import-tutorial](https://developer.hashicorp.com/terraform/tutorials/state/state-import) (18 min) als je wilt oefenen.
   1. Schrijf een `import`-blok met het resource-ID van je server. Dat ID vind je in de portal bij *Properties*, of in de [docs van de resource](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/postgresql_flexible_server).
   2. Laat Terraform de code voorstellen met `terraform plan -generate-config-out=generated.tf`. Lees wat eruit komt en ruim het op.
   3. Voeg een `lifecycle`-blok toe met `prevent_destroy = true`. Zoek uit wat je met het admin-wachtwoord doet. Terraform kan het niet uitlezen.
   4. Draai `terraform plan` tot er bij je database **geen** wijziging meer staat. Pas dan `apply`.
8. **De firewall van je database.** Je Container App moet bij je database kunnen. Zoek uit welke regel daarvoor nodig is en wat die regel toelaat. Zet het in je threat model.
9. **Outputs.** Maak outputs voor de URL van je backend en de URL van je frontend.

### Vragen

1. Wat staat er in de state? Open hem een keer in de portal. Staat je database-wachtwoord erin? Wat betekent dat voor wie bij het storage account mag?
2. Iemand zet in de portal het aantal replica's van je app op 5. Wat zegt je volgende `terraform plan`? Wat doe je dan?
3. Waarom `prevent_destroy` op de database en niet op de Container App?
4. De firewallregel uit onderdeel 8 laat meer toe dan alleen jouw app. Wie nog meer? Wat beschermt je database dan nog?
5. Je image is een variabele. Waarom is dat handig in 6.6?

### Klaar als

- [ ] `terraform plan` zegt `No changes`.
- [ ] De URL van je backend geeft het voorbeeld-image, of je eigen app als je het image al met de hand hebt gepusht.
- [ ] Je database staat in de state, heeft `prevent_destroy` en is niet gewijzigd. Je films staan er nog.
- [ ] Er staat geen `.tfstate`, geen `.tfvars` met secrets en geen `.terraform/` in git.

---

## 6.6 GitHub Actions

Nu neemt een pipeline het werk over. GitHub Actions draait een workflow bij een gebeurtenis in je repo, zoals een push of een pull request. Een workflow bestaat uit jobs, en een job uit steps.

### Opdracht

1. Kijk en lees:
   - [Fireship – DevOps CI/CD Explained in 100 Seconds](https://www.youtube.com/watch?v=scEDHsr3APg) (video, 2 min).
   - [GitHub – Understanding GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions) (10 min) en de [Quickstart](https://docs.github.com/en/actions/get-started/quickstart) (10 min). Doe de quickstart in je eigen repo en verwijder de workflow daarna.
   - [Microsoft Learn – Authenticate to Azure from GitHub Actions by OpenID Connect](https://learn.microsoft.com/en-us/azure/developer/github/connect-from-azure-openid-connect) (10 min).
   - [GitHub – Configuring OpenID Connect in Azure](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-azure) (8 min).
2. **Inloggen zonder wachtwoord (OIDC).** Je slaat geen wachtwoord van Azure op in GitHub. In plaats daarvan vertrouwt Azure een bewijs dat GitHub bij elke run afgeeft: *deze run komt uit deze repo en deze branch*.
   1. Maak in Entra ID een app registration, of een user-assigned managed identity.
   2. Voeg twee federated credentials toe: één voor de branch `main` en één voor pull requests.
   3. Geef de identity rollen. Begin met zo weinig mogelijk en kijk wat er faalt. Bedenk per rol op welke scope hij nodig is: de subscription, een resource group of één resource.
   4. Zet het client-ID, het tenant-ID en het subscription-ID in GitHub. Zijn dat secrets? Zoek het uit.
3. **Workflow 1: plan op een pull request.** Bij een pull request die `infra/` raakt: inloggen, `terraform fmt -check`, `terraform init`, `terraform validate` en `terraform plan`. Zie [hashicorp/setup-terraform](https://github.com/hashicorp/setup-terraform). Terraform moet ook met OIDC inloggen, voor de provider en voor de state. Zie de [OIDC-gids van de provider](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/guides/service_principal_oidc).
4. **Workflow 2: deployen bij een push naar `main`.**
   1. Bouw het image en push het naar je registry. Gebruik de commit-hash als tag (`github.sha`).
   2. Draai `terraform apply` met die tag als waarde voor je image-variabele.
   3. Roep aan het eind `/health/ready` aan op de URL van je backend. Faalt dat, dan faalt de workflow.
5. **Secrets in de pipeline.** Je database-wachtwoord en je API-key zet je als secret in GitHub. De workflow geeft ze door als `TF_VAR_...`. Kijk in de log van een run: wat laat GitHub zien op de plek van een secret?
6. **De frontend**, in netflix-frontend op de branch `laag-5-deploy`:
   1. Het adres van je backend staat nu vast in `src/api/config.ts`. Haal het uit een environment variable van Vite (`import.meta.env.VITE_API_URL`).
   2. Maak een workflow met `Azure/static-web-apps-deploy`. Zie [Microsoft Learn – Build configuration for Azure Static Web Apps](https://learn.microsoft.com/en-us/azure/static-web-apps/build-configuration). Het deploy-token haal je uit de output `api_key` van je Static Web App en zet je als secret in GitHub.
7. **Bescherm `main`.** Stel in dat je alleen via een pull request naar `main` kunt, en dat de plan-workflow groen moet zijn.

> **Let op:** de pagina [Publish revisions with GitHub Actions in Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/github-actions) gebruikt in het voorbeeld nog een opgeslagen `AZURE_CREDENTIALS`-secret. Dat is precies wat jij niet doet. Gebruik de pagina alleen als naslag.

Wil je een compleet voorbeeld zien? Bekijk dan [Azure-Samples – Terraform met OIDC en GitHub Actions](https://github.com/azure-samples/github-terraform-oidc-ci-cd). Dat voorbeeld is veel groter dan wat jij bouwt, met drie omgevingen en zes identities. Lees het en neem het niet over.

### Vragen

1. Waarom is OIDC veiliger dan een wachtwoord als secret in GitHub? Wat kan een aanvaller met een gelekt client-ID?
2. Je federated credential noemt de branch `main`. Wat gebeurt er als iemand op een andere branch de deploy-workflow aanpast en pusht?
3. De pipeline wil de rol `AcrPull` toekennen aan je Container App en krijgt een `403`. Welke rol heeft de pipeline daarvoor nodig? Wil je die geven? Wat is het alternatief?
4. Waarom tag je het image met de commit-hash en niet met `latest`?
5. Een pull request van een onbekende past `infra/` aan. Het plan draait automatisch. Wat kan er misgaan? Welk nummer uit de OWASP Top 10:2025 is dit?

### Klaar als

- [ ] Een pull request met een wijziging in `infra/` laat een plan zien.
- [ ] Een merge naar `main` zet een nieuwe versie live, zonder dat jij iets op je laptop doet.
- [ ] In GitHub staat geen wachtwoord of client secret van Azure.
- [ ] Je frontend draait op de URL van je Static Web App en laat je films zien.
- [ ] `DELETE` met Postman en je API-key werkt op Azure.

---

## 6.7 Schalen: maak het stuk

Je app draait. Nu zet je er een tweede naast. Azure verdeelt de verzoeken over beide. Dat is load balancing.

Schrijf bij elke proef **eerst** op wat je verwacht. Kijk daarna pas.

### Opdracht

1. Kijk en lees:
   - [ByteByteGo – Top 6 Load Balancing Algorithms](https://www.youtube.com/watch?v=dBmxNsS3BGE) (video, 5 min).
   - [AWS – What is load balancing?](https://aws.amazon.com/what-is/load-balancing/) (6 min).
   - [ByteByteGo – What Is A CDN?](https://www.youtube.com/watch?v=RI9np1LWzqw) (video, 4 min).
   - [Microsoft Learn – Health probes in Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/health-probes) (8 min).
2. **Twee replica's.** Zet in Terraform het minimum en het maximum aantal replica's op 2. Via een pull request, dus met een plan.
3. **Health probes.** Koppel je liveness probe aan `/health/live` en je readiness probe aan `/health/ready`.
4. **Proef a: de cache.** Zet de TTL tijdelijk op 5 minuten. Roep `GET /movies` een paar keer aan. Voeg een film toe. Roep `GET /movies` tien keer aan. Wat zie je? Waarom?
5. **Proef b: de rate limit.** Stuur twintig keer `POST /movies` binnen een minuut. Hoeveel komen erdoor?
6. **Proef c: de logs.** Stuur één verzoek met `X-Request-ID: proef-c`. Zoek het terug:
   - in de log stream, zie [View log streams](https://learn.microsoft.com/en-us/azure/container-apps/log-streaming);
   - in Log Analytics met een query, zie [Monitor logs with Log Analytics](https://learn.microsoft.com/en-us/azure/container-apps/log-monitoring).

   Welke replica heeft het verzoek afgehandeld? Hoe zie je dat?
7. **Proef d: een kapotte replica.** Bedenk een manier om `/health/ready` op één replica te laten falen. Wat doet Azure met het verkeer?
8. **Proef e: het CDN.** Open je frontend en kijk in DevTools naar de response headers van je JavaScript-bestand. Welke headers gaan over caching? Deploy een kleine wijziging. Waarom ziet een gebruiker de nieuwe versie, terwijl het oude bestand nog in zijn cache staat? Kijk naar de bestandsnamen in je build.
9. **Los proef a op papier op.** Wat heb je nodig zodat beide replica's dezelfde cache zien? Teken het. Je hoeft het niet te bouwen.
10. **Zet het terug.** Minimum 0 of 1 replica, en de TTL op 30 seconden.

### Vragen

1. Is je app stateless? Noem alles wat je app nu in het geheugen onthoudt tussen twee verzoeken.
2. Een gedeelde cache lost proef a op. Wat kost dat, naast geld?
3. Met minimum 0 replica's duurt het eerste verzoek lang. Hoe heet dat, en wat zou een gebruiker merken?
4. Je frontend staat op een CDN en je backend in West Europe. Een gebruiker in Australië opent je site. Wat is snel, en wat niet?
5. Je database is er maar één. Wat gebeurt er als je naar tien replica's van je backend gaat? Denk aan het aantal verbindingen.

### Klaar als

- [ ] Je hebt bij vijf proeven je voorspelling en de uitkomst opgeschreven.
- [ ] Je hebt een query in Log Analytics die alle regels van één request-id laat zien.
- [ ] Het aantal replica's staat terug, via een pull request.

---

## Bonus A – Secrets in Key Vault

Je wachtwoord staat nu in een GitHub-secret, in de state en in de Container App. Zet het in een Key Vault en laat de Container App het daar ophalen met zijn managed identity.

### Klaar als

- [ ] De Container App leest het wachtwoord uit Key Vault.
- [ ] Je hebt een notitie van vijf regels: op hoeveel plekken staat het wachtwoord nu nog, en wie kan erbij?

---

## Bonus B – Een gedeelde cache

Bouw wat je in 6.7 hebt getekend. Zoek eerst op wat het kost, en overleg met Rens voordat je iets aanmaakt.

### Klaar als

- [ ] Proef a uit 6.7 slaagt met twee replica's.
- [ ] Je cache is een nieuwe adapter achter dezelfde port. `MovieService` is niet gewijzigd.

---

## Oplevering laag 6

- **Pull requests:** minstens vier in netflix-backend (cache, security, observability, deployment) en één in netflix-frontend. Met je bijgewerkte `CLAUDE.md`.
- **Je architectuurtekening.** Eén tekening van het hele systeem zoals het nu draait, in `docs/architectuur-laag-6.md` of als afbeelding. Erop staan: de browser, het CDN, de load balancer, de replica's, de cache, de database, de registry, de pipeline en de logs. Zet je trust boundaries erin.
- **Je threat model** in `docs/threat-model.md`, bijgewerkt na 6.5 en 6.6.
- **Je antwoorden.** Beantwoord de vragen per stap in je eigen woorden, in je pull request. Kijk daarna pas bij de antwoorden hieronder.
- **Demo voor Rens:** je wijzigt één regel, opent een pull request, laat het plan zien, merget, en laat de nieuwe versie zien met één verzoek dat je terugvindt in de logs.

---

## Antwoorden

Kijk hier pas als je de vragen zelf hebt beantwoord. Je antwoord hoeft niet letterlijk hetzelfde te zijn.

<details>
<summary>6.1 Een cache</summary>

1. Met alleen de cache in je backend: niet, want je wist de lijst bij elke wijziging. Met `Cache-Control: max-age=30` kan de browser nog 30 seconden de oude lijst tonen zonder je backend iets te vragen.
2. Niemand. Je backend kan niet bij de cache van de browser. Die verloopt pas na `max-age`, of je moet met `no-cache` en een ETag laten controleren of de lijst nog klopt.
3. Beide requests missen de cache, beide vragen de database en beide vullen de cache. Dat is dubbel werk, maar het antwoord klopt. Bij heel veel verkeer heet dit een cache stampede. Bij jou is het niet erg.
4. Ja: het is een bewaarde kopie van iets wat duur is om te berekenen. De invalidatie is het bestand weggooien, met de hand. In laag 5 doet de worker dat voor je.

</details>

<details>
<summary>6.2 Security by design</summary>

1. Nee. Alles wat in je frontend staat, kan elke bezoeker lezen in DevTools. Een geheim in een frontend is geen geheim. Je hebt een login per gebruiker nodig, en die valt buiten deze laag. Tot die tijd verwijder je alleen via Postman.
2. Ja. CORS is een regel van de browser. Het beschermt een gebruiker tegen een andere website die vanuit zijn browser jouw API aanroept. Het is geen authenticatie.
3. Hij zegt niet wie het was. Iedereen met de key is dezelfde. Repudiation blijft open: je kunt niet aantonen wie een film verwijderde.
4. Elke replica telt zelf. Met twee replica's komen er ongeveer twee keer zoveel verzoeken door.
5. API-key: A01 Broken Access Control en A07 Authentication Failures. CORS strak: A02 Security Misconfiguration. Rate limit: A06 Insecure Design, en in de API-lijst API4 Unrestricted Resource Consumption.

</details>

<details>
<summary>6.3 Observability</summary>

1. JSON kan een programma doorzoeken en filteren op een veld, zoals je request-id of je statuscode. In een zin moet je zoeken met tekstpatronen.
2. Het is een logregel met een meetwaarde erin. Tel je die waarden op per minuut, dan heb je een metric. Voor een trace mis je de stappen binnen het verzoek (spans), zoals de tijd van de query, en het doorgeven van het id aan andere diensten.
3. `/health/live` blijft `200`, want het proces draait. `/health/ready` geeft `503`. Opnieuw starten lost een kapotte database niet op. Azure moet alleen even geen verkeer sturen.
4. Bijvoorbeeld iemand die keys raadt (veel `401` van één adres), of iemand die je API overspoelt (veel `429`). Eerst zag je daar niets van.

</details>

<details>
<summary>6.4 Een container</summary>

1. Docker bouwt in lagen en bewaart ze. Verandert alleen je code, dan hoeft de laag met packages niet opnieuw. Dat scheelt minuten per build.
2. Dan zit `.env` in het image. Iedereen die het image kan ophalen, kan je wachtwoord lezen.
3. Hij is leeg. Het eerste verzoek is weer een miss.
4. `reload` houdt je bestanden in de gaten en start opnieuw bij een wijziging. In een container verandert de code niet. Het kost alleen geheugen en rekentijd.

</details>

<details>
<summary>6.5 Terraform</summary>

1. Alles wat Terraform beheert, met alle eigenschappen. Ook sensitive waarden staan er leesbaar in. Wie de state kan lezen, heeft je wachtwoord. Daarom staat de state in een afgeschermd storage account en nooit in git.
2. Het plan laat een wijziging zien: terug naar het aantal in je code. Dat heet drift. Je kiest: je code aanpassen, of `apply` draaien en de handmatige wijziging overschrijven.
3. De Container App kun je in een paar minuten opnieuw maken uit je code en je image. Je data niet.
4. De regel *Allow public access from any Azure service* laat elke dienst binnen Azure toe, ook van andere klanten. Alleen het wachtwoord en TLS beschermen je dan nog. Beter is een privénetwerk, maar dat valt buiten deze laag. Schrijf het risico op in je threat model.
5. De pipeline bouwt bij elke commit een nieuw image met een nieuwe tag. Die tag geef je mee aan `terraform apply`, zonder je code te wijzigen.

</details>

<details>
<summary>6.6 GitHub Actions</summary>

1. Er is geen geheim dat kan lekken en geen geheim dat verloopt. Het bewijs geldt een paar minuten en alleen voor jouw repo en branch. Met alleen een client-ID kan een aanvaller niets. Daarom hoeft het geen secret te zijn.
2. Inloggen faalt. Azure accepteert alleen een bewijs waarin `main` staat, of een pull request. Dat is de reden om `main` te beschermen: wie op `main` mag pushen, mag deployen.
3. Een rol die rollen mag toekennen, zoals *Role Based Access Control Administrator*. Dat is een zware rol voor een pipeline. Het alternatief: jij kent `AcrPull` één keer zelf toe, en de pipeline hoeft dat daarna alleen te lezen. Of je beperkt de rol tot één scope en één soort rol.
4. Met de hash weet je welke code er draait, kun je terug naar een vorige versie, en ziet Terraform dat er iets is veranderd. `latest` zegt niets en verandert onder je handen.
5. De wijziging draait met de rechten van je pipeline. Een plan kan gegevens uitlezen, en de workflow zelf kan zijn aangepast. Laat workflows niet automatisch draaien voor onbekenden, en geef de identity voor pull requests alleen leesrechten. Dit is A03 Software Supply Chain Failures.

</details>

<details>
<summary>6.7 Schalen</summary>

1. Nee, niet helemaal. Je app onthoudt de cache en de tellers van de rate limit. Die zijn per replica verschillend.
2. Een extra dienst die kan uitvallen, een netwerkverzoek per keer dat je de cache leest, en je moet je gegevens omzetten naar tekst of bytes. Een cache in het geheugen is sneller en simpeler. Daarom begin je daarmee.
3. Een cold start. De eerste gebruiker wacht een paar seconden tot er een container is gestart.
4. De pagina, de JavaScript en de CSS komen van een server dichtbij en zijn snel. Elk verzoek naar je API gaat naar Europa en terug. Een CDN helpt alleen bij dingen die voor iedereen hetzelfde zijn.
5. Elke replica opent eigen verbindingen. Je database heeft een maximum. Bij veel replica's raakt dat op en krijg je fouten, terwijl je backend zelf nog ruimte heeft. De database is dan je bottleneck. De oplossingen ken je uit laag 5: een read replica, of een connection pool.

</details>

---

## Na de oplevering

Dit is verdieping. Kijk of luister als je klaar bent.

| Bron | Waarover | Tijd |
|---|---|---|
| [Talk Python #545 – OWASP Top 10 (2025 List) for Python Devs](https://talkpython.fm/episodes/show/545/owasp-top-10-2025-list-for-python-devs) | De hele lijst van 2025, voor Python-ontwikkelaars | 66 min |
| [TechWorld with Nana – Docker Crash Course for Absolute Beginners](https://www.youtube.com/watch?v=pg19Z8LL06w) | Docker van begin tot eind | 68 min |
| [TechWorld with Nana – GitHub Actions Tutorial](https://www.youtube.com/watch?v=R8_veQiYBjI) | Een pipeline met Docker, stap voor stap | 33 min |
| [Azure Architecture Center – Caching guidance](https://learn.microsoft.com/en-us/azure/architecture/best-practices/caching) | Een eigen cache of een gedeelde cache | 30 min |
| [AWS – Caching Best Practices](https://aws.amazon.com/caching/best-practices/) | Andere cache-patronen dan cache-aside | 12 min |

---

[← Laag 5 – Data en events](laag-5-data-en-events.md) · [Terug naar de introductie](00-introductie.md)
