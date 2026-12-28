# -*- coding: utf-8 -*-
"""Les plans de la vidéo « trois champs ».
Les dessins de base sont dans dessins.py ; le texte lu est dans script.py."""
import math
import canvas, tex
import script
from canvas import (C, W, H, INK, MUT, POS, NEG, ACC, SOFT, OR, PALE, BG,
                    ease, pingpong, clamp, seg)
from dessins import (sous, chip, figure, cote, entre, sort, aiguille, plaques_v, champ_h,
                     bobine, tableau, cyclotron, poly)

canvas.CHAPITRE = "Trois champs : gravitationnel, électrique, magnétique"
CX = W / 2.0
FILC = "#8a6a42"                           # le fil de cuivre
RANG = {sid: i + 1 for i, (sid, _, _) in enumerate(script.SCENES)}
TITRE = {sid: ti for sid, ti, _ in script.SCENES}
NSC = len(script.SCENES)

def head(c, sid):
    canvas.head(c, TITRE[sid], RANG[sid], NSC)

def duo(c, y, a, b, size=35, col=INK, dx=330):
    """deux libellés côte à côte (les espaces multiples sont réduits par le rendu)"""
    c.txt(CX - dx, y, a, size=size, col=col, bold=True)
    c.txt(CX + dx, y, b, size=size, col=col, bold=True)

def exemple(c, sid, enonce, lignes, upto, resultat=None, comm=None, fig=None, t=0.0, pas=104):
    """Mise en page d'un exemple : situation à gauche (x 140..840, y 320..940), calcul à droite."""
    head(c, sid)
    c.card(180, 150, 1560, 124, col=PALE)
    for i, l in enumerate(enonce[:2]):
        c.txt(CX, 200 + i * 46, l, size=30)
    if fig:
        fig(c, upto, t)
    y = 390
    for i, l in enumerate(lignes[:max(0, upto)]):
        der = i == upto - 1
        tex.put(c, l, 1310, y, pt=39 if der else 35, col=INK if der else MUT, maxw=820)
        y += pas
    if resultat and upto > len(lignes):
        c.card(910, 800, 800, 116, col=OR)
        tex.put(c, resultat, 1310, 858, pt=45, maxw=740)
    if comm and upto > len(lignes) + 1:
        c.txt(CX, 1010, comm, size=31, col=ACC)

# ------------------------------------------------------------------ 1. titre
def s_titre(c, pi, t):
    c.txt(CX, 250, "Trois champs", size=124, bold=True)
    c.rect(CX - 300, 290, 600, 5, fill=OR)
    c.txt(CX, 352, "gravitationnel  ·  électrique  ·  magnétique", size=40)
    c.txt(CX, 408, "Olivier Wulveryck · Creative Commons", size=30, col=MUT)
    if pi == 0:                                    # le proton vers l'œil
        y = 720
        for k in range(5):
            u = (t + k / 5.0) % 1.0
            x = 260 + 1010 * u
            c.line(x - 90, y, x - 22, y, col=SOFT, sw=3)
            c.charge(x, y, +1, r=17)
        c.circle(1400, y, 170, col=INK, sw=5, fill="#ffffff")
        c.path("M1247 %d Q1196 %d 1247 %d" % (y - 74, y, y + 74), col=INK, sw=5, fill="#ffffff")
        c.path("M1262 %d L1262 %d" % (y - 60, y + 60), col=ACC, sw=9)
        c.dot(1505, y, 34, col=POS, op=0.85)
        c.txt(1505, y + 224, "tumeur au fond de l’œil", size=29, col=POS)
        c.txt(560, y - 74, "protons : plus de 100 000 km/s", size=32)
    else:
        cyclotron(c, CX, 750, R=235, t=t, n=6, labels=False)
        if pi >= 2:
            c.txt(400, 710, "accélérer,", size=42, col=POS, bold=True)
            c.txt(400, 768, "faire tourner…", size=42, col=NEG, bold=True)
            c.txt(1520, 740, "sans toucher ?", size=42, col=OR, bold=True)

