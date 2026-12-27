#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Boordcomputer-beugel -- onzichtbare zwaluwstaart-ophanging
==========================================================
Twee onderdelen:
  * MUURPLAAT  -- plat trapezium (smal boven, breed onder) dat met 3 verzonken
                  schroeven op de muur gaat. Zijkanten en bovenrand zijn 45 graden
                  ondergesneden (zwaluwstaart); onderrand 45 gr afgeschuind.
  * 2 RAILS    -- links en rechts, elk met 2 verzonken M4-schroeven in het
                  75 x 75 gatenpatroon achterop de boordcomputer. Hun binnenkant
                  is het negatief van de muurplaat (+ speling).

Ophangen: boordcomputer boven de muurplaat houden, rails over de bovenrand laten
vallen en naar beneden schuiven.
  - zwaluwstaart (45 gr)   -> kan niet van de muur af
  - taps (TAPS gr per kant) -> de rails komen met hun brede onderkant over de smalle
                               bovenkant; hoe verder omlaag, hoe strakker: klemt zich
                               vast naar onder en centreert links/rechts
  - GEEN harde aanslag (v2): lijnt het niet perfect uit, dan zakt het verder door
    en klemt het alsnog op de schuine randen. Rails zijn boven en onder open.
  - 10 gr < atan(mu) (PLA/PETG mu 0,2-0,3 -> 11-17 gr): zelfremmend, blijft zitten;
    losnemen met een flinke ruk/tik recht omhoog.
Muurplaat: eerst 1 schroef bovenin het midden (hangt dan vanzelf lood), daarna de
2 onderste voor de definitieve bevestiging.
Rails en muurplaat zijn even dik: totale opbouw = DIK (5 mm).

