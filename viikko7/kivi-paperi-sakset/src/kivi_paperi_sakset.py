from tuomari import Tuomari


class KiviPaperiSakset:
    def __init__(self):
        self._tuomari = Tuomari()

    def pelaa(self):
        tuomari = self._tuomari

        ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        if not self._onko_ok_siirto(ekan_siirto):
            raise ValueError("Ensimmäisen pelaajan siirto ei kelpaa.")

        if tokan_siirto is None:
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        if not self._onko_ok_siirto(tokan_siirto):
            raise ValueError("Toisen pelaajan siirto ei kelpaa.")

        self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        return tokan_siirto

    def pelitilanne(self):
        return {
            "ekan_pisteet": self._tuomari.ekan_pisteet,
            "tokan_pisteet": self._tuomari.tokan_pisteet,
            "tasapelit": self._tuomari.tasapelit,
        }

    def _onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")