# ------------------------------------------------------------------ 2. le fil directeur
def s_enigme(c, pi, t):
    head(c, "enigme")
    if pi < 4:
        sous(c, "Le cyclotron, vu de dessus")
        cyclotron(c, 640, 640, R=320, t=t, labels=pi >= 1, champs=pi >= 1, spirale=pi >= 2)
        L = [(1, "champ électrique : il pousse", POS), (1, "champ magnétique : il fait tourner", NEG),
             (2, "à chaque passage : plus vite,", OR), (2, "et un cercle plus grand", OR),
             (3, "champ de gravitation : le poids.", ACC), (3, "Est-il important ici ?", ACC)]
        for i, (k, s, col) in enumerate(L):
            if pi >= k:
                y = 420 + i * 64 + (i // 2) * 40
                if i % 2 == 0 or k == 1:
                    c.dot(1090, y - 11, 9, col=col)
                c.txt(1120, y, s, size=34, col=col, anchor="start")
        return
    sous(c, "Trois champs, et un exemple chiffré à chaque étape")
    for i, (n, sy, q, col) in enumerate([("gravitationnel", r"\vec{g}", "la Lune, le pendule", ACC),
                                    ("électrique", r"\vec{E}", "les ions, le condensateur", POS),
                                    ("magnétique", r"\vec{B}", "le fil, le solénoïde", NEG)]):
        x = 150 + i * 560
        c.card(x, 320, 500, 480, col=col, sw=4)
        c.txt(x + 250, 400, n, size=42, col=col, bold=True)
        tex.put(c, sy, x + 250, 550, pt=120, col=col)
        c.txt(x + 250, 730, q, size=32, col=MUT)
    c.txt(CX, 910, "puis les trois ensemble : le proton du cyclotron", size=38, col=OR, bold=True)

# ------------------------------------------------------------------ 3. une seule idée
def s_idee(c, pi, t):
    head(c, "idee")
    sous(c, "Un champ : une flèche en chaque point de l’espace")
    if pi == 0:
        for i in range(9):
            for j in range(5):
                x, y = 380 + i * 145, 330 + j * 140
                a = 0.5 * math.sin(i * 0.5 + j * 0.4)
                L = 78 + 26 * math.cos(i * 0.6 - j * 0.5)
                c.dot(x, y, 6, col=MUT)
                c.arrow(x, y, x + L * math.cos(a), y - L * math.sin(a), col=NEG, sw=5, head=20)
        return
    D = [("une masse", r"\vec{g}", "une autre masse", "subit une force", ACC),
         ("une charge", r"\vec{E}", "une autre charge", "subit une force", POS),
         ("un aimant, un courant", r"\vec{B}", "une aiguille aimantée", "s’oriente", NEG)]
    for i, (s, v, u1, u2, col) in enumerate(D):
        if pi < i + 1:
            continue
        y = 330 + i * 170
        c.card(130, y - 60, 480, 120, col=col)
        c.txt(370, y + 12, s, size=34)
        c.arrow(630, y, 770, y, col=MUT, sw=5)
        c.txt(700, y - 22, "crée", size=26, col=MUT)
        c.card(790, y - 60, 220, 120, col=col, sw=4)
        tex.put(c, v, 900, y, pt=62, col=col)
        c.arrow(1030, y, 1170, y, col=MUT, sw=5)
        c.txt(1100, y - 22, "agit sur", size=26, col=MUT)
        c.card(1190, y - 60, 600, 120, col=PALE)
        c.txt(1490, y - 4, u1, size=33)
        c.txt(1490, y + 38, u2, size=28, col=MUT)
    if pi >= 4:
        c.card(330, 810, 1260, 200, col=OR)
        c.txt(CX, 862, "« Caractéristiques du champ ? »  Toujours trois lignes :", size=32, col=MUT)
        for i, s in enumerate(["direction", "sens", "valeur"]):
            c.txt(560 + i * 400, 950, "%d. %s" % (i + 1, s), size=46, col=OR, bold=True)

# ------------------------------------------------------------------ 4. gravitation
def s_gravite(c, pi, t):
    head(c, "gravite")
    if pi <= 2:
        sous(c, "Deux masses s’attirent toujours")
        xa, xb, y = 560, 1330, 420
        c.circle(xa, y, 105, col=ACC, sw=5, fill="#e6f2ec")
        c.circle(xb, y, 52, col=ACC, sw=5, fill="#e6f2ec")
        tex.put(c, r"m_1", xa, y + 62, pt=38); tex.put(c, r"m_2", xb, y + 30, pt=30)
        c.dot(xa, y, 6); c.dot(xb, y, 6)
        d = 150 + 14 * math.sin(2 * math.pi * t)
        c.arrow(xa + 112, y, xa + 112 + d, y, col=POS, sw=8, head=26)
        c.arrow(xb - 60, y, xb - 60 - d, y, col=POS, sw=8, head=26)
        tex.put(c, r"\vec{F}", xa + 190, y - 52, pt=38, col=POS)
        tex.put(c, r"\vec{F}", xb - 140, y - 52, pt=38, col=POS)
        c.line(xa, y + 118, xa, y + 170, col=SOFT, sw=2, dash="6 8")
        c.line(xb, y + 62, xb, y + 170, col=SOFT, sw=2, dash="6 8")
        cote(c, xa, y + 160, xb, y + 160, "d, de centre à centre", dy=44)
        if pi >= 1:
            c.card(560, 690, 800, 170, col=OR)
            tex.put(c, r"F = G\,\frac{m_1 \, m_2}{d^{2}}", CX, 775, pt=62)
        if pi >= 2:
            tex.put(c, r"G = 6{,}67 \times 10^{-11}\ \mathrm{N\,m^{2}\,kg^{-2}}", CX, 930, pt=42, col=ACC)
            c.txt(CX, 1010, "minuscule : il faut une masse énorme pour que cela se sente", size=31, col=MUT)
        return
    sous(c, "Le poids est cette même force")
    cx, cy, R = 450, 1010, 430                    # la planète
    c.path("M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f Z" % (cx - R, cy, R, R, cx + R, cy),
           col=ACC, sw=5, fill="#e6f2ec")
    c.dot(cx, cy - 14, 8)
    c.rect(cx - 34, cy - R - 68, 68, 66, fill="#ffffff", col=INK, sw=4)
    c.txt(cx, cy - R - 22, "m", size=32, it=True)
    c.arrow(cx, cy - R + 6, cx, cy - R + 150, col=POS, sw=8, head=26)
    tex.put(c, r"\vec{P}", cx + 48, cy - R + 90, pt=40, col=POS)
    c.line(cx, cy - 14, cx + 300, cy - 322, col=INK, sw=3)
    c.txt(cx + 180, cy - 130, "R", size=36, it=True, anchor="start")
    c.txt(cx - 120, cy - 60, "masse M", size=32, col=ACC)
    X = 1340
    tex.put(c, r"P = m\,g", X, 330, pt=54, col=POS)
    if pi >= 4:
        tex.put(c, r"m\,g = G\,\frac{M\,m}{R^{2}}", X, 480, pt=50, col=MUT)
        c.txt(X, 580, "la masse m se simplifie", size=28, col=MUT)
        c.card(X - 330, 620, 660, 170, col=OR)
        tex.put(c, r"g = G\,\frac{M}{R^{2}}", X, 705, pt=62)
    if pi >= 5:
        c.txt(X, 868, "g ne dépend que de la planète", size=32, col=ACC)
        tex.put(c, r"d = 2R \;\Rightarrow\; g \div 2^{2} = g \div 4", X, 940, pt=42, col=ACC)

# ------------------------------------------------------------------ 5. exemple 1
def fig_lune(c, upto, t):
    cx, cy, R = 480, 660, 190
    c.circle(cx, cy, R, col=MUT, sw=5, fill="#ececf0")
    for x, y, r in ((-90, -70, 34), (70, -110, 22), (90, 60, 40), (-50, 90, 26), (-120, 30, 16)):
        c.circle(cx + x, cy + y, r, col=SOFT, sw=3, fill="#dcdce2")
    c.dot(cx, cy, 8); c.line(cx, cy, cx + R, cy, col=INK, sw=4)
    chip(c, cx + 95, cy - 30, "R = 1737 km", size=25)
    for k in range(8):                              # le champ g pointe vers le centre
        a = 2 * math.pi * k / 8 + 0.4
        r1 = R + 100 - 14 * math.sin(2 * math.pi * t)
        c.arrow(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + (r1 - 76) * math.cos(a),
                cy + (r1 - 76) * math.sin(a), col=ACC, sw=5, head=18)
    c.txt(cx, 372, "g = 1,62 N/kg au sol", size=30, col=ACC)

def s_ex1(c, pi, t):
    exemple(c, "ex1", ["Sur la Lune, g = 1,62 N/kg. Le rayon de la Lune est de 1737 km.",
                       "Quelle est sa masse ?"],
            [r"g = G\,\frac{M}{R^{2}}", r"M = \frac{g\,R^{2}}{G}",
             r"M = \frac{1{,}62 \times (1{,}737 \times 10^{6})^{2}}{6{,}67 \times 10^{-11}}"],
            pi - 1, r"M = 7{,}3 \times 10^{22}\ \mathrm{kg}",
            "même méthode pour la Terre : on mesure g, on en déduit la masse", fig_lune, t, pas=130)

# ------------------------------------------------------------------ 6. pendule
def pendule(c, x, y, L, t, amp=0.32, lab=True, bat=1.0):
    a = amp * math.cos(2 * math.pi * t * bat)
    c.rect(x - 130, y - 16, 260, 16, fill=MUT)
    c.line(x, y, x, y + L + 60, col=SOFT, sw=2, dash="8 10")
    c.path("M%.1f %.1f A%d %d 0 0 0 %.1f %.1f" % (x - L * math.sin(amp), y + L * math.cos(amp), L, L,
           x + L * math.sin(amp), y + L * math.cos(amp)), col=SOFT, sw=2, dash="8 10")
    bx, by = x + L * math.sin(a), y + L * math.cos(a)
    c.line(x, y, bx, by, col=INK, sw=4)
    c.dot(bx, by, 32, col=ACC)
    if lab:
        c.txt(x + (bx - x) * 0.5 + 30, y + (by - y) * 0.5, "l", size=42, it=True, anchor="start")

def s_pendule(c, pi, t):
    head(c, "pendule")
    sous(c, "Une ficelle, une bille, un chronomètre")
    pendule(c, 480, 280, 520, t)
    if pi >= 1:
        c.txt(480, 960, "un aller-retour complet = une période T", size=31, col=ACC)
    X = 1330
    if pi >= 2:
        c.card(X - 380, 260, 760, 190, col=OR)
        tex.put(c, r"T = 2\pi\sqrt{\frac{l}{g}}", X, 355, pt=60)
        c.txt(X, 500, "T en secondes · l en mètres · petites oscillations", size=28, col=MUT)
    if pi >= 3:
        c.txt(X, 580, "la masse n’y figure pas", size=34, col=ACC, bold=True)
    if pi >= 4:
        tex.put(c, r"T^{2} = 4\pi^{2}\,\frac{l}{g}", X, 690, pt=46, col=MUT)
        c.card(X - 380, 780, 760, 180, col=OR)
        tex.put(c, r"g = \frac{4\pi^{2}\,l}{T^{2}}", X, 870, pt=58)

# ------------------------------------------------------------------ 7. exemple 2
def s_ex2(c, pi, t):
    exemple(c, "ex2", ["Un pendule mesure l = 50 cm. On mesure cinq fois sa période.",
                       "Quelle valeur de g obtient-on ?"], [], 0)
    pendule(c, 420, 350, 440, t, lab=False)
    c.txt(420, 900, "l = 50 cm", size=30)
    X = 1240
    if pi >= 1:
        tableau(c, X - 480, 320, [["mesure", "1", "2", "3", "4", "5"],
                                  ["T (s)", "1,42", "1,41", "1,43", "1,42", "1,41"]],
                [160] * 6, rh=64, size=30)
    if pi >= 2:
        tex.put(c, r"T_{\mathrm{moy}} = \frac{7{,}09}{5} = 1{,}418\ \mathrm{s}", X, 530, pt=42)
    if pi >= 3:
        tex.put(c, r"g = \frac{4\pi^{2}\,l}{T^{2}} = \frac{4\pi^{2} \times 0{,}50}{(1{,}418)^{2}}",
                X, 665, pt=42)
    if pi >= 4:
        c.card(X - 380, 760, 760, 116, col=OR)
        tex.put(c, r"g = 9{,}82\ \mathrm{m\,s^{-2}}", X, 818, pt=48)
    if pi >= 5:
        c.txt(CX, 1000, "valeur attendue : 9,8 m/s² — la mesure est bonne", size=34, col=ACC)

# ------------------------------------------------------------------ 8. Coulomb et E
def rayons(c, x, y, s, t, n=12, r0=66, r1=250):
    for k in range(n):
        a = 2 * math.pi * k / n
        col = POS if s > 0 else NEG
        p, q = (r0, r1) if s > 0 else (r1, r0 - 6)
        c.arrow(x + p * math.cos(a), y + p * math.sin(a), x + q * math.cos(a), y + q * math.sin(a),
                col=col, sw=4, head=20)
        u = r0 + (r1 - r0) * (t if s > 0 else 1 - t)
        c.dot(x + u * math.cos(a), y + u * math.sin(a), 7, col=OR)
    c.charge(x, y, s, r=48)

def s_coulomb(c, pi, t):
    head(c, "coulomb")
    if pi <= 3:
        sous(c, "La loi de Coulomb")
        def paire(x, y, s1, s2, txt, col):
            c.charge(x - 190, y, s1, r=42); c.charge(x + 190, y, s2, r=42)
            d = 82 + 10 * math.sin(2 * math.pi * t)
            s = 1 if s1 * s2 < 0 else -1
            c.arrow(x - 190 + s * 52, y, x - 190 + s * (52 + d), y, col=ACC, sw=7, head=24)
            c.arrow(x + 190 - s * 52, y, x + 190 - s * (52 + d), y, col=ACC, sw=7, head=24)
            if txt:
                c.txt(x, y + 100, txt, size=31, col=col)
        if pi < 3:
            paire(CX, 340, 1, -1, None, INK)
        else:
            paire(520, 340, 1, -1, "signes opposés : elles s’attirent", ACC)
            paire(1400, 340, 1, 1, "même signe : elles se repoussent", ACC)
        if pi >= 1:
            c.card(560, 510, 800, 180, col=OR)
            tex.put(c, r"F = k\,\frac{\lvert q_1 \rvert\,\lvert q_2 \rvert}{r^{2}}", CX, 600, pt=60)
        if pi >= 2:
            tex.put(c, r"k = \frac{1}{4\pi\varepsilon_0} \approx 9{,}0 \times 10^{9}\ \mathrm{N\,m^{2}\,C^{-2}}",
                    CX, 790, pt=44, col=MUT)
        if pi >= 3:
            c.txt(CX, 930, "Newton : toujours attractive     ·     Coulomb : attractive ou répulsive",
                  size=33)
        return
    sous(c, "Le champ électrique : la force par unité de charge")
    if pi == 4 or pi == 6:
        c.card(250, 330, 640, 200, col=PALE); c.card(1030, 330, 640, 200, col=OR)
        tex.put(c, r"E = \frac{F}{\lvert q \rvert}", 570, 430, pt=58)
        tex.put(c, r"\vec{F} = q\,\vec{E}", 1350, 430, pt=62)
        for x, s in ((570, 1), (1350, -1)):
            for j in range(4):
                c.arrow(x - 280, 640 + j * 80, x + 280, 640 + j * 80, col=SOFT, sw=3, head=16)
            c.charge(x, 760, s, r=40)
            c.arrow(x + s * 52, 760, x + s * 200, 760, col=ACC, sw=9, head=28)
            c.txt(x, 960, "charge + : même sens que E" if s > 0 else "charge – : sens opposé à E",
                  size=32, col=POS if s > 0 else NEG)
        if pi == 6:
            c.txt(CX, 1024, "détails : chapitre « Champ électrique »", size=28, col=MUT)
        return
    rayons(c, 540, 580, +1, t); rayons(c, 1380, 580, -1, t)
    c.txt(540, 900, "radial et centrifuge", size=40, col=POS, bold=True)
    c.txt(1380, 900, "radial et centripète", size=40, col=NEG, bold=True)
    c.txt(540, 952, "charge positive", size=30, col=MUT); c.txt(1380, 952, "charge négative", size=30, col=MUT)

# ------------------------------------------------------------------ 9. exemple 3
def ion(c, x, y, r, s, nom):
    col = POS if s > 0 else NEG
    c.circle(x, y, r, col=col, sw=4, fill="#fbe6e2" if s > 0 else "#e3eafc")
    tex.put(c, nom, x, y - r * 0.5, pt=36, col=col)
    c.dot(x, y, 6)

def fig_sel(c, upto, t):
    xa, xb, y = 330, 700, 580
    ion(c, xa, y, 130, 1, r"\mathrm{Na^{+}}"); ion(c, xb, y, 226, -1, r"\mathrm{Cl^{-}}")
    c.line(xa, y, xa, y + 280, col=SOFT, sw=2, dash="6 8"); c.line(xb, y, xb, y + 280, col=SOFT, sw=2, dash="6 8")
    cote(c, xa, y + 270, xb, y + 270, "282 pm", dy=44)
    if upto >= 4:
        d = 118 + 8 * math.sin(2 * math.pi * t)
        c.arrow(xa, y, xa + d, y, col=ACC, sw=8, head=26); c.arrow(xb, y, xb - d, y, col=ACC, sw=8, head=26)

def s_ex3(c, pi, t):
    if pi <= 5:
        exemple(c, "ex3", ["Dans le sel, un ion Na⁺ (+e) et un ion Cl⁻ (−e) sont distants de 282 pm.",
                           "Quelle force s’exerce entre eux ? Quel champ le sodium crée-t-il sur le chlore ?"],
                [r"F = k\,\frac{e^{2}}{r^{2}}", r"r = 282 \times 10^{-12} = 2{,}82 \times 10^{-10}\ \mathrm{m}",
                 r"F = \frac{9{,}0 \times 10^{9} \times (1{,}60 \times 10^{-19})^{2}}{(2{,}82 \times 10^{-10})^{2}}"],
                {0: 0, 1: 0, 2: 1, 3: 3, 4: 4, 5: 4}[pi], None, None, fig_sel, t, pas=112)
        if pi >= 4:
            tex.put(c, r"F = 2{,}9 \times 10^{-9}\ \mathrm{N}", 1310, 730, pt=46, col=OR)
        if pi == 4:
            c.txt(1310, 800, "signes opposés : attractive", size=30, col=ACC)
        if pi >= 5:
            c.card(910, 800, 800, 150, col=OR)
            tex.put(c, r"E = \frac{F}{e} = 1{,}8 \times 10^{10}\ \mathrm{V\,m^{-1}}", 1310, 875, pt=44, maxw=740)
        return
    head(c, "ex3")
    sous(c, "Le sodium entre deux ions chlorure identiques")
    y = 500
    ion(c, 400, y, 190, -1, r"\mathrm{Cl^{-}}"); ion(c, 1520, y, 190, -1, r"\mathrm{Cl^{-}}")
    ion(c, CX, y, 110, 1, r"\mathrm{Na^{+}}")
    d = 210 * (0.6 + 0.4 * seg(t, 0.0, 0.4))
    c.arrow(CX, y, CX - d, y, col=OR, sw=8, head=26); c.arrow(CX, y, CX + d, y, col=OR, sw=8, head=26)
    tex.put(c, r"\vec{E}_1", CX - 180, y - 56, pt=40, col=OR); tex.put(c, r"\vec{E}_2", CX + 180, y - 56, pt=40, col=OR)
    c.txt(CX, 770, "même distance, même charge : même valeur, sens opposés", size=33, col=MUT)
    c.card(560, 830, 800, 140, col=OR)
    tex.put(c, r"\vec{E}_1 + \vec{E}_2 = \vec{0}", CX, 900, pt=56)

# ------------------------------------------------------------------ 10. comparaison
def s_compare(c, pi, t):
    head(c, "compare")
    if pi == 4:
        sous(c, "À grande échelle, c’est l’inverse")
        a = 2 * math.pi * t
        c.circle(CX, 580, 110, col=ACC, sw=5, fill="#e6f2ec"); c.txt(CX, 592, "Terre", size=32, col=ACC)
        c.ell(CX, 580, 520, 210)
        x, y = CX + 520 * math.cos(a), 580 - 210 * math.sin(a)
        c.circle(x, y, 36, col=MUT, sw=4, fill="#ececf0")
        c.txt(CX, 890, "la matière est neutre : les charges se compensent", size=36)
        c.txt(CX, 950, "il ne reste que les masses", size=36, col=ACC, bold=True)
        return
    sous(c, "Entre Na⁺ et Cl⁻ : deux forces, une échelle en puissances de dix")
    x0, x1, y = 250, 1670, 560
    X = lambda p: x0 + (x1 - x0) * (p + 45) / 40.0
    c.arrow(x0 - 30, y, x1 + 60, y, col=INK, sw=4)
    for p in range(-45, -4, 5):
        c.line(X(p), y - 12, X(p), y + 12, col=INK, sw=3)
        tex.put(c, r"10^{%d}" % p, X(p), y + 48, pt=30, col=MUT)
    c.txt(x1 + 50, y - 30, "F (N)", size=28, col=MUT)
    xe = X(math.log10(2.9e-9)); c.dot(xe, y, 15, col=POS)
    c.line(xe, y - 20, xe, y - 110, col=POS, sw=4)
    c.txt(xe, y - 178, "force électrique", size=32, col=POS); tex.put(c, r"2{,}9 \times 10^{-9}\ \mathrm{N}", xe, y - 142, pt=32, col=POS)
    if pi >= 1:
        xg = X(math.log10(1.9e-42)); c.dot(xg, y, 15, col=ACC)
        c.line(xg, y - 20, xg, y - 110, col=ACC, sw=4)
        c.txt(xg + 20, y - 178, "force de gravitation", size=32, col=ACC); tex.put(c, r"1{,}9 \times 10^{-42}\ \mathrm{N}", xg + 20, y - 142, pt=32, col=ACC)
    if pi >= 2:
        cote(c, X(math.log10(1.9e-42)), y + 110, xe, y + 110, "", col=OR)
        c.card(460, 720, 1000, 160, col=OR)
        tex.put(c, r"\frac{F_{e}}{F_{g}} = \frac{2{,}9 \times 10^{-9}}{1{,}9 \times 10^{-42}} \approx 1{,}5 \times 10^{33}",
                CX, 800, pt=44)
    if pi >= 3:
        c.txt(CX, 970, "à l’échelle des atomes, la gravitation est négligeable", size=36, col=ACC, bold=True)

# ------------------------------------------------------------------ 11. condensateur
def s_condo(c, pi, t):
    head(c, "condo")
    sous(c, "Deux plaques, un champ uniforme")
    x, y, w, h = 300, 300, 560, 400
    plaques_v(c, x, y, w, h)
    if pi >= 1:                                         # le circuit
        c.path("M%d %d L%d %d L%d %d L%d %d" % (x - 16, y + h / 2, x - 130, y + h / 2, x - 130, 880, x + w / 2 - 50, 880), col=INK, sw=4)
        c.path("M%d %d L%d %d L%d %d L%d %d" % (x + w + 16, y + h / 2, x + w + 130, y + h / 2, x + w + 130, 880, x + w / 2 + 50, 880), col=INK, sw=4)
        c.circle(x + w / 2, 880, 50, col=INK, sw=4, fill="#ffffff"); c.txt(x + w / 2, 892, "G", size=34)
        c.txt(x + w / 2 - 82, 862, "+", size=36, col=POS); c.txt(x + w / 2 + 82, 862, "–", size=36, col=NEG)
    if pi >= 2:
        champ_h(c, x, y + 10, w, h - 70, n=4)
        for j in range(4):
            c.dot(x + 20 + (w - 60) * ((t + j * 0.27) % 1), y + 10 + (h - 70) * (j + 0.5) / 4, 7, col=OR)
        tex.put(c, r"\vec{E}", x + w / 2, y - 34, pt=42, col=POS)
    if pi >= 1:
        c.rect(x + 20, y + h - 62, w - 40, 46, fill="#fdf6e8")
        c.txt(x + w / 2, y + h - 28, "l’isolant : le diélectrique", size=27, col=ACC)
    if pi >= 3:
        cote(c, x, y + h + 46, x + w, y + h + 46, "d", dy=46, size=34)
    X = 1400
    if pi >= 2:
        for i, (a, b) in enumerate([("direction", "perpendiculaire aux plaques"), ("sens", "du + vers le –")] + ([("valeur", "")] if pi >= 3 else [])):
            c.txt(X - 330, 330 + i * 72, a, size=33, col=OR, bold=True, anchor="start")
            c.txt(X - 110, 330 + i * 72, b, size=31, anchor="start")
    if pi >= 3:
        tex.put(c, r"E = \frac{U}{d}\quad (\mathrm{V\,m^{-1}})", X - 110, 474, pt=40, anchor="ml")
    if pi >= 4:
        c.card(X - 330, 580, 660, 170, col=OR)
        tex.put(c, r"\vec{E} = \frac{U}{d}\,\vec{i}", X, 665, pt=60)
        c.arrow(x + 14, y - 34, x + 110, y - 34, col=INK, sw=6)
        tex.put(c, r"\vec{i}", x + 60, y - 74, pt=34)
    if pi >= 5:
        c.txt(X, 840, "pas de x dans la formule :", size=33, col=ACC, bold=True)
        c.txt(X, 890, "le champ est le même partout", size=33, col=ACC, bold=True)

# ------------------------------------------------------------------ 12. charge
def s_charge(c, pi, t):
    head(c, "charge")
    if pi <= 3:
        sous(c, "La tension du condensateur pendant la charge")
        x, y, w, h = 200, 280, 860, 540
        if pi >= 1:
            c.rect(x, y, w * 0.68, h, fill="#fdeedd"); c.rect(x + w * 0.68, y, w * 0.32, h, fill="#e2f0e9")
            c.txt(x + w * 0.34, y + 46, "régime transitoire", size=31, col=OR, bold=True)
            c.txt(x + w * 0.84, y + 46, "permanent", size=31, col=ACC, bold=True)
        c.arrow(x, y + h, x, y - 40, col=INK, sw=4); c.arrow(x, y + h, x + w + 60, y + h, col=INK, sw=4)
        c.txt(x - 34, y - 16, "u", size=36, it=True); c.txt(x + w + 56, y + h + 44, "t", size=36, it=True)
        c.line(x, y + 80, x + w, y + 80, col=SOFT, sw=3, dash="10 10"); c.txt(x - 36, y + 92, "U", size=36, it=True)
        f = lambda v, tau: y + h - (h - 80) * (1 - math.exp(-v / tau))
        N = 100
        poly(c, [(x + w * k / N, f(k / N, 0.136)) for k in range(N + 1)], POS, 6)
        c.dot(x + w * t, f(t, 0.136), 14, col=POS)
        if pi >= 2:
            c.path("M" + " L".join("%.1f %.1f" % (x + w * k / N, f(k / N, 0.36)) for k in range(N + 1)), col=MUT, sw=5, dash="14 12")
            chip(c, x + w * 0.56, y + h - 170, "R ou C plus grand : plus lent", size=27, col=MUT)
        X = 1480
        if pi >= 2:
            c.txt(X, 340, "la durée dépend de R et de C", size=32)
            tex.put(c, r"\tau = R \times C", X, 420, pt=52, col=OR)
            c.txt(X, 496, "ohms × farads = secondes", size=28, col=MUT)
        if pi >= 3:
            c.card(X - 300, 570, 600, 180, col=OR)
            tex.put(c, r"E = \frac{1}{2}\,C\,U^{2}", X, 660, pt=58)
            c.txt(X, 806, "E en joules · C en farads · U en volts", size=26, col=MUT)
        if pi == 3:
            c.txt(X, 850, "ici, E est une énergie, pas un champ !", size=26, col=ACC)
        return
    sous(c, "Un condensateur de flash : 200 µF sous 300 V")
    k = 1.0 if (pi == 5 and t < 0.12) else 0.0
    c.rect(300, 420, 340, 250, fill="#ffffff", col=INK, sw=5, rx=18); c.rect(360, 370, 110, 50, fill=MUT, rx=6)
    c.circle(480, 555, 84, col=INK, sw=5, fill="#ececf0"); c.circle(480, 555, 48, col=MUT, sw=4, fill="#ffffff")
    c.rect(556, 440, 66, 40, fill="#ffd24a" if k else PALE, col=INK, sw=3)
    if pi == 5:
        for j in range(9):
            a = -1.2 + j * 0.3
            c.line(590 + 60 * math.cos(a), 460 + 60 * math.sin(a), 590 + (150 + 50 * k) * math.cos(a), 460 + (150 + 50 * k) * math.sin(a), col="#e8b400", sw=6 if k else 3, op=1.0 if k else 0.35)
    X = 1290
    tex.put(c, r"E = \frac{1}{2}\,C\,U^{2}", X, 340, pt=46, col=MUT)
    tex.put(c, r"E = \frac{1}{2} \times 200 \times 10^{-6} \times 300^{2}", X, 480, pt=44)
    c.card(X - 330, 580, 660, 120, col=OR); tex.put(c, r"E = 9{,}0\ \mathrm{J}", X, 640, pt=54)
    if pi >= 5:
        c.txt(CX, 850, "peu d’énergie, mais libérée en un millième de seconde : un éclair", size=35, col=ACC)
        c.txt(CX, 920, "applications à citer : flash, défibrillateur, écran tactile", size=33)

# ------------------------------------------------------------------ 13. exemple 4
VERT, VIO = "#2e8b3d", "#8e2a8b"
def s_ex4(c, pi, t):
    head(c, "ex4")
    c.card(180, 150, 1560, 124, col=PALE)
    c.txt(CX, 200, "Sur un papier mouillé : ions nickel Ni²⁺ (vert) et ions permanganate MnO₄⁻ (violet).", size=30)
    c.txt(CX, 246, "Tension 9,0 V sur 6,0 cm. Où va chaque couleur ?", size=30)
    x, y, w, h = 220, 400, 620, 250
    if pi >= 1:
        plaques_v(c, x, y, w, h)
        cote(c, x, y + h + 40, x + w, y + h + 40, "6,0 cm", dy=44)
        c.txt(x + w / 2, y - 36, "U = 9,0 V", size=31)
    c.rect(x, y, w, h, fill="#f7f1e3", col=SOFT, sw=2)
    if pi >= 2:
        c.arrow(x + 60, y + 34, x + 60 + 180, y + 34, col=POS, sw=6); tex.put(c, r"\vec{E}", x + 275, y + 34, pt=34, col=POS)
    m = x + w / 2; yy = y + h / 2 + 20
    dep = 110 * seg(t, 0.05, 0.8) if pi >= 5 else 0
    c.el.append('<ellipse cx="%.1f" cy="%.1f" rx="46" ry="54" fill="%s" opacity="0.6"/>' % (m - dep, yy, VIO))
    c.el.append('<ellipse cx="%.1f" cy="%.1f" rx="46" ry="54" fill="%s" opacity="0.6"/>' % (m + dep * (2 if pi >= 6 else 1), yy, VERT))
    if 3 <= pi < 5:
        c.arrow(m + 50, yy, m + 230, yy, col=VERT, sw=9, head=28)
    if pi == 4:
        c.arrow(m - 50, yy, m - 140, yy, col=VIO, sw=9, head=28)
    X = 1330
    if pi >= 2:
        tex.put(c, r"E = \frac{U}{d} = \frac{9{,}0}{0{,}060} = 1{,}5 \times 10^{2}\ \mathrm{V\,m^{-1}}", X, 380, pt=40, maxw=820)
    if pi >= 3:
        tex.put(c, r"\vec{F}_{\mathrm{Ni}} = +2e\,\vec{E}", X, 510, pt=42, col=VERT)
        tex.put(c, r"F_{\mathrm{Ni}} = 2 \times 1{,}60 \times 10^{-19} \times 150 = 4{,}8 \times 10^{-17}\ \mathrm{N}", X, 580, pt=34, maxw=820)
    if pi >= 4:
        tex.put(c, r"\vec{F}_{\mathrm{MnO_4}} = -e\,\vec{E}", X, 690, pt=42, col=VIO)
        tex.put(c, r"F_{\mathrm{MnO_4}} = 1{,}60 \times 10^{-19} \times 150 = 2{,}4 \times 10^{-17}\ \mathrm{N}", X, 760, pt=34, maxw=820)
    if pi >= 5:
        c.card(300, 840, 1320, 90, col=OR)
        duo(c, 897, "vert → plaque négative", "violet → plaque positive")
    if pi >= 6:
        c.txt(CX, 1000, "charge double, force double : a priori, le nickel va plus vite", size=33, col=ACC)

# ------------------------------------------------------------------ 14. le proton accélère
def s_fil1(c, pi, t):
    head(c, "fil1")
    sous(c, "La fente du cyclotron est un condensateur")
    x, y, w, h = 230, 320, 560, 420
    plaques_v(c, x, y, w, h)
    champ_h(c, x, y, w, h, n=4, op=0.55)
    cote(c, x, y + h + 46, x + w, y + h + 46, "d = 2,0 cm", dy=46)
    c.txt(x + w / 2, y - 34, "U = 40 kV", size=32)
    px = x + 26 + (w - 60) * t * t; yy = y + h / 2
    c.rect(x + 8, yy - 42, w - 16, 84, fill=BG, op=0.85)
    c.charge(px, yy, +1, r=26)
    if pi >= 2:
        c.arrow(px + 32, yy, min(px + 150, x + w + 60), yy, col=ACC, sw=8, head=26)
        c.txt(x + w / 2, y + h + 160, "flèche verte : la force, donc aussi l’accélération", size=27, col=ACC)
    X = 1370
    L = [(1, r"E = \frac{U}{d} = \frac{4{,}0 \times 10^{4}}{2{,}0 \times 10^{-2}} = 2{,}0 \times 10^{6}\ \mathrm{V\,m^{-1}}", 330),
         (2, r"F = e\,E = 3{,}2 \times 10^{-13}\ \mathrm{N} \quad \gg \quad P = m\,g = 1{,}6 \times 10^{-26}\ \mathrm{N}", 450)]
    for k, s, yy in L:
        if pi >= k:
            tex.put(c, s, X, yy, pt=38, maxw=900, col=INK if pi == k else MUT)
    if pi >= 3:
        tex.put(c, r"\vec{F} = m\,\vec{a}\quad\Rightarrow", X - 230, 590, pt=42)
        c.card(X - 40, 520, 380, 140, col=OR); tex.put(c, r"\vec{a} = \frac{e}{m}\,\vec{E}", X + 150, 590, pt=50)
    if pi >= 4:
        c.txt(X, 720, "même direction et même sens que le champ", size=31, col=ACC)
    if pi >= 5:
        tex.put(c, r"a = \frac{1{,}60 \times 10^{-19} \times 2{,}0 \times 10^{6}}{1{,}67 \times 10^{-27}} = 1{,}9 \times 10^{14}\ \mathrm{m\,s^{-2}}", X, 820, pt=40, maxw=880)
    if pi >= 6:
        c.txt(CX, 985, "à la sortie : 2800 km/s. Il en faut quarante fois plus !", size=36, col=OR, bold=True)

# ------------------------------------------------------------------ 15. aimants
def aimant(c, x, y, w, h, nord=-1):
    a, b = ("N", "S") if nord < 0 else ("S", "N")
    for k, s in enumerate((a, b)):
        col = POS if s == "N" else MUT
        c.rect(x + k * w / 2, y, w / 2, h, fill="#f6d9d4" if s == "N" else "#e4e8ee", col=INK, sw=3)
        c.txt(x + (k + 0.5) * w / 2, y + h / 2 + 16, s, size=46, col=col, bold=True)

def s_aimant(c, pi, t):
    head(c, "aimant")
    if pi == 0:
        sous(c, "Deux pôles, toujours ensemble")
        d = 16 * math.sin(2 * math.pi * t)
        for y, n2, s, txt in ((360, 1, -1, "pôles identiques : répulsion"), (680, -1, 1, "pôles différents : attraction")):
            aimant(c, 400, y, 360, 120, nord=-n2 if n2 > 0 else -1)
            aimant(c, 1160, y, 360, 120, nord=-1)
        # rangée 1 : S-N face à N-S ; rangée 2 : N-S face à N-S
        c.rect(390, 350, 380, 140, fill=BG); aimant(c, 400, 360, 360, 120, nord=+1)
        for y, s, col, txt in ((420, -1, POS, "pôles identiques : ils se repoussent"), (740, 1, ACC, "pôles différents : ils s’attirent")):
            if s < 0:
                c.arrow(390, y, 260 + d, y, col=col, sw=9, head=28); c.arrow(1530, y, 1660 - d, y, col=col, sw=9, head=28)
            else:
                c.arrow(770, y, 890 + d, y, col=col, sw=9, head=28); c.arrow(1150, y, 1030 - d, y, col=col, sw=9, head=28)
            c.txt(CX, y + 116, txt, size=34, col=col)
        return
    if pi <= 3:
        sous(c, "La boussole révèle les lignes de champ" if pi < 3 else "Des flèches, et jamais de croisement")
        if pi == 1:
            aimant(c, 700, 500, 520, 160)
            m = 1.0
            for bx, by in ((420, 330), (960, 320), (1500, 330), (420, 830), (960, 840), (1500, 830), (300, 580), (1620, 580)):
                ex = ey = 0.0                       # deux pôles ponctuels
                for qx, q in ((730, 1), (1190, -1)):
                    dx, dy = bx - qx, 580 - by; r3 = math.hypot(dx, dy) ** 3
                    ex += q * dx / r3; ey += q * dy / r3
                aiguille(c, bx, by, math.degrees(math.atan2(ey, ex)) + 16 * math.sin(2 * math.pi * t) * m * (1 - t), L=52)
            c.txt(CX, 985, "le pôle Nord de l’aiguille (rouge) indique le sens du champ", size=33, col=POS)
            return
        figure(c, "04-aimant-droit", 440, 250, 1040, coupe=355, sans=["extérieur"])
        c.txt(CX, 950, "à l’extérieur : du Nord vers le Sud", size=38, col=NEG, bold=True)
        if pi >= 3:
            c.txt(CX, 1015, "schéma de test : N et S, deux lignes au moins, une flèche sur chacune", size=32, col=ACC)
        return
    sous(c, "Le champ magnétique B")
    c.card(200, 270, 720, 200, col=OR); c.card(1000, 270, 720, 200, col=PALE)
    c.txt(560, 335, "unité", size=30, col=MUT); c.txt(560, 418, "le tesla (T)", size=52, bold=True, col=OR)
    c.txt(1360, 335, "appareil", size=30, col=MUT); c.txt(1360, 395, "le teslamètre", size=44, bold=True)
    c.txt(1360, 446, "avec une sonde à effet Hall", size=31)
    if pi >= 5:
        x0, x1, y = 260, 1660, 760
        X = lambda v: x0 + (x1 - x0) * (math.log10(v) + 5) / 6.0
        c.arrow(x0 - 30, y, x1 + 60, y, col=INK, sw=4)
        for p in range(-5, 2):
            c.line(X(10.0 ** p), y - 12, X(10.0 ** p), y + 12, col=INK, sw=3)
            tex.put(c, r"10^{%d}" % p, X(10.0 ** p), y + 48, pt=30, col=MUT)
        c.txt(x1 + 50, y - 34, "B (T)", size=28, col=MUT)
        for v, n, col in ((5e-5, "Terre : 50 µT", ACC), (5e-3, "aimant de frigo : 5 mT", MUT), (1.5, "IRM : 1,5 T", POS)):
            c.dot(X(v), y, 15, col=col); c.line(X(v), y - 20, X(v), y - 90, col=col, sw=4)
            c.txt(X(v), y - 112, n, size=32, col=col, bold=True)

# ------------------------------------------------------------------ 16. Oersted
def s_oersted(c, pi, t):
    head(c, "oersted")
    if pi == 0:
        sous(c, "1820 : une aiguille bouge près d’un fil")
        on = t > 0.35
        c.line(960, 260, 960, 960, col=FILC, sw=14)
        dev = 46 * seg(t, 0.35, 0.6)
        aiguille(c, 960, 600, 90 - dev, L=150)
        c.txt(1010, 372, "Nord", size=30, col=MUT, anchor="start")
        for k in range(5):
            if on:
                yy = 960 - 700 * ((t * 1.5 + k / 5.0) % 1.0)
                if abs(yy - 600) > 200:
                    c.dot(960, yy, 9, col="#ffd9a8")
        c.txt(1400, 580, "courant" if on else "pas de courant", size=40, col=OR if on else MUT, bold=True)
        c.txt(1400, 640, "l’aiguille dévie" if on else "l’aiguille indique le Nord", size=32)
        return
    if pi == 1:
        sous(c, "Autour d’un fil droit : des cercles")
        figure(c, "09-fil-anneaux", 260, 290, 1400, coupe=235, sans=["mesure"])
        c.txt(CX, 930, "un courant électrique crée un champ magnétique", size=38, col=NEG, bold=True)
        return
    if pi == 2:
        sous(c, "La règle de la main droite, pour un fil")
        figure(c, "06-main-droite-fil", 290, 260, 1340)
        duo(c, 1000, "pouce = courant", "doigts = champ", size=42, col=OR, dx=270)
        return
    if pi == 3:
        sous(c, "Dessiner un fil vu en coupe")
        for x, f, s, a, sg in ((560, sort, "le courant vient vers toi", "la pointe de la flèche", 1), (1360, entre, "le courant s’éloigne", "l’empennage de la flèche", -1)):
            for r in (110, 180, 250):
                c.circle(x, 540, r, col=NEG, sw=4)
                for b in (0, 180):
                    q = math.radians(b + sg * 360 * t * 0.5 + r)
                    px, py = x + r * math.cos(q), 540 - r * math.sin(q)
                    dx, dy = -sg * math.sin(q), -sg * math.cos(q)
                    c.arrow(px - 14 * dx, py - 14 * dy, px + 16 * dx, py + 16 * dy, col=NEG, sw=3, head=26)
            f(c, x, 540, r=46, col=OR, sw=7)
            c.txt(x, 860, s, size=36, col=OR, bold=True); c.txt(x, 912, a, size=30, col=MUT)
        c.txt(CX, 1000, "vu ainsi : sens antihoraire à gauche, horaire à droite", size=30, col=NEG)
        return
    sous(c, "Courant du Sud vers le Nord : Est ou Ouest ?")
    for i, (x, dessus) in enumerate(((520, True), (1400, False))):
        if pi < 4 + i:
            continue
        dev = 40 * seg(t, 0.1, 0.45)
        c.txt(x, 290, "boussole AU-DESSUS du fil" if dessus else "boussole AU-DESSOUS du fil", size=33, bold=True, col=ACC if dessus else POS)
        if dessus:
            c.line(x, 340, x, 860, col=FILC, sw=16)
        aiguille(c, x, 600, 90 - dev if dessus else 90 + dev, L=130)
        if not dessus:
            c.line(x, 340, x, 860, col=FILC, sw=16, op=0.8)
        c.arrow(x + 200, 800, x + 200, 640, col=OR, sw=8, head=26); c.txt(x + 236, 730, "I", size=40, col=OR, it=True)
        c.txt(x - 250, 612, "Ouest", size=28, col=MUT); c.txt(x + 250, 612, "Est", size=28, col=MUT)
        c.txt(x + 60, 372, "Nord", size=28, col=MUT); c.txt(x + 60, 862, "Sud", size=28, col=MUT)
        c.card(x - 290, 900, 580, 84, col=ACC if dessus else POS)
        c.txt(x, 954, "déviation vers l’Est" if dessus else "déviation vers l’Ouest", size=35, bold=True)

# ------------------------------------------------------------------ 17. exemple 5
def s_ex5(c, pi, t):
    head(c, "ex5")
    if pi >= 2:
        c.card(180, 150, 1560, 124, col=PALE)
        c.txt(CX, 200, "Un long fil droit est parcouru par un courant I = 4,0 A.", size=30)
        c.txt(CX, 246, "Que vaut le champ à 2,0 cm du fil ?", size=30)
    else:
        sous(c, "La valeur du champ d’un long fil droit")
    x, y = 470, 620
    for r in (90, 160, 230):
        c.circle(x, y, r, col=NEG, sw=4 if r == 160 else 2.5, op=1 if r == 160 else 0.5)
    sort(c, x, y, r=28, col=OR, sw=6); c.txt(x - 52, y + 60, "I", size=36, col=OR, it=True)
    a = 2 * math.pi * t if pi < 2 else 0.35
    px, py = x + 160 * math.cos(a), y - 160 * math.sin(a)
    c.line(x + 28 * math.cos(a), y - 28 * math.sin(a), px, py, col=INK, sw=3, dash="8 8")
    c.arrow(px, py, px - 130 * math.sin(a), py - 130 * math.cos(a), col=NEG, sw=8, head=26); c.dot(px, py, 9)
    if pi >= 2:
        c.txt(x + 74, y - 44, "d", size=36, it=True); tex.put(c, r"\vec{B}", px + 2, py - 150, pt=38, col=NEG)
    c.txt(x, 920, "le champ est tangent au cercle", size=29, col=MUT)
    X = 1310
    c.card(X - 330, 310, 660, 170, col=OR if pi < 4 else PALE)
    tex.put(c, r"B = \frac{\mu_0\,I}{2\pi\,d}", X, 395, pt=58)
    if pi >= 1:
        tex.put(c, r"\mu_0 = 4\pi \times 10^{-7}\ \mathrm{T\,m\,A^{-1}}", X, 545, pt=38, col=MUT)
    if pi >= 3:
        tex.put(c, r"B = \frac{4\pi \times 10^{-7} \times 4{,}0}{2\pi \times 2{,}0 \times 10^{-2}}", X, 675, pt=44)
    if pi >= 4:
        c.card(X - 400, 780, 800, 116, col=OR); tex.put(c, r"B = 4{,}0 \times 10^{-5}\ \mathrm{T}", X, 838, pt=48)
    if pi == 4:
        c.txt(CX, 1000, "le même ordre de grandeur que le champ terrestre", size=33, col=ACC)
    if pi >= 5:
        c.txt(CX, 1000, "distance × 2  →  champ ÷ 2  (et pas ÷ 4)", size=36, col=ACC, bold=True)

# ------------------------------------------------------------------ 18. solénoïde
def s_solenoide(c, pi, t):
    head(c, "solenoide")
    if pi == 0:
        sous(c, "Un fil, puis on l’enroule")
        n = 1 + int(t * 6.99)
        c.line(260, 380, 1660, 380, col=FILC, sw=12)
        c.arrow(1000, 480, 1000, 580, col=SOFT, sw=6)
        bobine(c, 960 - n * 45, 960 + n * 45, 760, 120, n, sw=11)
        return
    if pi == 1:
        sous(c, "Une seule boucle, vue en coupe : les champs s’ajoutent au centre")
        figure(c, "11-spire-lignes", 400, 250, 1120, coupe=340, sans=["Courant"])
        c.txt(CX, 1010, "à gauche, le courant sort de la feuille ; à droite, il y entre", size=32, col=OR)
        return
    if pi == 2:
        sous(c, "Un solénoïde")
        bobine(c, 460, 1460, 560, 170, 14, fleches=(1, 4, 7, 10, 13), t=t)
        c.txt(CX, 900, "un fil enroulé régulièrement en hélice,", size=37)
        c.txt(CX, 956, "formant une bobine bien plus longue que large", size=37)
        return
    if pi == 3:
        sous(c, "Ses lignes de champ, calculées")
        figure(c, "13-solenoide-lignes", 460, 240, 1000, coupe=342, sans=["Dedans"])
        c.txt(560, 915, "dedans :", size=33, col=NEG, bold=True); c.txt(560, 965, "parallèles et serrées, champ uniforme", size=31)
        c.txt(1390, 915, "dehors :", size=33, col=NEG, bold=True); c.txt(1390, 965, "comme un aimant droit", size=31)
        return
    sous(c, "Main droite : les doigts suivent le courant, le pouce donne le champ")
    y = 510
    c.line(230, y, 1560, y, col=NEG, sw=6)
    bobine(c, 480, 1380, y, 160, 12, fleches=(1, 4, 7, 10), t=t)
    c.arrow(1450, y, 1700, y, col=NEG, sw=10, head=34); tex.put(c, r"\vec{B}", 1720, y - 58, pt=46, col=NEG)
    c.txt(930, 800, "devant, le courant descend", size=31, col=OR)
    c.card(560, 840, 800, 84, col=OR); duo(c, 894, "doigts = courant", "pouce = champ", size=34, dx=200)
    if pi >= 5:
        for x, s, col in ((330, "S", MUT), (1520, "N", POS)):
            c.circle(x, y - 150, 52, col=col, sw=6, fill="#ffffff"); c.txt(x, y - 131, s, size=52, col=col, bold=True)
        c.txt(CX, 1000, "le champ sort par la face Nord", size=36, col=ACC, bold=True)

# ------------------------------------------------------------------ 19. exemple 6
def s_ex6(c, pi, t):
    head(c, "ex6")
    if pi >= 2:
        c.card(180, 150, 1560, 124, col=PALE)
        c.txt(CX, 200, "Un solénoïde de 50 cm compte 1000 spires. I = 1,5 A.", size=30)
        c.txt(CX, 246, "Que vaut le champ en son centre ?", size=30)
    else:
        sous(c, "La valeur du champ au centre d’un solénoïde")
    y = 540
    c.line(110, y, 800, y, col=NEG, sw=5); c.arrow(780, y, 860, y, col=NEG, sw=6)
    bobine(c, 200, 700, y, 120, 9, t=t if pi < 5 else None)
    cote(c, 200, y + 230, 720, y + 230, "L" if pi < 2 else "L = 50 cm", dy=46, size=32)
    c.txt(460, y - 160, "N spires" if pi < 2 else "N = 1000 spires", size=32)
    X = 1330
    c.card(X - 380, 310, 760, 160, col=OR if pi < 4 else PALE)
    tex.put(c, r"B = \frac{\mu_0\,N\,I}{L} = \mu_0\,n\,I" if pi >= 1 else r"B = \frac{\mu_0\,N\,I}{L}", X, 390, pt=52, maxw=700)
    if pi >= 1:
        tex.put(c, r"n = \frac{N}{L}\ :\ \text{spires par m\`etre}", X, 550, pt=38, col=MUT)
    if pi >= 3:
        tex.put(c, r"B = \frac{4\pi \times 10^{-7} \times 1000 \times 1{,}5}{0{,}50}", X, 680, pt=44)
    if pi >= 4:
        c.card(X - 400, 780, 800, 116, col=OR); tex.put(c, r"B = 3{,}8 \times 10^{-3}\ \mathrm{T} = 3{,}8\ \mathrm{mT}", X, 838, pt=44, maxw=740)
    if pi >= 5:
        tex.put(c, r"\text{fil :}\ \frac{\mu_0 I}{2\pi d} \qquad\qquad \text{sol\'eno\"ide :}\ \frac{\mu_0 N I}{L}", CX, 985, pt=38, col=ACC)

# ------------------------------------------------------------------ 20. exemple 7
def s_ex7(c, pi, t):
    head(c, "ex7")
    L = [["I (mA)", "200", "400", "800", "1200", "1600"], ["B (mT)", "0,50", "1,01", "2,00", "3,02", "4,01"]]
    if pi >= 3:
        L.append(["B/I (10⁻³ T/A)", "2,50", "2,53", "2,50", "2,52", "2,51"])
    elif pi >= 1:
        L.append(["B/I", "?", "?", "?", "?", "?"])
    tableau(c, 310, 170, L, [300] + [200] * 5, hl=2)
    if pi == 2:
        tex.put(c, r"\frac{\mathrm{mT}}{\mathrm{mA}} = \frac{10^{-3}\ \mathrm{T}}{10^{-3}\ \mathrm{A}} = \mathrm{T\,A^{-1}}", CX, 560, pt=54)
        c.txt(CX, 700, "exemple :", size=30, col=MUT)
        tex.put(c, r"\frac{0{,}50}{200} = 2{,}50 \times 10^{-3}\ \mathrm{T\,A^{-1}}", CX, 790, pt=46)
        return
    if pi < 2:
        c.txt(CX, 520, "Montrer que B est proportionnel à I." if pi else "Un solénoïde de 30 cm, trois couches de spires.", size=36)
        bobine(c, 660, 1260, 740, 120, 11, t=t); return
    if 4 <= pi <= 5:                                    # le graphique à gauche
        x, y, w, h = 240, 450, 640, 480
        c.arrow(x, y + h, x, y - 30, col=INK, sw=4); c.arrow(x, y + h, x + w + 40, y + h, col=INK, sw=4)
        c.txt(x + 80, y - 10, "B (mT)", size=28); c.txt(x + w, y + h + 44, "I (mA)", size=28)
        g = seg(t, 0.0, 0.5) if pi == 4 else 1
        c.line(x, y + h, x + w * 0.95 * g, y + h - h * 0.9 * g, col=NEG, sw=5)
        for i, b in ((200, .5), (400, 1.01), (800, 2.0), (1200, 3.02), (1600, 4.01)):
            px, py = x + w * 0.95 * i / 1700.0, y + h - h * 0.9 * b / 4.26
            c.line(px - 13, py - 13, px + 13, py + 13, col=POS, sw=5); c.line(px - 13, py + 13, px + 13, py - 13, col=POS, sw=5)
        chip(c, x + w * 0.74, y + h - 110, "pente = k", size=30, col=NEG, bold=True)
    X = 1340 if pi in (4, 5) else CX
    yb = 480 if pi in (4, 5) else 460
    if pi <= 5:
        c.txt(X, yb, "rapports constants : B est proportionnel à I", size=31, col=ACC, bold=True)
        tex.put(c, r"B = k\,I \qquad k = 2{,}51 \times 10^{-3}\ \mathrm{T\,A^{-1}}", X, yb + 90, pt=40, maxw=880)
    if pi == 5:
        c.txt(X, 690, "formule du cours :", size=30, col=MUT)
        tex.put(c, r"B = \mu_0\,n\,I", X, 760, pt=44)
        c.card(X - 260, 820, 520, 120, col=OR); tex.put(c, r"k = \mu_0\,n", X, 880, pt=52)
    if pi >= 6:
        tex.put(c, r"n = \frac{k}{\mu_0} = \frac{2{,}51 \times 10^{-3}}{4\pi \times 10^{-7}}", CX, 480, pt=46)
        c.card(560, 570, 800, 110, col=OR); tex.put(c, r"n = 2{,}0 \times 10^{3}\ \text{spires par m\`etre}", CX, 625, pt=42)
    if pi >= 7:
        tex.put(c, r"N = n\,L = 2{,}0 \times 10^{3} \times 0{,}30 = 600\ \text{spires}", CX, 770, pt=44)
        tex.put(c, r"\frac{600}{3} = 200\ \text{spires par couche}", CX, 890, pt=44, col=ACC)

# ------------------------------------------------------------------ 21. le proton tourne
def s_fil2(c, pi, t):
    head(c, "fil2")
    sous(c, "Dans la boîte : un champ magnétique uniforme, B = 1,5 T")
    x, y, R = 540, 620, 220
    c.rect(180, 240, 740, 740, fill="#e9eefb")
    if pi >= 4:
        for i in range(6):
            for j in range(6):
                px, py = 240 + i * 124, 300 + j * 124
                entre(c, px, py, r=14, sw=2.5, op=0.55)
    c.circle(x, y, R, col=INK, sw=3, dash="12 12")
    c.dot(x, y, 6)
    a = 2 * math.pi * t - math.pi / 2
    px, py = x + R * math.cos(a), y - R * math.sin(a)
    if pi >= 1:
        c.arrow(px, py, px - 128 * math.cos(a), py + 128 * math.sin(a), col=ACC, sw=9, head=28)
    c.arrow(px, py, px - 135 * math.sin(a), py - 135 * math.cos(a), col=OR, sw=9, head=28)
    c.charge(px, py, +1, r=30)
    X = 1380
    if pi < 3:
        c.txt(X, 340, "orange : la vitesse", size=33, col=OR, bold=True)
    if 1 <= pi < 3:
        c.txt(X, 396, "vert : la force magnétique", size=33, col=ACC, bold=True)
        c.txt(X, 500, "la force est perpendiculaire", size=33); c.txt(X, 548, "à la vitesse et au champ", size=33)
    if pi == 2:
        c.card(X - 370, 640, 740, 190, col=OR)
        c.txt(X, 710, "elle courbe la trajectoire :", size=33); c.txt(X, 764, "la valeur de v ne change pas", size=36, bold=True)
    if pi in (3, 4):
        for i, (s, col) in enumerate([("1. doigts de la main droite :", INK), ("sens de rotation, antihoraire", MUT), ("2. le pouce sort de la feuille", INK)]):
            c.txt(X - 370, 360 + i * 58, s, size=33, col=col, anchor="start")
        sort(c, X - 60, 610, r=44, col=MUT, sw=6); c.txt(X + 20, 622, "pouce", size=32, col=MUT, anchor="start")
        if pi == 4:
            c.txt(X - 370, 750, "3. proton : le champ est à l’opposé", size=33, anchor="start")
            entre(c, X - 60, 850, r=44, col=NEG, sw=7); tex.put(c, r"\vec{B}", X + 60, 850, pt=48, col=NEG)
            c.txt(X, 960, "il entre dans la feuille", size=36, col=NEG, bold=True)
    if pi >= 5:
        c.card(X - 330, 330, 660, 180, col=OR); tex.put(c, r"r = \frac{m\,v}{e\,B}", X, 420, pt=60)
        tex.put(c, r"r = \frac{1{,}67 \times 10^{-27} \times 2{,}8 \times 10^{6}}{1{,}60 \times 10^{-19} \times 1{,}5}", X, 620, pt=42, maxw=800)
        tex.put(c, r"r = 1{,}9 \times 10^{-2}\ \mathrm{m} = 1{,}9\ \mathrm{cm}", X, 770, pt=44, col=OR)
        c.txt(X, 880, "plus vite → cercle plus grand", size=33, col=ACC)

# ------------------------------------------------------------------ 22. la spirale
def s_fil3(c, pi, t):
    head(c, "fil3")
    sous(c, "Accélérer, tourner, recommencer")
    cx, cy, R = 600, 620, 340
    u = None if pi >= 2 else (0.27 * t)
    s = cyclotron(c, cx, cy, R=R, t=t, u=u, champs=True)
    if pi in (1, 2):
        for yy in (-250, 250):
            c.arrow(cx - s * 34, cy + yy, cx + s * 34, cy + yy, col=POS, sw=8, head=26)
    X = 1420
    L = [(1, "le champ E s’inverse", POS), (1, "à chaque demi-tour :", POS), (1, "la tension est alternative", POS),
         (2, "plus vite → cercle plus grand", OR)]
    if pi in (1, 2):
        for i, (k, s, col) in enumerate(L):
            if pi >= k:
                c.txt(X, 400 + i * 58 + (60 if k == 2 else 0), s, size=35, col=col, bold=(k == 2))
    if pi == 0:
        c.txt(X, 480, "un demi-tour,", size=36); c.txt(X, 534, "et retour devant la fente", size=36)
    if pi in (3, 4):
        c.txt(X, 350, "durée d’un demi-tour", size=33, col=MUT)
        c.card(X - 330, 390, 660, 170, col=OR); tex.put(c, r"\frac{\pi r}{v} = \frac{\pi\,m}{e\,B}", X, 475, pt=52)
        tex.put(c, r"\approx 2{,}2 \times 10^{-8}\ \mathrm{s}", X, 620, pt=42)
        c.txt(X, 690, "toujours la même !", size=35, col=ACC, bold=True)
    if pi == 4:
        c.txt(X, 800, "plus de 1000 passages", size=36); c.txt(X, 860, "à 80 cm du centre :", size=33, col=MUT)
        c.txt(X, 920, "plus de 100 000 km/s", size=40, col=OR, bold=True)
    if pi >= 5:
        for i, (n, s, col) in enumerate([("champ électrique", "accélère", POS), ("champ magnétique", "fait tourner", NEG), ("gravitation", "négligeable ici", ACC)]):
            c.card(X - 340, 330 + i * 190, 680, 150, col=col, sw=4)
            c.txt(X, 390 + i * 190, n, size=31, col=MUT); c.txt(X, 446 + i * 190, s, size=42, col=col, bold=True)

# ------------------------------------------------------------------ 23. méthode
def s_methode(c, pi, t):
    head(c, "methode")
    if pi < 6:
        sous(c, "Cinq étapes, dans cet ordre")
        L = [("Un schéma, avec tous les sens", "courant, charges, axes"),
             ("Les conversions en unités SI", "cm → m,  mA → A,  km → m,  pm → m"),
             ("La formule en lettres, inconnue isolée", "elle rapporte des points même si le calcul est faux"),
             ("Le calcul, en une seule fois", "sans arrondi intermédiaire"),
             ("Le résultat, avec son unité", "et un coup d’œil à l’ordre de grandeur")]
        for i, (a, b) in enumerate(L):
            vu, act = i < pi, i == pi - 1
            y = 250 + i * 152
            c.card(280, y, 1360, 128, col=OR if act else (SOFT if vu else PALE), sw=5 if act else 2, fill="#ffffff" if vu else BG)
            c.circle(360, y + 64, 38, col=OR if act else SOFT, sw=4, fill="#ffffff"); c.txt(360, y + 78, str(i + 1), size=40, bold=True, col=OR if act else MUT)
            if vu:
                c.txt(440, y + 56, a, size=37, anchor="start", bold=act); c.txt(440, y + 102, b, size=29, col=MUT, anchor="start")
        return
    sous(c, "Quatre pièges à éviter")
    L = [("Le carré", r"\text{masses, charges :}\ \frac{1}{d^{2}} \qquad \text{fil :}\ \frac{1}{d}"),
         ("Le condensateur", r"E = \frac{U}{d}\ \text{ne d\'epend pas de}\ x"),
         ("n et N", r"n = \frac{N}{L}\ \text{(par m\`etre)} \qquad N\ \text{(total)}"),
         ("La main", r"\text{la droite, toujours}")]
    for i, (a, b) in enumerate(L):
        y = 250 + i * 190
        c.card(230, y, 1460, 160, col=POS, sw=3)
        c.txt(290, y + 95, a, size=38, bold=True, col=POS, anchor="start"); tex.put(c, b, 760, y + 80, pt=42, anchor="ml", maxw=880)

# ------------------------------------------------------------------ 24. final
def s_final(c, pi, t):
    head(c, "final")
    sous(c, "Tout le chapitre sur une page")
    D = [("Gravitation", ACC, [r"F = G\,\frac{m_1 m_2}{d^{2}}", r"g = G\,\frac{M}{R^{2}} \quad P = m\,g", r"T = 2\pi\sqrt{\frac{l}{g}}"]),
         ("Électricité", POS, [r"F = k\,\frac{\lvert q_1 \rvert \lvert q_2 \rvert}{r^{2}}", r"E = \frac{U}{d} \qquad \vec{F} = q\,\vec{E}", r"\text{\'energie}\ = \frac{1}{2}\,C\,U^{2}"]),
         ("Magnétisme", NEG, [r"\text{fil :}\ B = \frac{\mu_0 I}{2\pi d}", r"\text{sol\'eno\"ide :}\ B = \frac{\mu_0 N I}{L}", r"\text{sens : main droite}"])]
    for i, (n, col, L) in enumerate(D):
        x = 110 + i * 580
        act = pi == i + 1
        c.card(x, 250, 540, 600, col=col if pi > i else PALE, sw=6 if act else 3, fill="#ffffff" if pi > i else BG)
        c.txt(x + 270, 325, n, size=42, col=col if pi > i else SOFT, bold=True)
        if pi > i:
            for j, s in enumerate(L):
                tex.put(c, s, x + 270, 440 + j * 150, pt=42, maxw=480)
    if pi >= 4:
        c.txt(CX, 935, "À toi : les deux tests, sur une feuille, sans regarder les solutions.", size=38, col=OR, bold=True)
        c.txt(CX, 1000, "Bon travail !", size=38)

SCENES = {"titre": s_titre, "enigme": s_enigme, "idee": s_idee, "gravite": s_gravite, "ex1": s_ex1,
          "pendule": s_pendule, "ex2": s_ex2, "coulomb": s_coulomb, "ex3": s_ex3, "compare": s_compare,
          "condo": s_condo, "charge": s_charge, "ex4": s_ex4, "fil1": s_fil1, "aimant": s_aimant,
          "oersted": s_oersted, "ex5": s_ex5, "solenoide": s_solenoide, "ex6": s_ex6, "ex7": s_ex7,
          "fil2": s_fil2, "fil3": s_fil3, "methode": s_methode, "final": s_final}
