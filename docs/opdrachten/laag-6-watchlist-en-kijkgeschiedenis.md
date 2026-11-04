<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 6 – Watchlist en kijkgeschiedenis

*Uitbreiding*

**Leerdoel:** je brengt alles samen: services die samenwerken, regels over meerdere tabellen en een transactie die meer doet dan één ding.

**Eindresultaat:** elk profiel heeft een watchlist en een kijkgeschiedenis. De applicatie is compleet.

**Branch:** `laag-6-watchlist`

---

## 6.1 Watchlist

### Opdracht

Maak `WatchlistItem` volgens [§3.6 van het MVP](../netflix-mvp.md#36-watchlist-en-kijkgeschiedenis-laag-6) en bouw de watchlist-endpoints uit [§4.6](../netflix-mvp.md#46-watchlist-en-kijkgeschiedenis-laag-6).

De body van `POST /profiles/{id}/watchlist` bevat `movie_id` of `series_id`. Hierbij horen deze regels uit [§5](../netflix-mvp.md#5-regels):

- **R12:** precies één van de twee is meegegeven.
- **R13:** niet twee keer hetzelfde op de watchlist.
- **R14:** een kinderprofiel kan alleen content met `minimum_age` 12 of lager toevoegen.

Maak voor R14 een `ForbiddenError` die status 403 geeft.

Een watchlist-item kan naar een film of naar een serie wijzen. Dat moet je ook terugzien in de response. Bedenk zelf hoe die eruitziet.

### Klaar als

- [ ] Je kunt films en series op de watchlist zetten en eraf halen.
- [ ] R12, R13 en R14 hebben elk een foutgeval in Postman.
- [ ] Je kunt uitleggen waarom `movie` en `series` hier allebei optioneel zijn, en wat het nadeel daarvan is.

---

## 6.2 Kijkvoortgang

### Opdracht

Maak `WatchProgress` en bouw `POST /profiles/{id}/history`. De body bevat `movie_id` of `episode_id`, en `progress_seconds`.

Dit endpoint heeft de meeste regels van het hele traject. Werk ze één voor één af:

- **R12:** precies één soort content.
- **R14:** kinderprofielen. Voor een aflevering kijk je naar de `minimum_age` van de serie.
- **R15:** niet verder dan de duur.
- **R18:** bestaat er al een voortgang, dan werk je die bij.
- **R16:** vanaf 90% is het `finished`.
- **R17:** een afgekeken film gaat van de watchlist, in dezelfde transactie.

Dit wordt een lange methode als je niet oplet. Splits de regels op in kleine, duidelijk benoemde methodes. Moet je de watchlist aanpassen, geef dan de repository mee via de constructor.

### Klaar als

- [ ] Elke regel is getest in Postman.
- [ ] Twee keer voortgang opslaan geeft één rij, en geen twee.
- [ ] Je hebt bewezen dat bij een fout in R17 ook de voortgang niet wordt opgeslagen.
- [ ] Je service-methode leest als een verhaal.

---

## 6.3 Geschiedenis en verder kijken

### Opdracht

Bouw `GET /profiles/{id}/history` en `GET /profiles/{id}/continue-watching`.

Zet in de response de titel van de film of aflevering, niet alleen het id. Let op: bij een aflevering heb je ook de serie nodig. Kijk in je SQL-log naar het aantal queries en voorkom het [N+1-probleem](laag-3-series.md#35-het-n1-probleem).

### Klaar als

- [ ] De geschiedenis staat op volgorde: laatst bekeken eerst.
- [ ] `continue-watching` toont alleen wat niet is afgekeken.
- [ ] Het aantal queries groeit niet mee met het aantal rijen.

---

## 6.4 Terugkijken

### Opdracht

Je hebt nu een complete backend. Kijk terug op je eigen code, zoals een reviewer dat zou doen:

1. Open je oudste code uit laag 2. Wat zou je nu anders doen? Pas dat aan.
2. Loop de [afspraken uit CSR en OOP](../csr-en-oop.md#oop-afspraken) na. Waar wijk je af?
3. Zoek de grootste methode in je project. Kan die kleiner?
4. Werk de `README.md` bij: wat doet de applicatie, en hoe start iemand anders die?
5. Draai je hele Postman-collectie en controleer of alles groen is.

### Klaar als

- [ ] Je hebt minstens één verbetering doorgevoerd in je oude code.
- [ ] Iemand anders kan met je README de app starten.
- [ ] Alle tests in Postman zijn groen.

---

## Oplevering laag 6

- **Pull request** met de watchlist, kijkvoortgang en je verbeteringen.
- **Tekening** van het volledige datamodel.
- **Eindpresentatie:** vertel in je eigen woorden hoe de applicatie in elkaar zit. Doorloop in Postman het hele verhaal: maak een account, voeg een profiel toe, zet een film op de watchlist, kijk die af en toon de geschiedenis.
- **Vragen die je in de presentatie kunt verwachten:**
  - “Welke regel was het moeilijkst, en waarom?”
  - “Laat de transactie van R17 zien. Wat gebeurt er als de tweede stap misgaat?”
  - “Hoe zou je de watchlist ontwerpen zonder twee optionele foreign keys?”
  - “Wat is het grootste voordeel van CSR gebleken? En het grootste nadeel?”
  - “Wat zou je moeten toevoegen om dit echt live te zetten?”

**Gefeliciteerd: je hebt een complete backend gebouwd.**

---

[← Laag 5 – Gebruikers en profielen](laag-5-gebruikers-en-profielen.md) · [Terug naar de introductie](00-introductie.md)
