---
description: 'Katselmoi koodi. Varmista, ettei koodissa ole turhaa toisteisuutta ja turhia riippuvuuksia. Varmista, että testit ovat laadukkaita ja kattavia. Tarkista myös tietoturvan näkökulmasta: onko sovellus käynnistetty debug=True asetuksella? Onko koodissa kovakoodattuja salaisuuksia? Validoidaanko käyttäjän syöte?'
agent: 'ask'
---
Katselmoi projektin koodi ja raportoi löydökset listana.

Vaatimukset:

1. Katselmoi koko projektin lähdekoodi ja testit, älä rajaa työtä git diffiin tai viimeisimpiin muutoksiin.
2. Kokoa ensin luettelo projektin lähdekoodi- ja testitiedostoista ja käy jokainen niistä läpi. Tarkista lisäksi katselmoinnin kannalta olennaiset asetukset, riippuvuusmanifestit ja projektiohjeet.
3. Älä käsittele generoitua tulostetta, välimuistia tai virtuaaliympäristöä lähdekoodina. Tarkista lock-tiedosto tai muu tukitiedosto, jos löydös tai katselmoinnin aihe sitä edellyttää.
4. Tee katselmointi itse, älä delegoi sitä aliagentille.
5. Älä muuta tiedostoja katselmoinnin aikana.
6. Käsittele eri näkökulmat omissa osioissaan. Jos osiosta ei löydy huomautettavaa, kerro se ja perustele lyhyesti.
7. Esitä jokainen löydös listana, ilmoita vakavuus, tiedosto ja rivinumero(t), vaikutus sekä konkreettinen korjausehdotus. Erota varmistetut virheet epävarmoista huomioista.
8. Kerro, mitä analyysi-, testi- tai muita tarkistuskomentoja ajoit ja niiden tulokset. Älä väitä testien menneen läpi, jos niitä ei ajettu.
9. Raportin lopussa luettele kaikki katselmoinnissa oikeasti läpikäydyt tiedostot, myös asetukset ja ohjeet. Erota lähde- ja testitiedostot muista tiedostoista.
10. Kerro selvästi, jos et pystynyt tarkistamaan jotakin tiedostoa tai jos katselmointi rajautui muusta syystä. Älä kutsu tarkastelua koko projektin katselmoinniksi, ellei kaikkia lähdekoodi- ja testitiedostoja ole käyty läpi.