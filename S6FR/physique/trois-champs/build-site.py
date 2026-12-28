#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit cours-trois-champs.html (site autonome) a partir de trois-champs.md.
   Usage : python3 build-site.py"""
import os, re, subprocess, html, sys, shutil, tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "..", "..", "..", "outils"))
import ia                                    # version texte et consignes pour les assistants IA

MD   = os.path.join(ROOT, "trois-champs.md")
OUT  = os.path.join(ROOT, "cours-trois-champs.html")
FIGS = os.path.join(ROOT, "figures")
VEND = os.path.join(ROOT, "vendor")
KCSS = os.path.join(VEND, "katex.inline.css")
KJS  = os.path.join(VEND, "katex.min.js")
# KaTeX rend les formules exactement comme LaTeX ; sans node ni vendor/, on retombe sur MathML
KATEX = bool(shutil.which("node")) and os.path.exists(KCSS) and os.path.exists(KJS)

# identifiant YouTube de la vidéo du chapitre (sources dans video/) ; vide = pas de page vidéo
VIDEO_YT = "KvR9rY_ZitQ"

# ---------------------------------------------------------------- markdown -> html
def pandoc(md):
    if not md.strip():
        return ""
    md = re.sub(r"\\boxed\{\\;?(.*?)\\;?\}", r"\1", md, flags=re.S)   # menclose mal supporté
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--wrap=none",
                        "--katex" if KATEX else "--mathml"],
                       input=md, capture_output=True, text=True)
    if r.returncode:
        sys.exit("pandoc: " + r.stderr)
    return r.stdout

SVG_CACHE = {}
def inline_svg(name):
    if name not in SVG_CACHE:
        s = open(os.path.join(FIGS, name), encoding="utf-8").read()
        s = re.sub(r"<style>.*?</style>", "", s, flags=re.S)        # pas de variante sombre
        s = re.sub(r"<title>.*?</title>", "", s, flags=re.S)
        s = s.replace("<svg ", '<svg class="figsvg" ', 1)
        # on garde width/height : avec max-width:100% + height:auto, le SVG reste responsive
        SVG_CACHE[name] = s.strip()
    return SVG_CACHE[name]

def embed_figures(h):
    def rep(m):
        name = m.group(1)
        if not os.path.exists(os.path.join(FIGS, name)):
            return m.group(0)
        return inline_svg(name)
    return re.sub(r'<img src="figures/([^"]+)"[^>]*/?>', rep, h)

def classify(h):
    """donne une couleur aux encadres selon leur premier mot-cle"""
    def rep(m):
        t = m.group(2)
        cls = "note"
        if t.startswith("En clair"):
            cls = "enclair"
        elif t.startswith("TL;DR"):
            cls = "tldr"
        elif t.startswith(("À retenir pour les exercices", "Comment choisir sa formule",
                           "Ce que ça fait travailler", "Par où commencer")):
            cls = "pourexos"
        elif t.startswith(("À retenir", "L'idée clé", "Le point remarquable", "Moyen mnémotechnique",
                           "Conséquence utile", "Astuce", "Le point important")):
            cls = "retenir"
        elif t.startswith(("Exemple résolu", "Corrigé")):
            cls = "exemple"
        return '<blockquote class="%s">%s<strong>%s</strong>' % (cls, m.group(1), t)
    return re.sub(r"<blockquote>(\s*<p>)<strong>([^<]*)</strong>", rep, h)

SOURCES = {}        # page rendue -> son Markdown, pour la version « IA »
def H(md):
    h = classify(embed_figures(pandoc(md)))
    SOURCES[h] = md
    return h

# ---------------------------------------------------------------- decoupage du markdown
src = open(MD, encoding="utf-8").read()
src = re.sub(r"\A---\n.*?\n---\n", "", src, flags=re.S)             # front matter

def split_on(text, level):
    """decoupe en [(titre, corps)] sur les titres de niveau donne ; le preambule a pour titre None"""
    pat = re.compile(r"^#{%d} (.+)$" % level, re.M)
    out, last, title = [], 0, None
    for m in pat.finditer(text):
        out.append((title, text[last:m.start()]))
        title, last = m.group(1).strip(), m.end()
    out.append((title, text[last:]))
    return [(t, b) for t, b in out if t is not None or b.strip()]

parties = dict()
order = []
for title, body in split_on(src, 1):
    key = title if title else "__intro__"
    parties[key] = body
    order.append(key)

def clean(md):
    return re.sub(r"\n---\n", "\n", md).strip()

PAGES = []          # (id, group, title, html, kind)  kind: cours | exo | sol
def add(pid, group, title, body_html, kind="cours", extra=None):
    PAGES.append(dict(id=pid, group=group, title=title, html=body_html, md=SOURCES[body_html],
                      kind=kind, extra=extra or {}))

def plain(t):
    """enleve le balisage mathematique pour l'affichage dans le menu"""
    def m2(m):
        x = m.group(1)
        x = re.sub(r"\\vec\{([^}]*)\}", r"\1", x)
        x = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", x)
        x = re.sub(r"[\\{}_]", "", x)
        return x
    return re.sub(r"\$([^$]*)\$", m2, t)

