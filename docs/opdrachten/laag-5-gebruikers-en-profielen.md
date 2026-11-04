<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 5 – Gebruikers en profielen

*Uitbreiding*

**Leerdoel:** je bouwt echte business rules in de service en je begrijpt wat een transactie doet.

**Eindresultaat:** accounts hebben een abonnement en meerdere profielen, en de regels daaromheen worden afgedwongen.

**Branch:** `laag-5-profielen`

**Bronnen:** [Peewee: Framework Integration](https://docs.peewee-orm.com/en/latest/peewee/framework_integration.html)

> Er zijn geen wachtwoorden en er is geen login. Een account is hier alleen een rij met een e-mailadres. In een echte applicatie zou je dit nooit zo laten.

---

## 5.1 Accounts en profielen

### Opdracht

Maak `Account` en `Profile` volgens [§3.5 van het MVP](../netflix-mvp.md#35-gebruikers-en-profielen-laag-5). Dit is het moment waarop het abonnement uit het skelet echt iets gaat doen.

Gebruik in je schema `EmailStr` voor het e-mailadres. Die komt mee met FastAPI.

### Klaar als

- [ ] De tabellen staan in DBeaver, met de juiste foreign keys.
- [ ] Een ongeldig e-mailadres geeft een 422.

---

## 5.2 Account aanmaken in een transactie

### Opdracht

Bouw `POST /accounts`. De body bevat het e-mailadres, het abonnement en de naam van het eerste profiel.

Regel [R7](../netflix-mvp.md#5-regels) zegt: account en profiel worden samen aangemaakt, of allebei niet. Dat is een **transactie**. Omdat je `with db:` gebruikt, heb je die al.

Bewijs dat het werkt:

1. Zet tijdelijk een `raise` tussen het aanmaken van het account en het profiel.
2. Stuur de request.
3. Controleer in DBeaver dat er geen account is opgeslagen.
4. Haal de `raise` weg.

Controleer ook regel [R6](../netflix-mvp.md#5-regels): een e-mailadres is uniek.

### Klaar als

- [ ] Een account krijgt automatisch zijn eerste profiel.
- [ ] Je hebt bewezen dat er na een fout geen half account overblijft.
- [ ] Je kunt in je eigen woorden uitleggen wat een transactie is.
- [ ] Een onbekend abonnement geeft een 404.

---

## 5.3 Profielen

### Opdracht

Bouw de endpoints voor profielen uit [§4.5](../netflix-mvp.md#45-gebruikers-en-profielen-laag-5), met deze regels:

- [R8](../netflix-mvp.md#5-regels): niet meer profielen dan het abonnement toestaat.
- [R10](../netflix-mvp.md#5-regels): een profielnaam is uniek binnen het account.
- [R11](../netflix-mvp.md#5-regels): het laatste profiel kun je niet verwijderen.

Schrijf de regels als aparte, duidelijk benoemde methodes in de service, bijvoorbeeld `_ensure_profile_limit_not_reached`. Zo lees je de hoofdmethode als een verhaal.

### Klaar als

- [ ] Elke regel heeft een foutgeval in Postman.
- [ ] Twee accounts kunnen allebei een profiel “Papa” hebben.
- [ ] De regels staan in de service en de repository weet er niets van.

---

## 5.4 Ander abonnement

### Opdracht

Bouw `PUT /accounts/{id}/plan`, met regel [R9](../netflix-mvp.md#5-regels): een account met vier profielen kan niet naar een abonnement met maximaal twee.

Bouw daarna `GET /accounts/{id}` en `DELETE /accounts/{id}`.

### Klaar als

- [ ] Omlaag gaan met te veel profielen geeft een 409 met een duidelijke melding.
- [ ] `GET /accounts/{id}` toont het abonnement en de profielen.
- [ ] Verwijder je een account, dan zijn de profielen weg.
- [ ] Je Postman-collectie heeft een map `Accounts`, met tests.

---

## Oplevering laag 5

- **Pull request** met accounts en profielen.
- **Demo:** maak een account aan op het goedkoopste abonnement. Voeg profielen toe tot het maximum en laat zien wat er daarna gebeurt.
- **Vragen die je in de demo kunt verwachten:**
  - “Waarom staat regel R8 in de service, en niet in de database?”
  - “Wat is een transactie, en waar begint en eindigt die in jouw code?”
  - “Wat zou er misgaan zonder transactie bij `POST /accounts`?”
  - “Twee requests voegen tegelijk een profiel toe, en er is nog één plek vrij. Wat gebeurt er?”

---

[← Laag 4 – Genres, filteren en pagineren](laag-4-genres.md) · [Laag 6 – Watchlist en kijkgeschiedenis →](laag-6-watchlist-en-kijkgeschiedenis.md)
