# -*- coding: utf-8 -*-
"""Version « lisible par une IA » d'un chapitre, commune à tous les build-site.py.

La page cours-<chapitre>.html pèse plusieurs mégaoctets (dessins, formules rendues) et ses pages
ne se distinguent que par un #ancre, que le navigateur n'envoie jamais au serveur : une IA à qui
l'on donne ce lien n'en lit qu'un morceau, et pas forcément le bon. On publie donc, à côté :

  ia/<page>.html   une petite page de texte par page du cours : formules en LaTeX entre $…$,
                   figures remplacées par leur description ; c'est le lien à donner à une IA
  ia/index.html    la liste de ces pages, avec l'ancre correspondante

et on fournit aux boutons « pour une IA » la consigne prête à coller de chaque page, ainsi que la
question courte passée dans l'adresse de Gemini. Les données JSON-LD (schema.org) décrivent le tout.
"""
import glob, html, json, os, re, subprocess

SITE = "https://owulveryck.github.io/eelm/"
DEPOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ELEVE = "élève de S6 à l'École européenne, section française"
CONTEXTE = {
    "cours": "C'est une page de cours. L'élève cherche sans doute une explication plus simple, "
             "pas à pas, avec un exemple, en gardant les notations du cours.",
    "exo": "C'est un énoncé. Pour apprendre, l'élève a d'abord besoin d'indices, "
           "puis d'une correction de sa propre réponse, plutôt que de la solution toute faite.",
    "sol": "C'est un corrigé. L'élève cherche sans doute à comprendre pourquoi chaque étape est "
           "faite et comment on choisit la formule.",
}
DEMANDE = {
    "cours": "Explique-moi cette page avec des mots simples, étape par étape, avec un exemple. "
             "Garde les notations et les formules de mon cours. À la fin, pose-moi une question "
             "pour vérifier que j'ai compris.",
    "exo": "Aide-moi à faire cet exercice sans me donner la réponse : donne-moi un premier indice, "
           "laisse-moi essayer, puis corrige ce que je propose.",
    "sol": "Explique-moi ce corrigé étape par étape : pourquoi on fait chaque étape, et comment on "
           "sait quelle formule choisir.",
}

def adresse(root, chemin=""):
    return SITE + os.path.relpath(root, DEPOT).replace(os.sep, "/") + "/" + chemin

def titre_svg(chemin):
    m = re.search(r"<title>(.*?)</title>", open(chemin, encoding="utf-8").read(), re.S)
    return html.unescape(m.group(1).strip()) if m else ""

def texte(md, root):
    """le Markdown d'une page, sans rien qui demande de voir la page"""
    def fig(m):
        leg, nom = m.group(1).replace("**Animation.**", "Animation :").strip(), m.group(2)
        ch = os.path.join(root, "figures", nom)
        t = titre_svg(ch) if os.path.exists(ch) else ""
        d = leg if not t or t.lower() in leg.lower() else (leg.rstrip(".") + ". Le schéma montre : " + t if leg else t)
        return "[Figure — %s (image : %s)]" % (d.rstrip("."), adresse(root, "figures/" + nom))
    md = re.sub(r"!\[((?:[^\[\]]|\[[^\]]*\])*)\]\(figures/([^)\s]+)\)(?:\{[^}]*\})?", fig, md)
    md = re.sub(r'<div class="ytbox">.*?/embed/([\w-]+)".*?</div>', r"Vidéo : https://youtu.be/\1", md, flags=re.S)
    # liens relatifs -> adresses complètes
    def lien(m):
        return "](%s)" % (m.group(1) if re.match(r"https?:", m.group(1)) else
                          SITE + os.path.relpath(os.path.normpath(os.path.join(root, m.group(1))), DEPOT).replace(os.sep, "/"))
    return re.sub(r"\]\(([^)#\s]+)\)", lien, md).strip()

def en_html(md):
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--wrap=none", "--katex"],
                       input=md, capture_output=True, text=True, check=True)
    h = re.sub(r'<span class="math inline">(.*?)</span>', r"$\1$", r.stdout, flags=re.S)
    return re.sub(r'<span class="math display">(.*?)</span>', r"$$\1$$", h, flags=re.S)

TYPE = {"cours": "Cours", "exo": "Exercice", "sol": "Corrigé"}

def js(o):
    """JSON sans danger à l'intérieur d'une balise <script>"""
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\u0021--")

def fiche(nom, url, matiere, sorte, **plus):
    """description schema.org d'une ressource pédagogique"""
    d = {"@context": "https://schema.org", "@type": "LearningResource", "name": nom, "url": url,
         "inLanguage": "fr", "educationalLevel": "S6 (École européenne, section française)",
         "learningResourceType": sorte, "about": matiere, "isAccessibleForFree": True,
         "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/"}
    d.update(plus)
    return d

def jsonld_chapitre(root, cours, chapitre, matiere, pages):
    """fiche du chapitre, pour la page illustrée ; les vidéos sont lues dans les pages"""
    vid = [{"@type": "VideoObject", "name": "%s — %s" % (chapitre, p["title"]), "inLanguage": "fr",
            "url": "https://youtu.be/" + v, "embedUrl": "https://www.youtube-nocookie.com/embed/" + v,
            "thumbnailUrl": "https://i.ytimg.com/vi/%s/hqdefault.jpg" % v}
           for p in pages for v in re.findall(r"/embed/([\w-]+)", p["md"])]
    return js(fiche(chapitre, adresse(root, cours), matiere, ["Cours", "Exercices corrigés"],
                    encoding={"@type": "MediaObject", "encodingFormat": "text/html",
                              "name": "Version texte, page par page", "contentUrl": adresse(root, "ia/index.html")},
                    **({"video": vid} if vid else {})))