def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower().replace("é", "e").replace("è", "e").replace("ê", "e")
               .replace("à", "a").replace("ô", "o").replace("û", "u").replace("ç", "c"))
    return s.strip("-")[:48]

# ---------------------------------------------------------------- encadrés de synthèse
# Le cours porte ses TL;DR et ses « à retenir » dans trois-champs.md lui-même.
# Ici, seulement les pages construites morceau par morceau : énoncés et corrigés.
EXO_TLDR = {
 "exos-infos": "Les constantes à utiliser dans tous les exercices d'entraînement, et la provenance des énoncés.",
 "tests-infos": "D'où viennent les deux tests, comment ils sont notés, et quelles pages revoir avant chaque exercice.",
 "ex-1": "Lignes de champ, caractéristiques de $\\vec{B}$ et faces d'un solénoïde : la main droite en action.",
 "ex-2": "Application directe de $B = \\mu_0 N I/L$, avec une conversion.",
 "ex-3": "Tracer $B = f(I)$, prouver la proportionnalité, puis remonter à $n$, à $N$ et au nombre de spires par couche.",
 "ex-4": "La formule du solénoïde à l'envers, puis un raisonnement par proportionnalité.",
 "ex-5": "Une boussole soumise à deux champs perpendiculaires : somme vectorielle et trigonométrie.",
 "ex-autotest": "Douze questions courtes pour vérifier que les trois champs sont en place.",
 "t-1": "Vocabulaire du condensateur, énergie stockée, et champ uniforme écrit avec un vecteur unitaire.",
 "t-2": "Deuxième loi de Newton sur un proton, puis règle de la main droite adaptée à une charge positive.",
 "t-3": "Le solénoïde sous toutes ses formes : caractéristiques, faces, définition, calcul, tableau de mesures.",
 "t-4": "Coulomb contre Newton à l'échelle de l'atome, et la comparaison des ordres de grandeur.",
 "t-5": "La masse de la Terre par la gravitation, puis $g$ par le pendule.",
 "t-6": "Unités, main droite sur un fil, calcul de $B$, et influence de la position de la boussole.",
 "t-7": "Caractéristiques de $\\vec{B}$, faces d'un solénoïde, lignes de champ d'un aimant.",
 "t-8": "La formule du solénoïde, puis $k$, $n$, $N$ et les couches à partir d'un tableau.",
 "t-9": "Loi de Coulomb entre deux ions, champ radial, et annulation par symétrie.",
 "t-10": "Le condensateur appliqué à l'électrophorèse : $E = U/d$, $\\vec{F} = q\\vec{E}$, et le sens de migration.",
 "g-1": "Vocabulaire du champ magnétique : un texte à compléter.",
 "g-2": "Vocabulaire de la gravitation : un texte à compléter.",
 "g-3": "Vocabulaire du condensateur, et pourquoi un courant circule malgré l'isolant.",
 "g-4": "Le poids et la loi de Newton donnent la même force.",
 "g-5": "Gravitation contre force électrique, cette fois dans un noyau.",
 "g-6": "La technique du rapport sur une loi en $1/d^{2}$.",
 "g-7": "Le champ de gravitation d'une étoile, et la distance comptée depuis le centre.",
 "g-8": "La formule du pendule, à l'endroit puis à l'envers.",
 "g-9": "L'influence de $g$ sur la période.",
 "g-10": "Tester une proportionnalité avec un carré, et en tirer $g$.",
 "g-11": "Application directe de la formule du fil droit.",
 "g-12": "La formule du fil droit, à l'envers.",
 "g-13": "Un point où deux champs magnétiques s'annulent.",
 "g-14": "Deux fils, et la recherche du point de champ nul.",
 "g-15": "Application directe de la formule du solénoïde.",
 "g-16": "Dimensionner une bobine : densité de spires et nombre de couches.",
 "g-17": "Capacité et énergie stockée.",
 "g-18": "La constante de temps $\\tau = RC$ et la durée du régime transitoire.",
 "g-19": "La force magnétique sur un électron et le rayon de son cercle.",
 "g-20": "Trouver le signe d'une charge à partir de sa trajectoire.",
}
SOL_RETENIR = {
 "sol-1": "Direction, sens, valeur : trois lignes, et la justification « règle de la main droite ». La face Nord est celle vers laquelle pointe $\\vec{B}$.",
 "sol-2": "La conversion $40\\ \\mathrm{cm} = 0{,}40\\ \\mathrm{m}$ est la seule difficulté.",
 "sol-3": "Droite passant par l'origine → proportionnalité → pente $k$ → $n = k/\\mu_0$ → $N = nL$ → spires par couche.",
 "sol-4": "À solénoïde inchangé, $B$ et $I$ sont proportionnels : inutile de repasser par la formule.",
 "sol-5": "La boussole indique le champ **total**. Deux champs perpendiculaires : tangente pour un côté, cosinus ou Pythagore pour l'hypoténuse.",
 "sol-autotest": "Fil en $1/d$, masses et charges en $1/d^{2}$, solénoïde et condensateur : champ uniforme.",
 "sol-t-1": "$R$ et $C$ pour la durée, $\\tfrac{1}{2}CU^{2}$ pour l'énergie, $\\vec{E} = \\dfrac{U}{d}\\,\\vec{i}$ pour le champ, sans $x$.",
 "sol-t-2": "$\\vec{a} = \\dfrac{e}{m}\\vec{E}$ se justifie par la deuxième loi de Newton ; pour un proton, $\\vec{B}$ est à l'opposé du pouce.",
 "sol-t-3": "Les deux points de la dernière question se gagnent en trois phrases : rapports constants, donc $B = kI$ ; or $B = \\mu_0 nI$ ; donc $n = k/\\mu_0$.",
 "sol-t-4": "Comparer des forces, c'est calculer leur **rapport**, puis conclure par une phrase sur ce qui est négligeable.",
 "sol-t-5": "Isoler l'inconnue en lettres avant de remplacer, et convertir les kilomètres en mètres avant de mettre au carré.",
 "sol-t-6": "Le sens de la déviation dépend du côté où est la boussole : toujours refaire la main droite.",
 "sol-t-7": "Des lignes **fléchées**, du Nord vers le Sud à l'extérieur, et une justification écrite pour les faces.",
 "sol-t-8": "Une ligne $B/I$ ajoutée au tableau suffit à prouver la proportionnalité et donne directement $k$.",
 "sol-t-9": "Une fois la force connue, $E = F/\\lvert q\\rvert$. Et deux champs égaux et opposés s'annulent : la symétrie remplace le calcul.",
 "sol-t-10": "Le signe de la charge donne le **sens** de la force, sa valeur absolue donne l'**intensité**.",
 "gsol-1": "Uniforme = lignes parallèles **et** régulièrement espacées.",
 "gsol-2": "Distance $\\times 2$ → force $\\div 4$.",
 "gsol-3": "Aucune charge ne traverse le diélectrique.",
 "gsol-4": "Le poids n'est pas une force de plus : c'est la force de gravitation exercée par la Terre.",
 "gsol-5": "Entre particules chargées, la gravitation est toujours négligeable.",
 "gsol-6": "Quand on ne demande qu'une comparaison, un rapport suffit.",
 "gsol-7": "« Au-dessus de la surface » → ajouter le **rayon**.",
 "gsol-8": "$l = \\dfrac{gT^{2}}{4\\pi^{2}}$ : même manipulation que pour isoler $g$.",
 "gsol-9": "Moins de pesanteur → oscillation plus lente.",
 "gsol-10": "Si $y$ n'est pas proportionnel à $x$, essayer $y^{2}$ : la formule du cours dit quoi tester.",
 "gsol-11": "Le $4\\pi$ et le $2\\pi$ se simplifient : $B = 2 \\times 10^{-7}\\,I/d$.",
 "gsol-12": "$B$ et $d$ s'échangent dans la formule : $d = \\mu_0 I/(2\\pi B)$.",
 "gsol-13": "Champ total nul = deux champs de même valeur et de sens opposés.",
 "gsol-14": "Le point nul est toujours plus proche de la source la plus faible.",
 "gsol-15": "Convertir $L$ en mètres, et ne pas mettre de $2\\pi$.",
 "gsol-16": "$n = B/(\\mu_0 I)$ ; au-delà d'une spire par diamètre de fil, il faut plusieurs couches.",
 "gsol-17": "$C = Q/U$ et $E = \\tfrac{1}{2}CU^{2}$, avec $1\\ \\mathrm{µF} = 10^{-6}\\ \\mathrm{F}$.",
 "gsol-18": "Des ohms multipliés par des farads donnent des secondes ; compter $5\\tau$ pour une charge complète.",
 "gsol-19": "Force perpendiculaire à la vitesse → cercle parcouru à vitesse constante en valeur.",
 "gsol-20": "Retenir **un** cas (proton vers la droite, $\\vec{B}$ entrant → vers le haut) et en déduire tous les autres par inversion.",
}

