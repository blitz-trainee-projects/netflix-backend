<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Postman – uitleg

*Hoort bij [laag 1](../opdrachten/laag-1-postman-en-skelet.md#12-postman-leren) en [laag 2](../opdrachten/laag-2-films.md#26-testen-in-postman)*

> **Gecontroleerd op 4 november 2026** aan de hand van de [documentatie van Postman](https://learning.postman.com/docs/getting-started/first-steps/sending-the-first-request/). Postman verandert regelmatig. Ziet een scherm er anders uit, volg dan de officiële documentatie en meld het aan je trainer.

Je API heeft geen frontend. Er is dus geen knop om op te klikken. **Postman** is een programma waarmee je zelf HTTP-requests maakt, verstuurt en het antwoord bekijkt. Je kunt het zien als een browser voor API's, die ook POST, PUT en DELETE kan.

## Begrippen

| Begrip | Wat is het? | In dit traject |
|---|---|---|
| **Request** | Eén vraag aan een API: methode, URL, eventueel headers en body | `GET {{base_url}}/plans` |
| **Response** | Het antwoord: statuscode, headers en body | `200 OK` met JSON |
| **Collection** | Een verzameling opgeslagen requests, als een projectmap | `Netflix API` |
| **Folder** | Een map binnen een collectie | `Plans`, `Movies` |
| **Environment** | Een set variabelen voor één omgeving | `Lokaal` |
| **Variabele** | Een waarde met een naam, die je gebruikt met `{{naam}}` | `{{base_url}}`, `{{movie_id}}` |
| **Script** | Stukje JavaScript dat na de response draait | Een id bewaren of een test uitvoeren |
| **Test** | Een controle op de response, die groen of rood wordt | “Status is 201” |

## Hoe het scherm in elkaar zit

```
┌────────────┬───────────────────────────────────────────────────┐
│            │ Tabbladen                     Environment-selector │
│  Sidebar   ├───────────────────────────────────────────────────┤
│            │ [GET ▾] [ {{base_url}}/plans            ] [Send]  │
│ Collections│ Params | Authorization | Headers | Body | Scripts │
│ Environ-   │  ← hier bouw je de request                        │
│ ments      ├───────────────────────────────────────────────────┤
│            │ Response: 200 OK · 45 ms · 312 B                  │
│            │ Body | Cookies | Headers | Test Results           │
│            │  ← hier lees je het antwoord                      │
└────────────┴───────────────────────────────────────────────────┘
```

**De onderdelen van een request:**

| Tabblad | Waarvoor | Voorbeeld |
|---|---|---|
| Methode en URL | Wat je wilt doen, en waar | `POST {{base_url}}/movies` |
| **Params** | Query parameters, de waarden na de `?` | `search=dark` |
| **Headers** | Extra informatie over de request | `Content-Type: application/json` |
| **Body** | De gegevens die je meestuurt | JSON met een film |
| **Scripts** | Code die vóór of na de request draait | Een test |

**De onderdelen van een response:**

| Onderdeel | Wat je ziet |
|---|---|
| **Status** | De statuscode, zoals `201 Created` |
| **Time** | Hoe lang het duurde |
| **Body** | Het antwoord, meestal JSON |
| **Headers** | Extra informatie over het antwoord |
| **Test Results** | Welke tests slaagden |

---

## Stap 1 – Installeren en inloggen

1. Installeer de **desktop-app** zoals beschreven in [laag 0](../opdrachten/laag-0-werkplek.md#01-tools-installeren). Gebruik niet de webversie: de desktop-app kan bij de API op je eigen laptop.
2. Maak een eigen, gratis account op [postman.com](https://www.postman.com) en log in. Zonder account kun je wel requests versturen, maar geen collecties opslaan.

## Stap 2 – Je eerste request

1. Start je API in PyCharm met `run.py`.
2. Klik in Postman bovenaan de werkruimte op **Add** (het plusje) om een nieuw tabblad te openen.
3. Laat de methode op **GET** staan en vul in: `http://127.0.0.1:8000/plans`
4. Klik op **Send**.
5. Je ziet onderin `200 OK` en een lijst met drie abonnementen.

## Stap 3 – Opslaan in een collectie

1. Klik in de sidebar op **Add** (het plusje) en kies **Collection**. Noem die `Netflix API`.
2. Maak in de collectie een map `Plans`.
3. Sla je request op met **Save**, in de map `Plans`, met de naam `Alle abonnementen`.
4. Maak ook een request voor `GET /plans/1` en noem die `Eén abonnement`.

Maak er een gewoonte van om elke request op te slaan. Je collectie groeit mee met je API en aan het eind heb je een complete testset.

## Stap 4 – Een environment en variabelen

Je typt nu steeds `http://127.0.0.1:8000`. Dat is onhandig, en als je API ooit ergens anders draait, moet je alles aanpassen. Daarom gebruik je een variabele.

1. Klik in de sidebar op **Add** en kies **Environments**. Noem hem `Lokaal`.
2. Voeg een variabele toe met de naam `base_url` en de waarde `http://127.0.0.1:8000`.
3. Kies rechtsboven in de **environment-selector** `Lokaal`.
4. Verander de URL van je requests in `{{base_url}}/plans` en `{{base_url}}/plans/1`.
5. Klik op **Send**. Het werkt nog steeds.

Krijg je een foutmelding over de URL, dan is je environment niet actief. Kies rechtsboven opnieuw `Lokaal`.

## Stap 5 – Een body meesturen

Je API kan nog geen POST aan. Oefen daarom met **Postman Echo**, een testdienst die teruggeeft wat je stuurt.

1. Maak een nieuwe request: **POST** naar `https://postman-echo.com/post`
2. Kies het tabblad **Body** → **raw** → rechts **JSON**.
3. Vul in:

   ```json
   {
     "title": "Mijn eerste film",
     "release_year": 2026
   }
   ```

4. Klik op **Send** en zoek je JSON terug in het antwoord, bij `data`.
5. Bekijk ook de `headers` in het antwoord. Postman heeft automatisch `Content-Type: application/json` toegevoegd. Daaraan ziet de server dat de body JSON is.

**Hier stopt laag 1.** Ga door met stap 6 zodra je in laag 2 bent.

---

## Stap 6 – Een POST-request naar je eigen API

1. Maak in je collectie een map `Movies`.
2. Maak een request **POST** `{{base_url}}/movies` met een JSON-body:

   ```json
   {
     "title": "Testfilm",
     "description": "Een film om mee te testen",
     "release_year": 2026,
     "duration_minutes": 120,
     "minimum_age": 12
   }
   ```

3. Klik op **Send**. Je krijgt `201 Created` en de film met zijn `id`.

## Stap 7 – Een id onthouden

Na het aanmaken wil je diezelfde film ophalen, wijzigen en verwijderen. In plaats van het id steeds over te typen, laat je Postman dat onthouden.

1. Open bij `POST /movies` het tabblad **Scripts** en kies **Post-response**.
2. Vul in:

   ```javascript
   const movie = pm.response.json();
   pm.environment.set("movie_id", movie.id);
   ```

3. Klik op **Send**.
4. Maak de andere requests met `{{base_url}}/movies/{{movie_id}}`.

Nu kun je achter elkaar aanmaken, ophalen, wijzigen en verwijderen, zonder iets over te typen.

## Stap 8 – Tests schrijven

Met een test laat je Postman zelf controleren of het antwoord klopt. Zet dit bij **Scripts** → **Post-response**:

```javascript
pm.test("Status is 201", function () {
  pm.response.to.have.status(201);
});

pm.test("Titel klopt", function () {
  const movie = pm.response.json();
  pm.expect(movie.title).to.eql("Testfilm");
});
```

Klik op **Send** en open onderin **Test Results**. Is een test rood, dan klopt je API niet, of je test.

**Schrijf bij elke request minstens een test op de statuscode.** Zo zie je meteen of je iets stuk hebt gemaakt, bijvoorbeeld bij een refactor.

---

## Valkuilen

| Je ziet | Oorzaak | Oplossing |
|---|---|---|
| *Could not send request* of *ECONNREFUSED* | Je API draait niet | Start de API in PyCharm en kijk in het venster **Run** |
| `404 Not Found` met `{"detail":"Not Found"}` | De URL bestaat niet | Controleer de URL en het pad |
| `404` met je eigen melding | De URL klopt, maar het item bestaat niet | Controleer het id |
| `405 Method Not Allowed` | Deze URL bestaat, maar niet met deze methode | Controleer de methode |
| `422 Unprocessable Content` | De body of parameter klopt niet met je schema | Lees de `detail` in het antwoord: daar staat welk veld fout is |
| `{{base_url}}` wordt niet ingevuld | Geen environment gekozen | Kies rechtsboven `Lokaal` |
| De body wordt niet herkend | **Text** gekozen in plaats van **JSON** | Kies **Body** → **raw** → **JSON** |

## Bronnen

- [Je eerste request versturen](https://learning.postman.com/docs/getting-started/first-steps/sending-the-first-request/)
- [Collecties maken](https://learning.postman.com/docs/use/use-collections/create-collections)
- [Variabelen](https://learning.postman.com/docs/sending-requests/variables/variables/)
- [Environments beheren](https://learning.postman.com/docs/sending-requests/variables/managing-environments/)
- [Een collectie exporteren](https://learning.postman.com/docs/getting-started/importing-and-exporting/exporting-data) (handig als back-up)
- [Postman Beginner's Course (freeCodeCamp)](https://www.youtube.com/watch?v=VywxIQ2ZXw4): video van ongeveer 2 uur

---

[← Laag 1 – Postman en het skelet](../opdrachten/laag-1-postman-en-skelet.md) · [Laag 2 – Films →](../opdrachten/laag-2-films.md)
