import json
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.parse import urlparse

from pelitehdas import luo_peli


OSOITE = "127.0.0.1"
PORTTI = 8000
VERKKOSIVU = Path(__file__).resolve().parent.parent / "web"
PELIT = {}
PELILUKKO = Lock()
PELI_NIMET = {
    "a": "Kaksinpeli",
    "b": "Kiertäjä",
    "c": "Muistava tekoäly",
}
SIIRTO_NIMET = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}
VOITTOJEN_TAVOITE = 3
VOITTOJOHTO = 2
TIEDOSTOT = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/styles.css": ("styles.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}


class Pelipalvelin(BaseHTTPRequestHandler):
    def do_GET(self):
        polku = urlparse(self.path).path
        tiedosto = TIEDOSTOT.get(polku)

        if tiedosto is None:
            self.send_error(404)
            return

        nimi, sisaltotyyppi = tiedosto
        sisalto = (VERKKOSIVU / nimi).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", sisaltotyyppi)
        self.send_header("Content-Length", str(len(sisalto)))
        self.end_headers()
        self.wfile.write(sisalto)

    def do_POST(self):
        polku = urlparse(self.path).path

        try:
            tiedot = self._lue_json()
            if polku == "/api/games":
                vastaus = self._aloita_peli(tiedot)
            elif polku == "/api/move":
                vastaus = self._pelaa_kierros(tiedot)
            else:
                self._laheta_json({"error": "Tuntematon osoite."}, 404)
                return
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as virhe:
            self._laheta_json({"error": str(virhe)}, 400)
            return

        self._laheta_json(vastaus)

    def _lue_json(self):
        pituus = int(self.headers.get("Content-Length", "0"))
        if pituus < 0 or pituus > 4096:
            raise ValueError("Pyynnön koko ei kelpaa.")

        tiedot = json.loads(self.rfile.read(pituus).decode("utf-8"))
        if not isinstance(tiedot, dict):
            raise ValueError("Pyyntö ei ole kelvollinen.")
        return tiedot

    def _aloita_peli(self, tiedot):
        pelityyppi = tiedot.get("mode")
        if not isinstance(pelityyppi, str) or pelityyppi not in PELI_NIMET:
            raise ValueError("Valitse kelvollinen pelimuoto.")

        peli_id = secrets.token_urlsafe(24)
        with PELILUKKO:
            PELIT[peli_id] = (pelityyppi, luo_peli(pelityyppi))

        return {"sessionId": peli_id, "mode": pelityyppi}

    def _pelaa_kierros(self, tiedot):
        peli_id = tiedot.get("sessionId")
        siirto = tiedot.get("move")
        vastustajan_siirto = tiedot.get("opponentMove")
        if not isinstance(peli_id, str):
            raise ValueError("Peliä ei löytynyt. Aloita uusi peli.")

        with PELILUKKO:
            peli_tiedot = PELIT.get(peli_id)
            if peli_tiedot is None:
                raise ValueError("Peliä ei löytynyt. Aloita uusi peli.")

            pelityyppi, peli = peli_tiedot
            ennen = peli.pelitilanne()
            if (
                max(ennen["ekan_pisteet"], ennen["tokan_pisteet"]) >= VOITTOJEN_TAVOITE
                and abs(ennen["ekan_pisteet"] - ennen["tokan_pisteet"]) >= VOITTOJOHTO
            ):
                raise ValueError("Peli on jo päättynyt.")

            if pelityyppi == "a":
                if not isinstance(vastustajan_siirto, str):
                    raise ValueError("Toisen pelaajan siirto ei kelpaa.")
                tokan_siirto = peli.pelaa_kierros(siirto, vastustajan_siirto)
            else:
                tokan_siirto = peli.pelaa_kierros(siirto)
            jalkeen = peli.pelitilanne()

        if jalkeen["tasapelit"] > ennen["tasapelit"]:
            tulos = "tasapeli"
        elif jalkeen["ekan_pisteet"] > ennen["ekan_pisteet"]:
            tulos = "voitto"
        else:
            tulos = "tappio"

        peli_paattyi = (
            max(jalkeen["ekan_pisteet"], jalkeen["tokan_pisteet"]) >= VOITTOJEN_TAVOITE
            and abs(jalkeen["ekan_pisteet"] - jalkeen["tokan_pisteet"]) >= VOITTOJOHTO
        )
        return {
            "playerMove": siirto,
            "opponentMove": tokan_siirto,
            "playerMoveName": SIIRTO_NIMET[siirto],
            "opponentMoveName": SIIRTO_NIMET[tokan_siirto],
            "result": tulos,
            "score": jalkeen,
            "modeName": PELI_NIMET[pelityyppi],
            "gameOver": peli_paattyi,
        }

    def _laheta_json(self, tiedot, tila=200):
        sisalto = json.dumps(tiedot).encode("utf-8")
        self.send_response(tila)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(sisalto)))
        self.end_headers()
        self.wfile.write(sisalto)


def main():
    palvelin = ThreadingHTTPServer((OSOITE, PORTTI), Pelipalvelin)
    print(f"Kuunkehrä on valmis: http://{OSOITE}:{PORTTI}")
    try:
        palvelin.serve_forever()
    except KeyboardInterrupt:
        print("\nSuljetaan Kuunkehrä...")
    finally:
        palvelin.server_close()


if __name__ == "__main__":
    main()