def box(cls, label, texte):
    """le texte passe par pandoc : les $...$ deviennent des formules, comme dans le .md"""
    inner = pandoc(texte).strip()
    inner = re.sub(r"^<p>", "", inner)
    inner = re.sub(r"</p>$", "", inner)
    return ('<blockquote class="%s"><p><strong>%s</strong> %s</p></blockquote>'
            % (cls, label, inner))

def put_tldr(h, texte):
    """insère l'encadré juste après le titre de la page"""
    m = re.search(r"</h2>", h)
    bx = box("tldr", "Ce que ça fait travailler.", texte)
    return (h[:m.end()] + "\n" + bx + h[m.end():]) if m else bx + h

# ---- accueil
intro = clean(parties.get("__intro__", "") + parties.get("Champs magnétique, gravitationnel et électrique", ""))
intro = intro.split("### Comment utiliser ce document")[0]
intro += """
> **TL;DR.** Tout ce qu'il faut pour comprendre et réussir les **deux tests B** sur les champs : les bases (gravitation, pendule, magnétisme, condensateur, cyclotron), le **cours** officiel sur le champ magnétique, les **deux tests corrigés pas à pas**, et vingt exercices d'entraînement.

### Comment utiliser ce site

- Le **menu de gauche** donne accès à chaque notion, une par page. Le champ de recherche filtre la liste.
- Les touches **←** et **→** (ou les boutons en bas de page) font défiler les pages dans l'ordre.
- Les énoncés et les **solutions** sont sur des pages séparées : cherche d'abord, puis clique sur *Voir la solution*.
- Certaines figures sont **animées**. Il n'y a rien à cliquer, elles tournent en boucle.
- La loi de Coulomb et le champ électrique sont détaillés dans le chapitre [Champ électrique](../champ/cours-champ-electrique.html) ; l'essentiel est rappelé ici en A.7.

> **Par où commencer.**
>
> - Tu découvres le sujet → la rubrique **Les bases**, de A.1 à A.12, puis **Le cours**.
> - Tu as un test bientôt → le tableau de la page **Les tests : mode d'emploi** dit quelle page revoir pour chaque exercice.
> - Tu veux te tester → la rubrique **Les tests**, en temps limité, sans ouvrir les solutions.
> - Tu bloques sur une formule → le **Formulaire**, puis le **lexique** (A.13).
"""
add("accueil", "Pour commencer", "Accueil", H(intro))

