# Boordcomputer-beugel (onzichtbare zwaluwstaart)

Platte, onzichtbare ophanging voor de boordcomputer in het vooronder. Totale opbouw
achter het apparaat: **5 mm**.

![doorsneden](doorsneden.png)

## Hoe het werkt

| Deel | STL | Wat |
|---|---|---|
| Muurplaat | [`muurplaat.stl`](muurplaat.stl) | Trapezium 67 × 86 × 5 mm, **smal boven, breed onder**. Zijkanten en bovenrand 45° ondergesneden (zwaluwstaart), onderrand 45° afgeschuind. 3 verzonken gaten voor 4 mm schroeven. |
| 2 rails | [`rails_2x.stl`](rails_2x.stl) | Links en rechts, elk 32 × 95 × 4,7 mm, met 2 verzonken M4-gaten in het **75 × 75 mm** patroon achterop de boordcomputer. Binnenkant = negatief van de muurplaat + 0,3 mm speling. Bovenaan een kopje dat over de bovenrand van de plaat grijpt. |

Ophangen: boordcomputer iets boven de muurplaat houden en de rails van boven over de
plaat naar beneden laten zakken.

- **Van de muur af:** kan niet — de 45°-zwaluwstaart aan beide zijkanten houdt hem vast.
- **Links/rechts en omlaag:** de plaat loopt 7° per kant taps (breder naar onder). De rails
  glijden er met hun wijde onderkant makkelijk overheen en klemmen zich na ca. 2,4 mm
  inzakken vast. Gewicht = klemkracht, en hij centreert zichzelf.
- **Reserve-aanslag:** het kopje bovenaan de rails komt 0,3 mm daarna op de bovenrand
  van de plaat. Die rand is ondergesneden, dus het kopje trekt de bovenkant ook naar de muur.
- Afnemen: recht omhoog tillen.

Waarom twee losse rails en geen hele plaat: met rails is de dikte gelijk aan die van de
muurplaat (5 mm), een hele plaat met kanaal komt op ±9 mm. De rails worden door de vier
schroefgaten exact gepositioneerd, je hoeft niets uit te lijnen.

## Schroeven

- **Rails aan boordcomputer:** 4× M4 verzonken kop (DIN 7991 / ISO 10642, kop Ø8). De rail
  is 4,7 mm dik: lengte = 4,7 + inschroefdiepte in het apparaat, dus meestal **M4×8 of M4×10**.
  Eerst checken hoe diep de gaten in de boordcomputer zijn, niet te lang nemen.
  De kop zakt volledig in de rail (verzinking aan de muurkant).
- **Muurplaat:** 3× 4 mm verzonken spaanplaat-/houtschroef (kop Ø8), lengte naar ondergrond
  (bv. 4×20 in hout/multiplex). Kop zakt volledig in de plaat, zodat de rails er vlak overheen glijden.
- Plaat **met de smalle kant naar boven** monteren, en waterpas (de rails volgen de plaat).

## Printadvies

- **PETG** (warm/vochtig vooronder) of PLA. Niet TPU: moet stijf zijn.
- 4 perimeters / 100% infill (kleine delen, dan is vol het sterkst), 0,2 mm laag.
- **Muurplaat:** muurkant (de smalste kant) op het bed. **Rails:** staan in de STL al goed:
  kant tegen de boordcomputer op het bed. Alle schuine vlakken zijn 45°: geen support nodig.
- Te strak? `SPELING` in `beugel.py` iets hoger (0,4). Te los: zakt alleen verder in,
  het kopje vangt hem op.

## Maten aanpassen

Alle maten staan bovenaan [`beugel.py`](beugel.py) (`HOH`, `DIK`, `TAPS`, `SPELING`, …).
```bash
python3 beugel.py    # STL's
python3 render.py    # doorsneden.png, detail_zwaluw.png, vooraanzicht.png, preview.png
```