GABARIT = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titre)s — %(chapitre)s</title>
<link rel="canonical" href="%(page)s">
<script type="application/ld+json">%(jsonld)s</script>
<style>body{max-width:760px;margin:24px auto;padding:0 18px;font:17px/1.6 Georgia,serif;color:#1d1d20}
table{border-collapse:collapse}th,td{border:1px solid #ccc;padding:5px 9px}
blockquote{margin:16px 0;padding:4px 16px;border-left:4px solid #ee7d23;background:#fbf7ef}
.note{font:14px/1.5 sans-serif;color:#55606e;border:1px solid #ddd;padding:8px 14px}</style>
</head>
<body>
<div class="note">
<p>Version texte d'une page de cours, faite pour être lue par un assistant IA. Les formules sont en LaTeX entre $…$ et les figures sont décrites.</p>
<p>Chapitre : %(chapitre)s. Lecteur : %(eleve)s. %(contexte)s</p>
<p>Page illustrée : <a href="%(page)s">%(page)s</a>%(liens)s</p>
</div>
%(corps)s
</body>
</html>
"""

def publie(root, cours, chapitre, matiere, pages):
    """écrit ia/*.html et renvoie le JSON {page: [consigne à coller, question courte]} des boutons.
    pages : liste de dict(id, group, title, kind, md, lie=[(libellé, id)])"""
    dossier = os.path.join(root, "ia")
    os.makedirs(dossier, exist_ok=True)
    garder, consignes, liste = {"index.html"}, {}, []
    textes = [texte(p["md"], root) for p in pages]
    sep = "\n\nFINDEPAGE\n\n"                       # un seul appel à pandoc pour tout le chapitre
    corps = en_html(sep.join(textes)).split("<p>FINDEPAGE</p>")
    assert len(corps) == len(pages), "découpage des pages texte"
    for p, md, co in zip(pages, textes, corps):
        url, page = adresse(root, "ia/%s.html" % p["id"]), adresse(root, "%s#%s" % (cours, p["id"]))
        lies = "".join(' · %s : <a href="%s.html">%s</a>'
                       % (html.escape(lab), i, adresse(root, "ia/%s.html" % i)) for lab, i in p["lie"])
        nom = p["id"] + ".html"
        garder.add(nom)
        open(os.path.join(dossier, nom), "w", encoding="utf-8").write(GABARIT % dict(
            titre=html.escape(p["title"]), chapitre=html.escape(chapitre), page=page, liens=lies,
            jsonld=js(fiche(p["title"], url, matiere, TYPE[p["kind"]], mainEntityOfPage=page,
                            isPartOf={"@type": "LearningResource", "name": chapitre,
                                      "url": adresse(root, cours)})),
            eleve=html.escape(ELEVE), contexte=html.escape(CONTEXTE[p["kind"]]), corps=co.strip()))
        verif = "".join("\n(%s du cours, pour vérifier ta réponse sans me la dévoiler : %s)"
                        % (lab, adresse(root, "ia/%s.html" % i)) for lab, i in p["lie"] if p["kind"] == "exo")
        court = ("Je suis %s, en %s. Voici le lien d'une page de mon cours, « %s » (chapitre « %s ») : %s\n%s"
                 % (ELEVE, matiere, p["title"], chapitre, url, DEMANDE[p["kind"]]))
        complet = ("Je suis %s, en %s. Voici une page de mon cours, chapitre « %s ».\n\n%s%s\n\n"
                              "Adresse de la page : %s\n\n--- début de la page ---\n\n%s\n\n--- fin de la page ---\n\n"
                              "Ma question : " % (ELEVE, matiere, chapitre, DEMANDE[p["kind"]], verif, url, md))
        consignes[p["id"]] = [complet, court]
        liste.append((p["group"], p["title"], p["id"]))
    for f in glob.glob(os.path.join(dossier, "*.html")):    # pages d'une génération précédente
        if os.path.basename(f) not in garder:
            os.remove(f)
    blocs, g0 = [], None
    for g, t, i in liste:
        if g != g0:
            blocs.append("%s<h2>%s</h2><ul>" % ("</ul>" if g0 else "", html.escape(g)))
            g0 = g
        blocs.append('<li><a href="%s.html">%s</a> (ancre #%s)</li>' % (i, html.escape(t), i))
    open(os.path.join(dossier, "index.html"), "w", encoding="utf-8").write(GABARIT % dict(
        jsonld=js(fiche(chapitre + " — version texte", adresse(root, "ia/index.html"), matiere, "Cours",
                        hasPart=[{"@type": "LearningResource", "name": t, "url": adresse(root, "ia/%s.html" % i)}
                                 for _, t, i in liste])),
        titre="Version texte", chapitre=html.escape(chapitre), page=adresse(root, cours), liens="",
        eleve=html.escape(ELEVE), contexte="Une page de texte par page du cours. Si l'élève a donné un "
        "lien de la forme %s#ancre, ouvrir ici la page qui porte cette ancre." % cours,
        corps="<h1>%s</h1>\n%s</ul>" % (html.escape(chapitre), "\n".join(blocs))))
    return js(consignes)
