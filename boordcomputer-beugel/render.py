#!/usr/bin/env python3
"""Previews + doorsneden van de boordcomputer-beugel (gemonteerde stand)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
import beugel as b

plaat = b.muurplaat()
zak = b.ZAK                      # zo ver zakken de rails tot de taps klemt
rails = [b.rail(k).apply_translation([0, -zak, 0]) for k in (-1, 1)]
delen = [(plaat, "#4c8bd6"), (rails[0], "#e08a3c"), (rails[1], "#e08a3c")]


def snede(ax, origin, normal, as_idx, titel):
    for m, kleur in delen:
        s = m.section(plane_origin=origin, plane_normal=normal)
        if s is None:
            continue
        for p in s.discrete:
            ax.fill(p[:, as_idx[0]], p[:, as_idx[1]], color=kleur, alpha=.75,
                    ec="k", lw=.6)
    ax.set_aspect("equal"); ax.grid(alpha=.3); ax.set_title(titel, fontsize=9)


# --- doorsneden ---
fig, axs = plt.subplots(4, 1, figsize=(11, 8))
snede(axs[0], [0, 0, 0], [0, 1, 0], (0, 2), "Horizontale snede y=0 (X-Z): zwaluwstaart links/rechts, muur onder (Z=0)")
snede(axs[1], [0, b.HOH / 2 - zak, 0], [0, 1, 0], (0, 2),
      "Horizontale snede door bovenste railgaten: M4-verzinking aan muurkant")
snede(axs[2], [18, 0, 0], [1, 0, 0], (1, 2), "Verticale snede x=18 (Y-Z): geen aanslag meer, rails boven en onder open")
snede(axs[3], [0, 0, 0], [1, 0, 0], (1, 2), "Verticale snede x=0: verzonken muurschroeven (1 boven midden)")
for a in axs[2:]:
    a.set_xlabel("Y (omhoog)")
plt.tight_layout(); plt.savefig("doorsneden.png", dpi=110)

# detail zwaluwstaart rechts
fig, ax = plt.subplots(figsize=(7, 3.5))
snede(ax, [0, 0, 0], [0, 1, 0], (0, 2), "Detail rechterrand y=0 (rails ingezakt tot taps klemt)")
ax.set_xlim(18, 45); ax.set_ylim(-0.5, 5.5)
plt.tight_layout(); plt.savefig("detail_zwaluw.png", dpi=130)

# --- vooraanzicht (XY, vanaf boordcomputer gezien) ---
fig, ax = plt.subplots(figsize=(6, 6.5))
snede(ax, [0, 0, b.DIK - 0.2], [0, 0, 1], (0, 1), "Snede Z=4,8 (tegen boordcomputer)")
snede(ax, [0, 0, 0.5], [0, 0, 1], (0, 1), "")
for x in (-b.HOH / 2, b.HOH / 2):
    for y in (-b.HOH / 2, b.HOH / 2):
        ax.plot(x, y - zak, "k+", ms=10)
ax.set_title("Vooraanzicht: muurplaat (blauw) + rails (oranje); + = 75x75 gaten", fontsize=9)
plt.tight_layout(); plt.savefig("vooraanzicht.png", dpi=110)

# --- 3D preview ---
def teken(ax, m, kleur, dz=0.0):
    v = m.vertices + [0, 0, dz]
    ax.add_collection3d(Poly3DCollection(v[m.faces], facecolors=kleur, edgecolors=kleur, linewidths=0, alpha=1,
                                         shade=True, lightsource=matplotlib.colors.LightSource(45, 45)))

fig = plt.figure(figsize=(12, 6))
for i, (dz, t) in enumerate([(0, "Gemonteerd"), (14, "Uit elkaar (rails omhoog/van de muur af)")]):
    ax = fig.add_subplot(1, 2, i + 1, projection="3d")
    teken(ax, plaat, "#4c8bd6")
    for r in rails:
        teken(ax, r.copy().apply_translation([0, 25 if dz else 0, 0]), "#e08a3c", dz)
    ax.set_xlim(-50, 50); ax.set_ylim(-55, 75); ax.set_zlim(0, 30)
    ax.set_box_aspect((100, 130, 30)); ax.view_init(35, -60); ax.set_title(t)
plt.tight_layout(); plt.savefig("preview.png", dpi=100)
print("klaar")
