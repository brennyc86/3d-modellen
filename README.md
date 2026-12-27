# 3D-modellen

Algemene verzameling 3D-printbare modellen die Claude voor Brendan ontwerpt.
Elk project is parametrisch (Python: `shapely` + `trimesh` + `manifold3d`) met
kant-en-klare STL's, previews en een eigen README.

## Projecten

| Map | Wat | Status |
|---|---|---|
| [`afdekplaat-scheepsopening`](afdekplaat-scheepsopening/) | 2-delig afdekplaatje voor een handgezaagde opening in het schot (kat weg bij de elektrakabels). Insteekrichel met vol contact, lap-naad + 2 schroeven, open kabelsleuf. Past op Bambu A1 (≤243 mm). | ✅ v4 |
| [`a1mini-boot-montage`](a1mini-boot-montage/) | Pootklemmen om een Bambu Lab A1 mini vast te zetten op een (te krap) plankje op de zeilboot. Schroeven binnen de footprint. | ✅ v1 |
| [`airtag-kattentuig`](airtag-kattentuig/) | Houder voor een Ø35 × 8 mm tracker aan een kattentuigje. Eén stuk TPU, geen support en nergens een brug: tag onder een 2,2 mm lip, twee uitstulpingen met een rechtopstaand riemgat van 15 × 8 mm. Bak is in doorsnede een kiezel; twee losse ogen plus een dubbel oog (tri-glide) om hem op een kort stuk riem te klemmen. | ✅ v8 |
| [`kangoo-haakje`](kangoo-haakje/) | Haakje voor sierverlichting in de Kangoo: gladde pen met kleine klikribbel (M3/M4/M5/M6/M8) voor de schroefdraadgaten, draad blijft ongemoeid; plus variant met losse bout. Draadmaat nog niet bevestigd. | 🧪 v3 (maat testen) |
| [`boordcomputer-beugel`](boordcomputer-beugel/) | Onzichtbare ophanging boordcomputer (75×75 gatenpatroon): trapezium-muurplaat (1 schroef midden boven) + 2 rails, 45° zwaluwstaart en 10° taps die zich onder eigen gewicht vastklemt, geen harde aanslag, alle schroeven verzonken, totaal 5 mm dik. Geen support. | 🧪 v2 (proefprint) |

## Zelf opnieuw genereren

```bash
pip install --break-system-packages numpy shapely trimesh manifold3d mapbox_earcut matplotlib
cd <project>
python3 <script>.py        # schrijft de STL('s)
python3 render.py          # optioneel: previews
```

> Alle maten staan bovenin het Python-bestand van elk project en zijn bedoeld om na
> opmeten aan te passen — daarna één keer opnieuw draaien voor nieuwe STL's.