# ---- la vidéo du chapitre (hébergée sur YouTube, non répertoriée)
if VIDEO_YT:
    add("video", "Pour commencer", "La vidéo du chapitre", H("""## La vidéo du chapitre

> **TL;DR.** Vingt minutes qui reprennent les trois champs dans l'ordre, avec sept exemples chiffrés.
> Fil directeur : un proton dans un cyclotron, accéléré par un champ électrique, dévié par un champ
> magnétique, et sur lequel la gravitation ne compte pas.

<div class="ytbox"><iframe src="https://www.youtube-nocookie.com/embed/%s" title="Champs magnétique, gravitationnel et électrique — cours complet" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>

Les sept exemples posent les mêmes types de questions que les deux tests, avec **d'autres nombres** :
tu peux donc regarder la vidéo avant de faire les tests, elle n'en donne pas les réponses.

> **À retenir pour les exercices**
>
> - Peser la Lune et mesurer $g$ avec un pendule → test 1, exercice 5.
> - Deux ions dans le sel → test 1, exercice 4, et test 2, liaison Cu–O.
> - Séparer deux couleurs → test 2, séparer les couleurs. Le condensateur → test 1, exercice 1.
> - Le champ d'un fil, puis d'un solénoïde, et l'exploitation d'un tableau → test 1, exercice 3, et tout le devoir du test 2.
> - Le proton du cyclotron → test 1, exercice 2.
""" % VIDEO_YT))

