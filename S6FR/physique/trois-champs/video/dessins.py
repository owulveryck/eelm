# -*- coding: utf-8 -*-
"""Dessins de base de la vidéo « trois champs », réutilisés par scenes.py."""
import math, os, re
import tex
from canvas import (C, W, H, INK, MUT, POS, NEG, ACC, SOFT, OR, PALE, BG,
                    ease, pingpong, clamp, seg)

CX = W / 2.0
FIL, FIL2 = "#8a6a42", "#b9a58c"          # le fil de cuivre, devant et derrière
FIGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")

def sous(c, s, y=186, size=38, col=INK):
    c.txt(CX, y, s, size=size, col=col)

def chip(c, x, y, s, size=28, col=INK, bold=False, pad=16):
    """étiquette sur fond blanc, lisible par-dessus un dessin"""
    w = len(s) * size * 0.56 + 2 * pad
    c.rect(x - w / 2.0, y - size * 0.86, w, size * 1.52, fill="#ffffff", rx=8, op=0.94)
    c.txt(x, y + size * 0.34, s, size=size, col=col, bold=bold)

_FIG = {}
def figure(c, nom, x, y, w, cadre=True, coupe=None, sans=()):
    """pose une figure du chapitre (../figures/<nom>.svg) dans l'image, largeur w ;
    coupe = hauteur du cadre, en unités de la figure ; sans = légendes à ôter"""
    if nom not in _FIG:
        s = open(os.path.join(FIGS, nom + ".svg"), encoding="utf-8").read()
        vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
        s = re.sub(r"<style>.*?</style>|<title>.*?</title>", "", s, flags=re.S)
        s = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]
        s = re.sub(r'''class=["']it\b[^"']*["']''', 'font-family="DejaVu Serif" font-style="italic"', s)
        for leg in sans:
            s = re.sub(r"<text(?:(?!</text>).)*%s.*?</text>" % re.escape(leg), "", s, flags=re.S)
        _FIG[nom] = (vb, s)
    vb, s = _FIG[nom]
    k = w / vb[2]
    h = (coupe or vb[3]) * k
    if cadre:
        c.rect(x - 14, y - 14, w + 28, h + 28, fill="#ffffff", col=PALE, sw=3, rx=12)
    c.el.append('<svg x="%.1f" y="%.1f" width="%.1f" height="%.1f" viewBox="0 0 %g %g" '
                'font-family="DejaVu Sans" font-size="13">%s</svg>'
                % (x, y, w, h, vb[2], coupe or vb[3], s))
    return h

def cote(c, x1, y1, x2, y2, s, dx=0, dy=0, col=MUT, size=28):
    """une cote : double flèche et sa valeur"""
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    c.arrow(mx, my, x1, y1, col=col, sw=3, head=16)
    c.arrow(mx, my, x2, y2, col=col, sw=3, head=16)
    c.txt(mx + dx, my + dy, s, size=size, col=col)

def entre(c, x, y, r=15, col=NEG, sw=3, op=None):
    """un vecteur qui entre dans la feuille"""
    k = r * 0.68
    c.circle(x, y, r, col=col, sw=sw, op=op, fill="#ffffff")
    c.line(x - k, y - k, x + k, y + k, col=col, sw=sw, op=op)
    c.line(x - k, y + k, x + k, y - k, col=col, sw=sw, op=op)

def sort(c, x, y, r=15, col=NEG, sw=3, op=None):
    """un vecteur qui sort de la feuille"""
    c.circle(x, y, r, col=col, sw=sw, op=op, fill="#ffffff")
    c.dot(x, y, r * 0.3, col=col, op=op)

def aiguille(c, x, y, ang, L=70, cadran=True):
    """boussole : ang = direction du pôle Nord de l'aiguille (0 = droite, 90 = haut)"""
    if cadran:
        c.circle(x, y, L * 1.28, col=SOFT, sw=4, fill="#ffffff")
    a = math.radians(ang)
    ux, uy = math.cos(a), -math.sin(a)
    px, py = -uy * L * 0.2, ux * L * 0.2
    for s, col in ((1, POS), (-1, MUT)):
        c.path("M%.1f %.1f L%.1f %.1f L%.1f %.1f Z"
               % (x + s * ux * L, y + s * uy * L, x + px, y + py, x - px, y - py),
               col=col, sw=1, fill=col)
    c.dot(x, y, 5, col="#ffffff")

def plaques_v(c, x, y, w, h, gauche=+1):
    """condensateur à plaques verticales, distantes de w ; gauche = signe à gauche"""
    for xx, s in ((x - 16, gauche), (x + w, -gauche)):
        col = POS if s > 0 else NEG
        c.rect(xx, y, 16, h, fill=col)
        for k in range(4):
            c.txt(xx + 8 + (-34 if xx < x else 34), y + h * (k + 0.5) / 4 + 12,
                  "+" if s > 0 else "–", size=36, col=col)

def champ_h(c, x, y, w, h, n=5, sens=+1, col=POS, op=None):
    for j in range(n):
        yy = y + h * (j + 0.5) / n
        a, b = (x + 14, x + w - 12) if sens > 0 else (x + w - 14, x + 12)
        c.arrow(a, yy, b, yy, col=col, sw=4, head=20, op=op)

def poly(c, pts, col, sw):
    c.path("M" + " L".join("%.1f %.1f" % p for p in pts), col=col, sw=sw)

