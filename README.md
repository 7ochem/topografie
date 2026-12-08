# Topografie oefenen

Een webspel om de topografie van school thuis te oefenen. Elke kaart hoort bij één werkblad uit de klas: dezelfde
namenlijst, en een kaart die eruitziet als het papier. Zo herkennen kinderen en ouders hem meteen.

Spelen: https://7ochem.github.io/topografie/

## Lokaal draaien

Nodig: [Node.js](https://nodejs.org/) 20 of nieuwer. Meer niet: de server gebruikt alleen wat in Node zit.

```bash
npm start
```

Open daarna http://localhost:8000. Het bestand `public/index.html` direct openen werkt niet, want het spel haalt
de kaarten op.

Is poort 8000 al bezet? Kies dan een andere poort:

```bash
npm start -- 8001
```

Testen kan met [Playwright](https://playwright.dev/). Installeer dat de eerste keer:

```bash
npm install
npx playwright install chromium
```

Daarna:

```bash
npm test
```

De test opent elke kaart, speelt een ronde Wat is dit? en een Proeftoets, en kijkt of het spel op een telefoon werkt.

## Bijdragen

Bijdragen gaan via een pull request naar `main`. Elke push naar `main` zet de site meteen live.

- Eén onderwerp per pull request.
- `npm test` moet slagen.
- Alle tekst in het spel is Nederlands, in korte, eenvoudige zinnen voor kinderen. Code en commentaar zijn Engels.
- Namen staan precies zoals op de namenlijst van het werkblad, ook als de spelling afwijkt. Andere namen
  (bijvoorbeeld de Duitse of Engelse naam) tellen niet als goed.

### Auteursrecht

De werkbladen van school zijn auteursrechtelijk beschermd. Daarom:

- Zet nooit foto's, scans of uitsneden van een werkblad in de repo, ook niet in een pull request. De map `fotos/`
  staat daarom in `.gitignore`.
- Neem van een werkblad alleen de namenlijst over en hoe de kaart eruitziet: het kader, de soorten lijnen, grijze
  buurlanden en het patroon van het water.
- Teken een kaart nooit over van een werkblad. Maak hem uit open kaartbronnen (hieronder) en pas die alleen aan
  aan de foto.
- Noem geen uitgever of lesmethode, niet in de code, niet in de kaarten en niet in commits of pull requests.

### Open kaartbronnen

| Bron | Gebruikt voor |
|---|---|
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | Kusten, meren, kanalen, gebieden zoals gebergten |
| [Natural Earth](https://www.naturalearthdata.com) | Landen, rivieren en meren op wereld- en Europakaarten |
| [geoBoundaries](https://www.geoboundaries.org) | Grenzen van provincies, deelstaten en gemeenten |
| CBS/Kadaster | Het kaartje van Nederland in de hoek |

Elke kaart noemt zijn bronnen linksonder op de kaart (`credit` in de kaartdata). Gebruik je een nieuwe bron, zet
hem daar dan bij.

Hoe een kaart gemaakt wordt, staat in [tools/maps/README.md](tools/maps/README.md).

## Licentie

De code valt onder de [MIT-licentie](LICENSE).

De kaartdata in `public/maps/` valt niet onder MIT, maar onder de licenties van de bronnen. Kaarten met data uit
OpenStreetMap (Zeeland, Groningen & Drenthe en Duitsland) vallen onder de
[Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/): noem de bron, en deel afgeleide
kaartdata onder dezelfde licentie. Welke bronnen een kaart gebruikt, staat linksonder op die kaart.