# ---- parties de cours (A, B, E, F) : une page par ## (ou par ### s'il n'y a qu'un ##)
def add_partie(key, group, skip=(), kind="cours"):
    body = parties[key]
    secs = split_on(body, 2)
    head = [b for t, b in secs if t is None]
    secs = [(t, b) for t, b in secs if t is not None]
    if len(secs) <= 1:                        # ex. partie B : on decoupe sur ###
        inner = secs[0] if secs else (None, body)
        sub = [(t, b) for t, b in split_on(inner[1], 3) if t is not None]
        if sub:
            for t, b in sub:
                if t in skip:
                    continue
                add(slug(t), group, t, H("## " + t + "\n" + clean(b)), kind)
            return
    for t, b in secs:
        if t in skip:
            continue
        add(slug(t), group, t, H("## " + t + "\n" + clean(b)), kind)

add_partie("Partie A — Comprendre avant de calculer", "Les bases")
add_partie("Partie B — Le cours", "Le cours")
add_partie("Partie E — Les champs au travail", "Au travail")
add_partie("Partie F — Méthode, erreurs et auto-test", "Méthode", skip=("F.3. Auto-test",))

# ---- exercices : en-tete de la rubrique
G0 = parties["Partie G — Entraînement supplémentaire"]
add("exos-infos", "Exercices", "Mode d'emploi et données", H(clean(split_on(G0, 2)[0][1])), "exo")

def cut(md, marker_level, marker_start):
    """separe enonce / corrige sur un titre dont le texte commence par marker_start"""
    pat = re.compile(r"^#{%d} (%s.*)$" % (marker_level, marker_start), re.M)
    m = pat.search(md)
    if not m:
        return md, ""
    return md[:m.start()], md[m.end():]

# ---- exercices : partie C (ceux du polycopié)
EXO_THEME = {1: "faces et lignes de champ", 2: "champ d'un solénoïde", 3: "B en fonction de I",
             4: "la formule à l'envers", 5: "la boussole déviée"}
