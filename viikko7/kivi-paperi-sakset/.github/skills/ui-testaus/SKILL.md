---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
---

1. Käynnistä projektin juuressa `uv run python src/verkkopalvelin.py`. Avaa `http://127.0.0.1:8000` Playwright MCP:n selaimella. Jos palvelin on jo käynnissä, käytä sitä

2. Testaa kaikki pelimuodot: aloita peli, tee siirtoja ja tarkista siirrot, tulokset ja pisteet. Kaksinpelissä tarkista molempien pelaajien vuorot

3. Pelaa ottelu loppuun ja varmista, että peli päättyy vähintään kolmen voiton ja kahden voiton johdon jälkeen. Tarkista kaksinpelissä, että 3–2 jatkuu ja 4–2 päättyy. Testaa myös tasapeli

4. Käyttöliittymässä ei voi syöttää virheellistä siirtoa, joten tarkista virheellinen pelimuoto Playwrightin sivukontekstista `POST /api/games` -pyynnöllä. Raportoi tulokset testatuittain ja mainitse virheet tai testaamatta jääneet kohdat. Älä väitä testiä onnistuneeksi, jos et voinut suorittaa sitä