def bobine(c, x0, x1, cy, R, n, monte=False, fleches=(), ob=0.32, sw=11, term=66, t=None):
    """solénoïde de n spires ; monte : le courant monte sur les brins de devant.
    t : fait défiler des grains de courant le long du fil"""
    N = 40
    P = []
    for k in range(n * N + 1):
        ph = -math.pi / 2 + 2 * math.pi * k / N
        x = x1 - (x1 - x0) * k / float(n * N)
        P.append((x + ob * R * math.cos(ph), cy - R * math.sin(ph), math.cos(ph)))
    def brins(devant):
        cur = []
        for a, b in zip(P, P[1:]):
            if ((a[2] + b[2]) > 0) == devant:
                cur = cur or [a[:2]]
                cur.append(b[:2])
            elif cur:
                yield cur
                cur = []
        if cur:
            yield cur
    for q in brins(False):
        poly(c, q, FIL2, sw)
    for i in (0, -1):
        c.line(P[i][0], P[i][1], P[i][0], P[i][1] + term, col=FIL, sw=sw)
    for q in brins(True):
        poly(c, q, "#ffffff", sw + 7)
        poly(c, q, FIL, sw)
    for a in fleches:
        i = int((a + 0.25) * N)
        x, y = P[i][0], P[i][1]
        s = -1 if monte else 1
        c.path("M%.1f %.1f L%.1f %.1f L%.1f %.1f Z"
               % (x, y + s * 24, x - 16, y - s * 10, x + 16, y - s * 10), col="#ffffff", sw=3, fill=OR)
    if t is not None:
        for k in range(n):
            f = ((k + (t if monte else 1 - t)) / n) % 1.0
            p = P[int(f * (len(P) - 1))]
            if p[2] > 0.1:
                c.dot(p[0], p[1], 7, col="#ffd9a8")
    return P[0], P[-1]

def tableau(c, x, y, lignes, cw, rh=70, size=30, hl=None):
    """tableau ; première colonne = en-têtes ; hl = indice de ligne en valeur"""
    n = len(lignes)
    if hl is not None and hl < n:
        c.rect(x, y + hl * rh, sum(cw), rh, fill="#fdf0e2")
    c.rect(x, y, cw[0], rh * n, fill=PALE)
    for i, L in enumerate(lignes):
        xx = x
        for j, s in enumerate(L):
            v = hl is not None and i == hl
            c.txt(xx + cw[j] / 2.0, y + (i + 0.5) * rh + 11, s, size=size if j else size - 3,
                  col=OR if (v and j) else INK, bold=(j == 0) or v)
            xx += cw[j]
    for i in range(n + 1):
        c.line(x, y + i * rh, x + sum(cw), y + i * rh, col=SOFT, sw=2, cap="butt")
    xx = x
    for j in range(len(cw) + 1):
        c.line(xx, y, xx, y + n * rh, col=SOFT, sw=2, cap="butt")
        if j < len(cw):
            xx += cw[j]

# ----------------------------------------------------------------- le cyclotron
def _spirale(r0, dr, n, fente):
    """demi-cercles successifs, raccordés dans la fente. Repère : x vers la droite,
    y vers le HAUT ; le proton part du centre vers la droite et tourne en sens antihoraire."""
    pts, y, s = [(-fente / 2.0, 0.0)], 0.0, 1
    r = r0
    y = -r0
    pts = [(-fente / 2.0, y)]
    for k in range(n):
        pts.append((s * fente / 2.0, y))
        yc = y + s * r                       # à droite on remonte, à gauche on redescend
        for i in range(1, 25):
            a = math.pi * i / 24.0
            pts.append((s * (fente / 2.0 + r * math.sin(a)), yc - s * r * math.cos(a)))
        y = yc + s * r
        s, r = -s, r + dr
    pts.append((s * fente / 2.0, y))
    return pts

def cyclotron(c, cx, cy, R=330, t=0.0, n=7, labels=True, champs=True, fente=46, spirale=True,
              u=None):
    """les deux boîtes, la fente, la spirale ; t fait avancer le proton"""
    f, sens = fente / 2.0, 1
    for s in (1, -1):
        c.path("M%.1f %.1f A%.1f %.1f 0 0 %d %.1f %.1f Z"
               % (cx + s * f, cy - R, R, R, 1 if s > 0 else 0, cx + s * f, cy + R),
               col=SOFT, sw=4, fill="#e9eefb")
    c.rect(cx - f, cy - R, fente, 2 * R, fill="#fbe6e2")
    if champs:
        for s in (1, -1):
            for ix in range(4):
                for iy in range(-3, 4):
                    x, y = f + 42 + ix * 78, iy * 84
                    if math.hypot(x - f, y) < R - 26:
                        entre(c, cx + s * x, cy + y, r=11, sw=2, op=0.4)
    if spirale:
        r0 = R * 0.16
        pts = _spirale(r0, (R * 0.94 - r0) / (n * 1.0), n, fente)
        pts = [(cx + x, cy - y) for x, y in pts]
        poly(c, pts, OR, 4)
        k = int((t if u is None else u) * (len(pts) - 1))
        c.charge(pts[k][0], pts[k][1], +1, r=19)
        sens = 1 if int(round((k - 0.5) / 25.0)) % 2 == 0 else -1   # sens de E au passage
    if labels:
        c.txt(cx - R * 0.62, cy - R - 26, "boîte : champ magnétique", size=25, col=NEG)
        c.txt(cx + R * 0.62, cy - R - 26, "boîte : champ magnétique", size=25, col=NEG)
        c.txt(cx, cy + R + 44, "fente : champ électrique", size=27, col=POS)
    return sens