Coordinaten (gemonteerd): X horizontaal, Y omhoog, Z van de muur af.
Muur = Z=0, achterkant boordcomputer = Z=DIK. Midden gatenpatroon = (0,0).
Alle maten in mm.
"""
import math
import numpy as np
import trimesh

ENGINE = "manifold"

# ============================================================
#  PARAMETERS
# ============================================================
HOH       = 75.0    # gatenpatroon achterop boordcomputer (vierkant, h.o.h.)
DIK       = 5.0     # dikte muurplaat = dikte rails = totale opbouw
LAND      = 1.0     # recht stukje bovenaan de zwaluwstaart (geen messcherpe rand)
ZWALUW    = DIK - LAND   # 45 gr -> ondersnijding horizontaal = hoogte schuine deel
TAPS      = 10.0    # tapshoek per zijde (graden); 10 gr: ca 1,7 mm inzakken op 0,3 speling
SPELING   = 0.3     # speling per zijde (horizontaal gemeten)
TIP       = 1.0     # rail-lip: recht stukje bij de muur (geen messcherpe lip)
MUUR_GAP  = 0.3     # rails blijven zoveel van de muur af (wiebelen voorkomen)

# muurplaat (afmetingen op Z=DIK, de brede kant)
PLAAT_BOVEN = 40.0  # y bovenrand
PLAAT_ONDER = -46.0 # y onderrand
W_REF       = 32.4  # halve breedte op y = -HOH/2 (onderste railgat, breedste punt bij gat)

# rails
RAIL_BUITEN = 44.0  # x buitenkant rail
RAIL_BINNEN = 12.0  # x binnenkant ruw blok (alles binnen de plaatomtrek wordt weggesneden)
RAIL_BOVEN  = 48.0
RAIL_ONDER  = -47.0

# schroeven boordcomputer: M4 verzonken (DIN 7991 / ISO 10642, kop 8 mm)
M4_GAT    = 4.4
M4_KOP    = 8.6     # verzinking aan muurkant van de rail (90 gr)
# schroeven muur: 4 mm spaanplaat-/houtschroef verzonken, kop 8 mm
MUUR_GAT  = 4.5
MUUR_KOP  = 8.6
MUUR_SCHR = [(0.0, 30.0), (-14.0, -34.0), (14.0, -34.0)]  # 1 midden boven, 2 onder

QS = 64
# ============================================================
TAN = math.tan(math.radians(TAPS))
ZAK = SPELING / TAN        # zo ver zakken de rails tot de taps klemt
OPEN = 40.0                # uitsparing loopt onder de plaat ver door (rails onder open)


def halfbreedte(y):
    return W_REF - (y + HOH / 2.0) * TAN


def trap(o_zij, o_boven, o_onder):
    """Trapezium (muurplaat-omtrek op Z=DIK) met zijkanten o_zij horizontaal
    naar buiten, bovenrand o_boven omhoog en onderrand o_onder omlaag geschoven."""
    yt = PLAAT_BOVEN + o_boven
    yb = PLAAT_ONDER - o_onder
    wt = halfbreedte(yt) + o_zij
    wb = halfbreedte(yb) + o_zij
    return [(-wb, yb), (wb, yb), (wt, yt), (-wt, yt)]


def hull_lagen(lagen):
    pts = [(x, y, z) for z, poly in lagen for (x, y) in poly]
    return trimesh.convex.convex_hull(np.array(pts))


def frustum(r0, r1, z0, z1, x, y):
    a = np.linspace(0, 2 * np.pi, QS, endpoint=False)
    p0 = np.c_[x + r0 * np.cos(a), y + r0 * np.sin(a), np.full(QS, z0)]
    p1 = np.c_[x + r1 * np.cos(a), y + r1 * np.sin(a), np.full(QS, z1)]
    return trimesh.convex.convex_hull(np.vstack([p0, p1]))


def cyl(r, z0, z1, x, y):
    c = trimesh.creation.cylinder(radius=r, height=z1 - z0, sections=QS)
    c.apply_translation([x, y, (z0 + z1) / 2.0])
    return c


def verzonken(gat, kop, z_vlak, richting, x, y, z_ander):
    """Doorgaand gat + 90 gr verzinking met de brede kant op z_vlak.
    richting=+1: kop zit aan de bovenkant (z_vlak = hoogste z)."""
    diep = (kop - gat) / 2.0
    ver = 1.0  # verzinking iets buiten het vlak door laten lopen
    if richting > 0:
        k = frustum(gat / 2, kop / 2 + ver, z_vlak - diep, z_vlak + ver, x, y)
    else:
        k = frustum(kop / 2 + ver, gat / 2, z_vlak - ver, z_vlak + diep, x, y)
    return trimesh.boolean.union([k, cyl(gat / 2, min(z_vlak, z_ander) - 1,
                                         max(z_vlak, z_ander) + 1, x, y)],
                                 engine=ENGINE)


def muurplaat():
    s = -ZWALUW
    body = hull_lagen([(0.0, trap(s, s, s)),
                       (ZWALUW, trap(0, 0, 0)),
                       (DIK, trap(0, 0, 0))])
    gaten = [verzonken(MUUR_GAT, MUUR_KOP, DIK, +1, x, y, 0.0)
             for x, y in MUUR_SCHR]
    return trimesh.boolean.difference([body] + gaten, engine=ENGINE)


def uitsparing():
    """Negatief van de muurplaat + speling: dit gaat uit de rails."""
    c, g = SPELING, OPEN  # boven open: geen aanslag
    s = -ZWALUW
    lof = hull_lagen([(-1.0, trap(c + s, g + s, OPEN)),
                      (0.0, trap(c + s, g + s, OPEN)),
                      (ZWALUW, trap(c, g, OPEN)),
                      (DIK + 1, trap(c, g, OPEN))])
    # lip-tip afknotten: recht stuk van MUUR_GAP tot TIP boven de muur
    tip = hull_lagen([(-1.0, trap(c + s + TIP, g + s + TIP, OPEN)),
                      (TIP, trap(c + s + TIP, g + s + TIP, OPEN))])
    return trimesh.boolean.union([lof, tip], engine=ENGINE)


def rail(kant):
    x0, x1 = sorted([kant * RAIL_BINNEN, kant * RAIL_BUITEN])
    blok = trimesh.creation.box(extents=[x1 - x0, RAIL_BOVEN - RAIL_ONDER, DIK - MUUR_GAP])
    blok.apply_translation([(x0 + x1) / 2, (RAIL_BOVEN + RAIL_ONDER) / 2,
                            (DIK + MUUR_GAP) / 2])
    gaten = [verzonken(M4_GAT, M4_KOP, MUUR_GAP, -1, kant * HOH / 2, y, DIK)
             for y in (HOH / 2, -HOH / 2)]
    return trimesh.boolean.difference([blok, uitsparing()] + gaten, engine=ENGINE)


def printstand_rail(m):
    """Rail omdraaien: kant tegen de boordcomputer op het bed (180 gr om Y)."""
    m = m.copy()
    m.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [0, 1, 0]))
    m.apply_translation([0, 0, -m.bounds[0][2]])
    return m


if __name__ == "__main__":
    plaat = muurplaat()
    rl, rr = rail(-1), rail(+1)
    for n, m in [("muurplaat", plaat), ("rail_links", rl), ("rail_rechts", rr)]:
        assert m.is_watertight, n
    plaat.export("muurplaat.stl")
    rails = trimesh.util.concatenate([printstand_rail(rl).apply_translation([-6, 0, 0]),
                                      printstand_rail(rr).apply_translation([6, 0, 0])])
    rails.export("rails_2x.stl")
    print("muurplaat", plaat.extents.round(2), "vol %.1f cm3" % (plaat.volume / 1000))
    print("rails    ", rails.extents.round(2), "vol %.1f cm3" % (rails.volume / 1000))
    print("inzakken tot taps klemt: %.2f mm; per 0,1 mm extra speling %.2f mm verder" % (ZAK, 0.1 / TAN))