for t, b in split_on(parties["Partie C — Exercices"], 3):
    if not t:
        continue
    k = int(t.split()[-1])
    st, so = cut(b, 4, "Corrigé")
    lab = "Exercice %d du cours — %s" % (k, EXO_THEME[k])
    add("ex-%d" % k, "Exercices", lab, H("## %s\n" % lab + clean(st)), "exo", dict(sol="sol-%d" % k))
    add("sol-%d" % k, "Solutions", lab, H("## Corrigé de l'exercice %d du cours\n" % k + clean(so)), "sol",
        dict(exo="ex-%d" % k))

# ---- partie D : les deux tests, un ## par exercice
D = split_on(parties["Partie D — Les deux tests"], 2)
TESTS_REVOIR = """
### Quelle page revoir pour quel exercice ?

| Exercice | Points | À revoir |
|---|---|---|
| Test 1, ex. 1 — le condensateur | 5 | A.8, A.9 |
| Test 1, ex. 2 — la protonthérapie | 4 | A.5, A.9, A.10 |
| Test 1, ex. 3 — le solénoïde | 5 | A.6, A.11, cours 3.3 et 4 |
| Test 1, ex. 4 — des forces dans l'atome | 3,5 | A.2, A.7 |
| Test 1, ex. 5 — peser la Terre | 3,5 | A.2, A.3 |
| Test 2, devoir 1 — Oersted | 4 | A.5, A.6, cours « Oersted » et 3.1 |
| Test 2, devoir 2 — lignes de champ | 1,5 | A.4, A.6, cours 3.3 |
| Test 2, devoir 3 — mesures | 4,5 | A.11, A.12, cours 4 |
| Test 2, liaison Cu–O | 5 | A.7 |
| Test 2, séparer les couleurs | 6,5 | A.8, A.9 |

### Comment s'en servir

1. Lire les pages « à revoir », sans regarder le corrigé.
2. Faire l'exercice sur une feuille, avec la calculatrice et le formulaire.
3. Comparer avec la solution, et **compter ses points** avec le barème.
4. Refaire deux jours plus tard uniquement ce qui était faux.
"""
add("tests-infos", "Les tests", "Les tests : mode d'emploi",
    H("## Les tests : mode d'emploi\n" + clean(D[0][1]) + "\n" + TESTS_REVOIR), "exo")
for k, (t, b) in enumerate([x for x in D if x[0]], 1):
    st, so = cut(b, 3, "Corrigé")
    add("t-%d" % k, "Les tests", t, H("## " + t + "\n" + clean(st)), "exo", dict(sol="sol-t-%d" % k))
    add("sol-t-%d" % k, "Solutions", t, H("## Corrigé — " + t + "\n" + clean(so)), "sol", dict(exo="t-%d" % k))

# ---- auto-test (partie F.3)
F = parties["Partie F — Méthode, erreurs et auto-test"]
f3 = dict((t, b) for t, b in split_on(F, 2) if t)["F.3. Auto-test"]
st, so = cut(f3, 3, "Réponses")
add("ex-autotest", "Exercices", "Auto-test (12 questions)", H("## Auto-test\n" + clean(st)), "exo",
    dict(sol="sol-autotest"))
add("sol-autotest", "Solutions", "Auto-test", H("## Réponses de l'auto-test\n" + clean(so)), "sol",
    dict(exo="ex-autotest"))

