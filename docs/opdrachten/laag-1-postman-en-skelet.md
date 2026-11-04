<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 1 – Postman en het skelet

*Basis*

**Leerdoel:** je begrijpt wat er in een HTTP-request zit, je kunt werken met Postman en je kunt een request volgen door alle lagen van de applicatie.

**Eindresultaat:** je hebt een Postman-collectie voor je API en je hebt zelf één klein endpoint toegevoegd, door alle drie de lagen.

**Branch:** `laag-1-skelet`

---

## 1.1 HTTP en REST

### Opdracht

Lees het [overzicht van HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) en bekijk de [HTTP-methodes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods). Dit moet je onthouden:

| Methode | Betekenis | CRUD |
|---|---|---|
| GET | Ophalen | Read |
| POST | Aanmaken | Create |
| PUT | Vervangen | Update |
| DELETE | Verwijderen | Delete |

Bij **REST** staat de URL voor een *ding* en de methode voor wat je ermee doet. Dus `DELETE /movies/42`, en niet `POST /deleteMovie?id=42`.

### Klaar als

- [ ] Je kunt uitleggen wat er in een request en in een response zit.
- [ ] Je kunt van de statuscodes 200, 201, 204, 404 en 500 zeggen wat ze betekenen.
- [ ] Je kunt uitleggen wat REST inhoudt.

---

## 1.2 Postman leren

### Opdracht

Werk [stap 1 tot en met 5 van de Postman-handleiding](../postman/00-postman-uitleg.md) af. Daarmee heb je een account, een collectie en een environment. Wil je het liever zien? De [Postman Beginner's Course](https://www.youtube.com/watch?v=VywxIQ2ZXw4) behandelt hetzelfde.

### Klaar als

- [ ] Je collectie `Netflix API` bevat een map `Plans` met `GET /plans` en `GET /plans/{id}`.
- [ ] Je URL's gebruiken de variabele `{{base_url}}`.
- [ ] Je kunt een JSON-body meesturen. Dat heb je geoefend met Postman Echo.
- [ ] Je kunt in Postman de statuscode, de body en de headers van een response aanwijzen.

---

## 1.3 Volg een request door de lagen

### Opdracht

Lees eerst [CSR en OOP](../csr-en-oop.md). Open daarna de bestanden van het skelet en volg `GET /plans/1` van begin tot eind:

1. Waar in `main.py` worden de objecten gemaakt?
2. Welke methode in de controller wordt aangeroepen?
3. Wat doet de service, en waar gaat de verbinding open en dicht?
4. Welke query voert de repository uit?
5. Hoe wordt een model een response?

Zet daarna een **breakpoint** in de service: klik naast het regelnummer, zodat er een rode stip verschijnt. Klik met rechts op `run.py`, kies **Debug 'run'** en stuur de request vanuit Postman. PyCharm stopt op die regel. Kijk in het venster **Debug** welke waarden de variabelen hebben en loop met `F8` regel voor regel verder.

Stuur nu `GET /plans/999`. Volg hoe de `NotFoundError` via `main.py` een 404 wordt.

Teken het pad op papier of in een tekenprogramma. Zet er ook bij wat er in elke stap wordt doorgegeven.

### Klaar als

- [ ] Je tekening laat zien hoe `GET /plans/1` en `GET /plans/999` lopen.
- [ ] Je kunt uitleggen waarom de service geen statuscode kent.
- [ ] Je kunt het verschil tussen een model en een schema uitleggen.
- [ ] Je kunt de vier [regels voor Peewee met FastAPI](../csr-en-oop.md#regels-voor-peewee-met-fastapi) in je eigen woorden uitleggen.

---

## 1.4 Je eerste endpoint

### Opdracht

Voeg `GET /plans/cheapest` toe. Dit endpoint geeft het goedkoopste abonnement terug. Werk van beneden naar boven:

1. **Repository:** een methode die het goedkoopste abonnement ophaalt.
2. **Service:** een methode die de repository aanroept en een schema teruggeeft.
3. **Controller:** een nieuwe route.
4. **Postman:** een nieuwe request in de map `Plans`.

Je gaat hier waarschijnlijk tegen een fout aanlopen. Lees de foutmelding goed en bedenk waarom FastAPI `cheapest` als een `plan_id` ziet.

### Klaar als

- [ ] `GET /plans/cheapest` geeft het goedkoopste abonnement.
- [ ] `GET /plans/1` werkt nog steeds.
- [ ] Je kunt uitleggen waarom de volgorde van je routes uitmaakt.

---

## 1.5 Maak het stuk

### Opdracht

Doe dit één voor één. Bekijk elke keer het antwoord in Postman en de melding in het venster **Run**, en herstel het daarna.

1. Haal in `main.py` de exception handler voor `NotFoundError` weg en stuur `GET /plans/999`.
2. Stuur `GET /plans/abc`.
3. Stuur `POST /plans`.

### Klaar als

- [ ] Je kunt uitleggen waarom je een 500, een 422 en een 405 kreeg.
- [ ] Je weet in welke laag elk probleem wordt afgehandeld.

---

## Oplevering laag 1

- **Pull request** met `GET /plans/cheapest`.
- **Tekening** van het pad door de lagen. Voeg die toe aan je pull request.
- **Demo:** roep je endpoints aan in Postman en loop door de code.
- **Vragen die je in de demo kunt verwachten:**
  - “Waarom roept de controller de repository niet direct aan?”
  - “Waar maak je een `PlanService`, en waarom daar?”
  - “Wat is `{{base_url}}` en waarom gebruik je die?”
  - “Wat is het verschil tussen een 404 en een 422?”

---

[← Laag 0 – Werkplek](laag-0-werkplek.md) · [Laag 2 – Films →](laag-2-films.md)