# ---- exercices : partie G
FIGMAP = {
    5:  ("25-echelle-forces.svg", "Le même constat que dans l'atome : la force électrique écrase la gravitation."),
    8:  ("anim-01-pendule.svg", "La période ne dépend que de la longueur et de la pesanteur."),
    11: ("anim-03-fil-distance.svg", "Le champ d'un fil diminue en 1/d."),
    18: ("anim-04-charge-condensateur.svg", "Plus RC est grand, plus la charge est lente."),
    20: ("17-proton-zones.svg", "Le cas de référence : un proton dans un champ entrant."),
}
G = parties["Partie G — Entraînement supplémentaire"]
for gt, gb in [(t, b) for t, b in split_on(G, 2) if t]:
    blocks, cur = [], []
    for line in gb.split("\n"):
        if re.match(r"^\*\*\d+\.\*\* ", line):
            if cur:
                blocks.append(cur)
            cur = [line]
        elif cur:
            cur.append(line)
    if cur:
        blocks.append(cur)
    for blk in blocks:
        txt = "\n".join(blk)
        num = int(re.match(r"^\*\*(\d+)\.\*\*", txt).group(1))
        m = re.search(r"^> \*\*Corrigé\.\*\*", txt, re.M)
        enonce, corrige = (txt[:m.start()], txt[m.start():]) if m else (txt, "")
        corrige = re.sub(r"^> ?", "", corrige, flags=re.M).replace("**Corrigé.**", "").strip()
        fig, cap = FIGMAP.get(num, (None, None))
        theme = gt.split(". ", 1)[-1]
        add("g-%d" % num, "Exercices", "%d · %s" % (num, theme),
            H("## Exercice %d\n*%s*\n\n" % (num, theme) + clean(enonce)), "exo",
            dict(sol="gsol-%d" % num))
        add("gsol-%d" % num, "Solutions", "Exercice %d · %s" % (num, theme),
            H("## Corrigé de l'exercice %d\n" % num + clean(corrige)), "sol",
            dict(exo="g-%d" % num, fig=fig, cap=cap))

# ---- formulaire
form = [b for t, b in split_on(src, 2) if t and t.startswith("Formulaire")]
add("formulaire", "Mémo", "Formulaire", H("## Formulaire — récapitulatif\n" + clean(form[0])))

# ---------------------------------------------------------------- assemblage
GROUPORDER = ["Pour commencer", "Les bases", "Le cours", "Au travail", "Méthode",
              "Les tests", "Exercices", "Solutions", "Mémo"]
PAGES.sort(key=lambda p: GROUPORDER.index(p["group"]))
GROUPS = []
for p in PAGES:
    if p["group"] not in GROUPS:
        GROUPS.append(p["group"])

nav = []
for g in GROUPS:
    nav.append('<div class="navgroup"><h3>%s</h3><ul>' % html.escape(g))
    for p in PAGES:
        if p["group"] == g:
            lab = plain(p["title"])
            short = lab if len(lab) <= 46 else lab[:44].rstrip() + "…"
            nav.append('<li><a href="#%s" data-id="%s" title="%s">%s</a></li>'
                       % (p["id"], p["id"], html.escape(lab), html.escape(short)))
    nav.append("</ul></div>")
nav = "\n".join(nav)

panes = []
for i, p in enumerate(PAGES):
    extra_top, extra_bot = "", ""
    if p["kind"] == "sol" and p["extra"].get("fig"):
        extra_top = ('<figure class="solfig">%s<figcaption>%s</figcaption></figure>'
                     % (inline_svg(p["extra"]["fig"]), html.escape(p["extra"]["cap"] or "")))
    if p["kind"] == "exo" and p["extra"].get("sol"):
        extra_bot = ('<p class="solbtn"><a class="btn" href="#%s">Voir la solution &rarr;</a></p>'
                     % p["extra"]["sol"])
    if p["kind"] == "sol" and p["extra"].get("exo"):
        extra_bot = ('<p class="solbtn"><a class="btn ghost" href="#%s">&larr; Revenir à l\'énoncé</a></p>'
                     % p["extra"]["exo"])
    body = p["html"]
    if p["id"] in EXO_TLDR:
        body = put_tldr(body, EXO_TLDR[p["id"]])
    if p["id"] in SOL_RETENIR:
        body += "\n" + box("pourexos", "À retenir.", SOL_RETENIR[p["id"]])
    panes.append('<section class="pane %s" id="%s" data-n="%d">\n%s\n%s\n%s\n</section>'
                 % (p["kind"], p["id"], i + 1, extra_top, body, extra_bot))
panes = "\n".join(panes)

# les titres générés par pandoc peuvent collisionner (deux « Exercice 5 ») : on désambiguïse
_seen = set()
def _uniq_head(m):
    pre, hid = m.group(1), m.group(2)
    if hid in _seen:
        k = 2
        while "%s-%d" % (hid, k) in _seen:
            k += 1
        hid = "%s-%d" % (hid, k)
    _seen.add(hid)
    return '%sid="%s"' % (pre, hid)
panes = re.sub(r'(<h[1-4] )id="([^"]+)"', _uniq_head, panes)

# ---- version texte (ia/) et consignes des boutons « pour une IA »
def pour_ia(p):
    md, e = p["md"], p["extra"]
    if p["id"] in EXO_TLDR:
        md += "\n\n**Ce que ça fait travailler.** " + EXO_TLDR[p["id"]]
    if p["kind"] == "sol" and e.get("fig"):
        md += "\n\n![%s](figures/%s)" % (e["cap"] or "", e["fig"])
    if p["id"] in SOL_RETENIR:
        md += "\n\n**À retenir.** " + SOL_RETENIR[p["id"]]
    lie = ([("Corrigé", e["sol"])] if e.get("sol") else []) + ([("Énoncé", e["exo"])] if e.get("exo") else [])
    return dict(id=p["id"], group=p["group"], title=plain(p["title"]), kind=p["kind"], md=md, lie=lie)
POUR_IA = (ROOT, os.path.basename(OUT), "Champs magnétique, gravitationnel et électrique", "physique", [pour_ia(p) for p in PAGES])
CONSIGNES, JSONLD = ia.publie(*POUR_IA), ia.jsonld_chapitre(*POUR_IA)

tpl = open(os.path.join(ROOT, "site-template.html"), encoding="utf-8").read()
out = (tpl.replace("<!--NAV-->", nav).replace("<!--PANES-->", panes)
          .replace("<!--NPAGES-->", str(len(PAGES)))
          .replace("<!--CONSIGNES-->", CONSIGNES).replace("<!--JSONLD-->", JSONLD)
          .replace("<!--IA-->", ia.adresse(ROOT, "ia/")))

if KATEX:
    out = out.replace("<!--KATEXCSS-->", "<style>\n" + open(KCSS, encoding="utf-8").read() + "\n</style>")
    js = r"""
const katex = require(process.argv[2]);
const fs = require('fs');
let h = fs.readFileSync(process.argv[3], 'utf8');
let n = 0, bad = [];
const unesc = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"')
                    .replace(/&#39;/g, "'").replace(/&amp;/g, '&');
const run = (re, display) => {
  h = h.replace(re, (m, tex) => {
    n++;
    try {
      return katex.renderToString(unesc(tex), {displayMode: display, throwOnError: true, strict: false});
    } catch (e) {
      bad.push(unesc(tex).slice(0, 60) + '  ->  ' + e.message.slice(0, 90));
      return katex.renderToString(unesc(tex), {displayMode: display, throwOnError: false, strict: false});
    }
  });
};
run(/<span\s+class="math display">([\s\S]*?)<\/span>/g, true);
run(/<span\s+class="math inline">([\s\S]*?)<\/span>/g, false);
fs.writeFileSync(process.argv[3], h);
console.error(JSON.stringify({rendered: n, errors: bad}));
"""
    tmp = tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8")
    tmp.write(js); tmp.close()
    open(OUT, "w", encoding="utf-8").write(out)
    r = subprocess.run(["node", tmp.name, KJS, OUT], capture_output=True, text=True)
    os.unlink(tmp.name)
    if r.returncode:
        sys.exit("node/katex: " + r.stderr)
    import json
    info = json.loads(r.stderr.strip().split("\n")[-1])
    print("KaTeX : %d formules rendues" % info["rendered"])
    for e in info["errors"]:
        print("   ! " + e)
else:
    out = out.replace("<!--KATEXCSS-->", "")
    open(OUT, "w", encoding="utf-8").write(out)
    print("KaTeX indisponible : rendu MathML")
print("%s : %d pages, %.0f Ko" % (os.path.basename(OUT), len(PAGES), os.path.getsize(OUT) / 1024))
