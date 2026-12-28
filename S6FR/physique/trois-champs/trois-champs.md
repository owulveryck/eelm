---
title: "Champs magnétique, gravitationnel et électrique"
subtitle: "Physique – S6 · Chapitre : Champs · avec deux tests B corrigés"
author: "École européenne Jacques Delors"
date: "2026–2027"
lang: fr
---

# Champs magnétique, gravitationnel et électrique

> **Physique – S6** · Chapitre : *Champs* · Sujet : *Champ magnétique*, et révision des trois champs
> École européenne Jacques Delors — 2026-2027

*La partie B est la transcription du polycopié « Champ magnétique ». Les annotations portées à la main sur le scan sont reprises en **note manuscrite**. Les figures ont été redessinées en SVG ; les photos de matériel ne sont pas reproduites.*

### Comment utiliser ce document

Le polycopié ne parle que du champ **magnétique**, alors que les tests B mélangent les **trois** champs du semestre. Ce document comble l'écart :

- la **partie A** explique tout ce que les tests supposent connu : la gravitation, le pendule, le condensateur, le mouvement d'un proton, et bien sûr le magnétisme ;
- la **partie B** est le cours, avec des encadrés **« En clair »** ;
- la **partie C** corrige les cinq exercices du polycopié ;
- la **partie D** reprend les **deux tests**, exercice par exercice, avec un corrigé détaillé ;
- les **parties E, F et G** donnent des applications, une méthode et vingt exercices d'entraînement.

La loi de Coulomb et le champ $E = U/d$ sont détaillés dans le chapitre [Champ électrique](../champ/cours-champ-electrique.html) ; ils sont rappelés ici en A.7.

---

# Partie A — Comprendre avant de calculer

## A.1. Trois champs, une seule idée

> **TL;DR.** Un champ, c'est ce qu'une source installe **partout autour d'elle**, et qui agit sur ce qu'on y place. Une masse crée un champ de gravitation, une charge un champ électrique, un courant ou un aimant un champ magnétique.

La Terre attire une pomme sans la toucher. Une règle frottée attire un bout de papier sans le toucher. Un aimant fait tourner une boussole sans la toucher. Ces trois actions à distance se décrivent avec le même raisonnement, en deux temps :

1. une **source** modifie l'espace autour d'elle : elle y crée un **champ** ;
2. un objet placé dans ce champ subit une **force**, à condition d'être « sensible » à ce champ.

![Les trois champs du semestre : leur source, leurs lignes, et ce sur quoi ils agissent.](figures/01-trois-champs.svg)

| | Gravitation | Électricité | Magnétisme |
|---|---|---|---|
| Source | une masse $M$ | une charge $Q$ | un courant $I$, un aimant |
| Symbole du champ | $\vec{g}$ | $\vec{E}$ | $\vec{B}$ |
| Unité | $\mathrm{N\,kg^{-1}}$ (ou $\mathrm{m\,s^{-2}}$) | $\mathrm{V\,m^{-1}}$ (ou $\mathrm{N\,C^{-1}}$) | tesla, $\mathrm{T}$ |
| Agit sur | une masse $m$ | une charge $q$ | un aimant, un courant, une charge **en mouvement** |
| Force | $\vec{P} = m\,\vec{g}$ | $\vec{F} = q\,\vec{E}$ | $F = \lvert q \rvert\,v\,B$ (si $\vec{v} \perp \vec{B}$) |
| Lignes de champ | vers la masse | du $\oplus$ vers le $\ominus$ | en **boucles fermées** |
| Champ uniforme | près du sol | entre deux plaques | dans un solénoïde |

La dernière ligne est la plus utile aux tests : **chaque champ a sa situation où il est uniforme**, c'est-à-dire où le vecteur est le même partout. C'est là que les calculs sont simples.

> **À retenir.** Un vecteur se décrit toujours par trois caractéristiques : sa **direction** (une droite), son **sens** (de quel côté on va sur cette droite) et sa **valeur** (un nombre positif avec une unité). « Donner les caractéristiques du champ », dans un test, c'est donner ces trois-là.

> **À retenir pour les exercices**
>
> - Source → champ → force : toujours dans cet ordre.
> - « Caractéristiques d'un vecteur » = **direction, sens, valeur**. Une réponse qui n'en donne que deux perd un tiers des points.
> - **Uniforme** = même direction, même sens **et** même valeur en tout point ; les lignes de champ sont alors parallèles et régulièrement espacées.
> - Lignes serrées = champ intense, et cela pour les trois champs.

## A.2. La gravitation, et comment peser la Terre

> **TL;DR.** Deux masses s'attirent avec une force $F = G\,m_1 m_2/d^{2}$. Le poids d'un objet n'est rien d'autre que cette force, exercée par la Terre. En écrivant que les deux formules donnent la même chose, on trouve la masse de la Terre.

### La loi de Newton

Deux objets de masses $m_1$ et $m_2$, dont les centres sont distants de $d$, s'attirent avec une force de valeur :

$$F = G\,\frac{m_1 \times m_2}{d^{2}} \qquad \text{avec} \qquad G = 6{,}67 \times 10^{-11}\ \mathrm{N\,m^{2}\,kg^{-2}}$$

> **En clair.** Plus les masses sont grandes, plus la force est grande ; plus elles sont loin, plus elle est faible, et **avec un carré** : deux fois plus loin, quatre fois moins.
> C'est exactement la forme de la loi de Coulomb, où les charges remplacent les masses et $k$ remplace $G$. Mais $G$ est minuscule : il faut au moins une masse de la taille d'une planète pour que la force se sente.
> L'unité de $G$ s'écrit aussi $\mathrm{m^{3}\,kg^{-1}\,s^{-2}}$ : c'est la même, puisque $1\ \mathrm{N} = 1\ \mathrm{kg\,m\,s^{-2}}$.

### Le champ de gravitation

Comme pour le champ électrique, on divise la force par la grandeur de l'objet posé, ici sa masse :

$$g = \frac{F}{m} = G\,\frac{M}{d^{2}}$$

La masse $m$ a disparu : le champ ne dépend que de la planète et de la distance **au centre** de la planète.

![De loin, le champ de la Terre est radial et centripète. Vu de près, sur quelques kilomètres, il est pratiquement uniforme.](figures/02-champ-gravitation.svg)

### Peser la Terre

Au niveau du sol, la distance au centre est le rayon $R_T$ de la Terre. On peut écrire la même force de deux façons :

![Le poids et la force de Newton sont une seule et même force : on peut donc égaler les deux expressions.](figures/03-peser-la-terre.svg)

$$m\,g_0 = G\,\frac{M_T\,m}{R_T^{2}} \qquad \text{donc} \qquad M_T = \frac{g_0\,R_T^{2}}{G}$$

> **En clair.** On ne met pas la Terre sur une balance. On mesure le poids $P$ d'un objet et sa masse $m$, ce qui donne $g_0 = P/m$ ; on connaît le rayon de la Terre et $G$ ; il ne reste qu'une inconnue, $M_T$. C'est une question du test 1.

> **Exemple résolu — la masse de la Lune.**
> *Sur la Lune, $g = 1{,}62\ \mathrm{N\,kg^{-1}}$ et le rayon vaut $1{,}74 \times 10^{6}\ \mathrm{m}$.*
> $$M = \frac{g\,R^{2}}{G} = \frac{1{,}62 \times (1{,}74 \times 10^{6})^{2}}{6{,}67 \times 10^{-11}} = 7{,}35 \times 10^{22}\ \mathrm{kg}$$

> **À retenir pour les exercices**
>
> - $F = G\,\dfrac{m_1 m_2}{d^{2}}$, toujours **attractive** ; $d$ se compte entre les **centres**, en **mètres**.
> - $g = G\,\dfrac{M}{d^{2}}$, et au sol $M_T = \dfrac{g_0 R_T^{2}}{G}$.
> - Piège classique : $R_T$ est souvent donné en **kilomètres**. $6{,}371 \times 10^{3}\ \mathrm{km} = 6{,}371 \times 10^{6}\ \mathrm{m}$, **avant** de mettre au carré.
> - Ne pas confondre $G$ (constante universelle, la même partout) et $g$ (le champ, qui dépend de l'endroit).

## A.3. Le pendule : mesurer $g$ avec une ficelle

> **TL;DR.** La période d'un pendule ne dépend que de sa longueur et de la pesanteur : $T = 2\pi\sqrt{l/g}$. En la retournant, on obtient $g = 4\pi^{2}l/T^{2}$ : un fil, un poids et un chronomètre suffisent.

Un pendule simple, c'est une petite masse au bout d'un fil. La **période** $T$ est la durée d'un aller-retour **complet** : de la gauche à la droite, puis retour à gauche.

![**Animation.** Un pendule simple. La période ne dépend ni de la masse, ni de l'amplitude tant qu'elle reste petite.](figures/anim-01-pendule.svg)

$$T = 2\pi\sqrt{\frac{l}{g}}$$

### Isoler $g$, pas à pas

$g$ est sous une racine et au dénominateur. On procède dans l'ordre :

1. on met **tout** au carré : $T^{2} = 4\pi^{2}\,\dfrac{l}{g}$ ;
2. on multiplie par $g$ : $g\,T^{2} = 4\pi^{2}\,l$ ;
3. on divise par $T^{2}$ :

$$g = \frac{4\pi^{2}\,l}{T^{2}}$$

> **Astuce.** Vérifie avec les unités : $l$ en mètres divisé par $T^{2}$ en secondes au carré donne des $\mathrm{m\,s^{-2}}$. C'est bien l'unité de $g$. Si tu trouves autre chose, tu t'es trompé en isolant.

### Pourquoi répéter la mesure dix fois ?

Ton doigt ne part jamais exactement au bon moment. Une fois tu mesures un peu trop, une fois un peu trop peu. En faisant la **moyenne**, ces petits écarts se compensent en grande partie :

$$T_{\mathrm{moy}} = \frac{T_1 + T_2 + \dots + T_N}{N}$$

> **À retenir pour les exercices**
>
> - $T = 2\pi\sqrt{l/g}$, d'où $g = \dfrac{4\pi^{2}l}{T^{2}}$ ; $l$ en **mètres**, $T$ en **secondes**.
> - Le facteur 2 et le $\pi$ sont eux aussi mis au carré : $(2\pi)^{2} = 4\pi^{2} \approx 39{,}5$.
> - Moyenne = somme divisée par le **nombre de mesures**. On garde un chiffre de plus pendant le calcul, on arrondit à la fin.
> - Repère : un pendule d'un mètre bat presque exactement avec une période de deux secondes.

## A.4. Aimants, boussoles et champ magnétique

> **TL;DR.** Un aimant a deux pôles inséparables, Nord et Sud. Il crée un champ magnétique $\vec{B}$ dont les lignes **sortent du Nord et rentrent par le Sud**. Une boussole est un petit aimant qui s'aligne sur $\vec{B}$ : c'est le détecteur de champ le plus simple.

### Les pôles

Deux pôles de **même nom se repoussent**, deux pôles de **noms opposés s'attirent**. Et si on casse un aimant en deux, on n'obtient pas un Nord et un Sud séparés, mais **deux aimants complets**. Un pôle isolé n'existe pas : c'est la grande différence avec les charges électriques.

### Les lignes de champ

![Lignes de champ d'un aimant droit. À l'extérieur elles vont du Nord vers le Sud.](figures/04-aimant-droit.svg)

- En chaque point, le vecteur $\vec{B}$ est **tangent** à la ligne et va dans le sens des flèches.
- Elles ne se croisent **jamais**.
- Elles sont **serrées** près des pôles : c'est là que le champ est le plus intense.
- Elles se referment à l'intérieur de l'aimant, du Sud vers le Nord : ce sont des **boucles**.

### La boussole et la Terre

L'aiguille d'une boussole est un aimant léger qui pivote. **Son pôle Nord pointe dans le sens de $\vec{B}$.** Sans autre aimant à proximité, elle suit le champ de la Terre et indique le Nord.

![La Terre se comporte comme un grand aimant.](figures/05-champ-terrestre.svg)

> **Une bizarrerie à connaître.** Le Nord de la boussole est attiré par le Nord géographique. Or ce sont les pôles opposés qui s'attirent : il y a donc, près du Nord géographique, un pôle **Sud** magnétique.

> **À retenir pour les exercices**
>
> - Dessiner deux lignes de champ autour d'un aimant : deux courbes **fléchées, qui partent du N et arrivent au S**, sans se croiser. Sans flèches, la question n'est pas complète.
> - Le Nord de l'aiguille indique le sens de $\vec{B}$ **à l'endroit où elle se trouve**.
> - Le champ terrestre vaut quelques $10^{-5}\ \mathrm{T}$ ; sa composante horizontale, environ $2 \times 10^{-5}\ \mathrm{T}$.
> - S'il y a plusieurs champs, la boussole suit leur **somme vectorielle**.

## A.5. Mesurer $\vec{B}$ : le tesla et la sonde de Hall

> **TL;DR.** La valeur du champ magnétique se mesure en **teslas** (T), avec un **teslamètre** équipé d'une **sonde à effet Hall**. Cette question de vocabulaire figure dans les deux tests.

| Situation | Valeur de $B$ |
|---|---|
| champ terrestre | $\approx 5 \times 10^{-5}\ \mathrm{T}$ (50 µT) |
| à 1 cm d'un fil parcouru par 2,5 A | $5 \times 10^{-5}\ \mathrm{T}$ |
| dans le solénoïde du TP (4 A) | $2{,}5 \times 10^{-3}\ \mathrm{T}$ (2,5 mT) |
| près d'un petit aimant | $\approx 10^{-2}$ à $10^{-1}\ \mathrm{T}$ |
| dans un appareil d'IRM, ou un cyclotron | 1,5 à 3 T |

Un tesla est donc une **grande** unité. On rencontre surtout des millitesla ($1\ \mathrm{mT} = 10^{-3}\ \mathrm{T}$) et des microtesla ($1\ \mathrm{µT} = 10^{-6}\ \mathrm{T}$).

### Comment marche la sonde ?

Dans la pointe de la sonde circule un petit courant. Le champ magnétique dévie les charges qui le composent vers un bord de la plaquette : une petite tension apparaît entre les deux bords. Plus $B$ est grand, plus cette tension est grande ; l'appareil la convertit en teslas. C'est l'**effet Hall**.

> **Attention au vocabulaire des énoncés.** Les sujets parlent de « flux magnétique $B$ » ou de « densité de flux magnétique » : ce sont des traductions de l'anglais *magnetic flux density*. Dans tous les cas, il s'agit de **$B$, la valeur du champ magnétique, en teslas**. (Le vrai « flux », noté $\Phi$, est une autre grandeur, en webers ; elle n'intervient pas ici.)

> **À retenir pour les exercices**
>
> - Unité de $B$ : le **tesla**, symbole **T**. « USI » veut dire « unité du système international » : pour $B$, c'est donc le tesla.
> - Appareil : le **teslamètre**. Capteur : la **sonde à effet Hall**.
> - $1\ \mathrm{mT} = 10^{-3}\ \mathrm{T}$ et $1\ \mathrm{µT} = 10^{-6}\ \mathrm{T}$ : convertir avant tout calcul.
> - « Flux magnétique $B$ » dans un énoncé = champ magnétique $B$.

## A.6. La règle de la main droite

> **TL;DR.** Un seul geste pour trouver le sens de $\vec{B}$. Pour un **fil** : pouce = courant, doigts = champ. Pour une **bobine** : doigts = courant, pouce = champ. C'est le même geste, on échange les rôles.

### D'abord, dessiner en trois dimensions

Le champ magnétique sort souvent du plan de la feuille. On le note :

![Un vecteur qui sort de la feuille, un vecteur qui y entre.](figures/07-symboles.svg)

> **Moyen mnémotechnique.** Pense à une flèche d'archer. Si elle vient vers toi, tu vois sa **pointe** : $\odot$. Si elle s'éloigne, tu vois ses **plumes** en croix : $\otimes$.

### Cas 1 : un fil droit

![Pour un fil : le pouce suit le courant, les doigts s'enroulent dans le sens du champ.](figures/06-main-droite-fil.svg)

Les lignes de champ sont des **cercles centrés sur le fil**. Le pouce donne le courant, les doigts donnent le sens de rotation. En un point, $\vec{B}$ est la **tangente** au cercle.

### Cas 2 : une boucle ou un solénoïde

On enroule les doigts dans le sens du **courant**, et le **pouce** tendu donne le sens de $\vec{B}$ à l'intérieur. Le pouce désigne aussi la **face Nord**.

![Sur les brins de devant, le courant monte : les doigts montent devant, le pouce pointe vers la gauche. La face Nord est à gauche.](figures/12-solenoide-faces.svg)

> **Astuce pour vérifier.** Place-toi face à une extrémité et regarde tourner le courant. Sens **antihoraire** : c'est une face **Nord**. Sens **horaire** : c'est une face **Sud**.

> **Méthode pour le schéma du test.** Le dessin du solénoïde est le même dans les deux tests. Il faut suivre le fil avec le doigt : le courant arrive par la borne de droite, **monte** dans le brin de **devant**, passe par-dessus, redescend derrière. Doigts vers le haut devant, vers l'arrière au sommet : le pouce de la main droite pointe vers la **gauche**.

> **À retenir pour les exercices**
>
> - Fil : **pouce = $I$**, doigts = $\vec{B}$. Bobine : **doigts = $I$**, pouce = $\vec{B}$.
> - Toujours la main **droite**, et toujours le sens **conventionnel** du courant (du $+$ vers le $-$).
> - Le pouce sort par la face **Nord** ; le courant y tourne dans le sens **antihoraire** quand on la regarde de face.
> - $\odot$ sort de la feuille, $\otimes$ y entre.
> - Justifier par écrit : « d'après la règle de la main droite ». La justification est notée.

## A.7. Rappel express : le champ électrique

> **TL;DR.** Trois formules du chapitre précédent servent directement aux tests : la loi de Coulomb $F = k\lvert Qq\rvert/r^{2}$, le champ d'une charge ponctuelle $E = k\lvert Q\rvert/r^{2}$, et le champ entre deux plaques $E = U/d$.

$$F = k\,\frac{\lvert Q \rvert\,\lvert q \rvert}{r^{2}} \qquad E = \frac{F}{\lvert q \rvert} = k\,\frac{\lvert Q \rvert}{r^{2}} \qquad k = \frac{1}{4\pi\varepsilon_0} \approx 9{,}0 \times 10^{9}\ \mathrm{N\,m^{2}\,C^{-2}}$$

| Situation | Champ | Forme |
|---|---|---|
| charge ponctuelle $Q > 0$ | $E = k\lvert Q\rvert/r^{2}$ | radial, **centrifuge** (s'éloigne) |
| charge ponctuelle $Q < 0$ | $E = k\lvert Q\rvert/r^{2}$ | radial, **centripète** (se rapproche) |
| deux plaques sous tension $U$ | $E = U/d$ | **uniforme**, perpendiculaire aux plaques, de $\oplus$ vers $\ominus$ |

### Les ions portent des charges entières

Un ion a perdu ou gagné un nombre **entier** d'électrons. L'exposant de sa formule donne sa charge :

| Ion | Charge |
|---|---|
| cuivrique $\mathrm{Cu^{2+}}$ | $+2e = +3{,}204 \times 10^{-19}\ \mathrm{C}$ |
| permanganate $\mathrm{MnO_4^{-}}$ | $-e = -1{,}602 \times 10^{-19}\ \mathrm{C}$ |
| sulfate $\mathrm{SO_4^{2-}}$ | $-2e$ |
| proton $\mathrm{H^{+}}$ | $+e$ |

> **À retenir pour les exercices**
>
> - Avec 4 chiffres significatifs : $e = 1{,}602 \times 10^{-19}\ \mathrm{C}$ et $\varepsilon_0 = 8{,}854 \times 10^{-12}\ \mathrm{F\,m^{-1}}$.
> - $1\ \mathrm{pm} = 10^{-12}\ \mathrm{m}$ (picomètre) et $1\ \mathrm{nm} = 10^{-9}\ \mathrm{m}$.
> - Signes opposés → force **attractive** ; mêmes signes → **répulsive**.
> - Si on connaît déjà la force, le champ s'obtient en une ligne : $E = F/\lvert q\rvert$.
> - Deux champs de même valeur et de sens opposés s'**annulent** : raisonner par symétrie évite tout calcul.

## A.8. Le condensateur

> **TL;DR.** Deux plaques conductrices séparées par un isolant (le **diélectrique**) : c'est un condensateur. Il emmagasine de l'énergie, $E = \tfrac{1}{2}CU^{2}$, et se charge d'autant plus lentement que le produit $R \times C$ est grand.

### Ce que c'est

![Un condensateur chargé à travers un résistor : c'est le circuit du test 1.](figures/16-condensateur-circuit.svg)

- les deux plaques s'appellent les **armatures** ;
- l'isolant entre elles s'appelle le **diélectrique** (air, papier, plastique, céramique…) ;
- quand on branche un générateur, des électrons quittent une armature et s'accumulent sur l'autre : l'une devient $+$, l'autre $-$, de la **même quantité**. Aucune charge ne traverse l'isolant.

La **capacité** $C$, en **farads** (F), dit combien de charge le condensateur accepte par volt :

$$Q = C\,U$$

### L'énergie stockée

$$E = \frac{1}{2}\,C\,U^{2}$$

| Symbole | Grandeur | Unité |
|---|---|---|
| $E$ | énergie stockée | joule (J) |
| $C$ | capacité | farad (F) |
| $U$ | tension aux bornes | volt (V) |

> **Attention.** Ici, $E$ désigne une **énergie**, pas le champ électrique. Pour éviter toute confusion, on peut l'écrire $E_{\mathrm{stockée}}$ ou $W$. Et la tension est au carré : doubler $U$ **quadruple** l'énergie.

### Le régime transitoire

La charge n'est pas instantanée. Au début le courant est fort, puis il faiblit à mesure que les armatures se remplissent et repoussent les électrons suivants. On distingue :

- le **régime transitoire** : la tension monte, le courant diminue ;
- le **régime permanent** : la tension vaut $U$, le courant est nul, plus rien ne change.

![**Animation.** La tension aux bornes du condensateur pendant la charge. Avec un produit $RC$ plus grand, la charge est plus lente.](figures/anim-04-charge-condensateur.svg)

Deux grandeurs règlent la durée du transitoire : la **résistance $R$** (elle freine le courant) et la **capacité $C$** (un grand réservoir est plus long à remplir). Leur produit est la **constante de temps** :

$$\tau = R\,C$$

> **En clair.** Compare à une baignoire. $R$ grand, c'est un robinet presque fermé. $C$ grand, c'est une grande baignoire. Dans les deux cas on attend plus longtemps. Au bout de $5\tau$, on considère que la charge est terminée. La tension $U$, elle, ne change **pas** la durée : elle change seulement le niveau atteint.

> **À retenir pour les exercices**
>
> - Vocabulaire à savoir par cœur : **condensateur**, **armatures**, **diélectrique**.
> - $E = \tfrac{1}{2}CU^{2}$, avec les **trois unités** : J, F, V.
> - Durée du régime transitoire : elle dépend de $R$ et de $C$, pas de $U$.
> - Applications à citer : flash d'appareil photo, défibrillateur, écran tactile (capteur capacitif), filtrage d'une alimentation, électrophorèse.
> - Entre les armatures, le champ est uniforme : $E = U/d$.

## A.9. Une charge dans un champ électrique uniforme

> **TL;DR.** Entre deux plaques, la force $\vec{F} = q\vec{E}$ est la même partout. La deuxième loi de Newton donne alors une accélération constante, $\vec{a} = q\vec{E}/m$ : dans le sens de $\vec{E}$ si la charge est positive, à l'opposé si elle est négative.

### Écrire le champ avec un vecteur unitaire

Un **vecteur unitaire** $\vec{i}$ est une flèche de longueur 1 qui sert de repère : il indique la direction et le sens de l'axe $(Ox)$. On écrit :

$$\vec{E} = +\frac{U}{d}\,\vec{i} \quad \text{si } \vec{E} \text{ va dans le sens de } \vec{i} \qquad\qquad \vec{E} = -\frac{U}{d}\,\vec{i} \quad \text{sinon}$$

> **Le piège de la question.** Quand un énoncé demande le champ « en un point $M$ à une distance $x$ », on est tenté de chercher une formule avec $x$. Il n'y en a pas : le champ est **uniforme**, il ne dépend pas de $x$. C'est justement ce que la question vérifie.

### De la force à l'accélération

La deuxième loi de Newton s'écrit $\vec{F} = m\,\vec{a}$. La seule force qui compte est la force électrique, $\vec{F} = q\,\vec{E}$. Donc :

$$m\,\vec{a} = q\,\vec{E} \qquad \text{soit} \qquad \vec{a} = \frac{q}{m}\,\vec{E}$$

Pour un proton, $q = +e$ : $\vec{a} = \dfrac{e}{m}\,\vec{E}$ a la **même direction et le même sens** que $\vec{E}$.

> **Pourquoi néglige-t-on le poids ?** Compare les deux forces sur le proton du test 1 : la force électrique vaut $8{,}0 \times 10^{-13}\ \mathrm{N}$ et le poids $1{,}6 \times 10^{-26}\ \mathrm{N}$. Le rapport est de $5 \times 10^{13}$.

### Des ions qui migrent

Si les charges baignent dans une solution conductrice, elles n'accélèrent pas indéfiniment : le liquide les freine, et elles avancent à vitesse à peu près constante. Mais le **sens** reste donné par $\vec{F} = q\vec{E}$. Les ions positifs vont vers la plaque $\ominus$, les ions négatifs vers la plaque $\oplus$.

![**Animation.** Les ions cuivrique et permanganate partent en sens opposés.](figures/anim-06-migration.svg)

> **À retenir pour les exercices**
>
> - $\vec{F} = q\,\vec{E}$ puis $\vec{a} = \dfrac{q}{m}\vec{E}$ : on écrit d'abord les **vecteurs**, ensuite les valeurs.
> - $q > 0$ : $\vec{F}$ dans le sens de $\vec{E}$, vers la plaque $\ominus$. $q < 0$ : sens opposé, vers la plaque $\oplus$.
> - Champ uniforme : aucune formule ne contient $x$.
> - $1\ \mathrm{kV} = 10^{3}\ \mathrm{V}$ et $1\ \mathrm{cm} = 10^{-2}\ \mathrm{m}$ : $E = 50\ \mathrm{kV}/1{,}0\ \mathrm{cm} = 5{,}0 \times 10^{6}\ \mathrm{V\,m^{-1}}$.
> - Dessiner à l'échelle : longueur de la flèche = valeur du champ divisée par l'échelle.

## A.10. Une charge dans un champ magnétique : le cyclotron

> **TL;DR.** Un champ magnétique ne pousse que les charges **en mouvement**, et toujours **perpendiculairement** à leur vitesse. Il fait donc tourner la trajectoire sans changer la valeur de la vitesse. Le cyclotron associe les deux champs : $\vec{E}$ accélère, $\vec{B}$ fait tourner.

### Une force toujours de côté

Une charge $q$ de vitesse $v$, perpendiculaire à $\vec{B}$, subit une force :

$$F = \lvert q \rvert\,v\,B$$

Elle est perpendiculaire **à la fois** à la vitesse et au champ. Comme elle tire toujours de côté, jamais vers l'avant, elle ne peut ni accélérer ni freiner la particule : elle ne fait que la dévier. Le résultat est un **cercle**.

![Dans la zone A, la force électrique pousse le proton vers l'avant. Dans la zone B, la force magnétique le tire vers le centre du cercle.](figures/17-proton-zones.svg)

### Trouver le sens de $\vec{B}$ à partir de la trajectoire

Le test 1 donne une règle toute prête :

1. on enroule les doigts de la main **droite** dans le sens où la particule **tourne** ;
2. pour un **électron**, le pouce donne le sens de $\vec{B}$ ;
3. pour un **proton**, le pouce donne le sens **opposé** à $\vec{B}$.

Sur la figure, le proton tourne dans le sens antihoraire. Les doigts suivent, le pouce **sort** de la feuille. Donc $\vec{B}$ **entre** dans la feuille : $\otimes$.

> **En clair : pourquoi l'inverse pour le proton ?** Un courant est, par convention, un mouvement de charges **positives**. Le proton qui tourne est donc une petite boucle de courant, et le pouce donne le champ que **cette boucle** crée. Ce petit champ s'oppose toujours au grand champ extérieur qui la fait tourner. L'électron, négatif, est un courant en sens inverse : les deux signes se compensent.

### Le cyclotron

![**Animation.** À chaque passage dans la fente, le proton est accéléré ; dans chaque demi-disque, il fait un demi-tour, de plus en plus large.](figures/anim-05-cyclotron.svg)

- **Zone A**, la fente : c'est un condensateur plan. Le champ $\vec{E}$ augmente la vitesse.
- **Zones B et C** : le champ $\vec{B}$ fait faire un demi-tour. Le rayon est d'autant plus grand que le proton va vite.
- La tension est **alternative** : elle change de signe pendant chaque demi-tour, pour que le champ $\vec{E}$ pousse toujours dans le bon sens.

> **À retenir pour les exercices**
>
> - $\vec{E}$ agit sur toute charge et change la **valeur** de la vitesse ; $\vec{B}$ n'agit que sur une charge en mouvement et ne change que la **direction** de la vitesse.
> - La force magnétique est perpendiculaire à $\vec{v}$ et à $\vec{B}$, dirigée vers le **centre** du cercle.
> - Trajectoire dans le plan de la feuille → $\vec{B}$ est **perpendiculaire à la feuille** : il faut dire s'il entre ou s'il sort.
> - Proton tournant dans le sens antihoraire → $\vec{B}$ **entrant**. Pour un électron, ce serait l'inverse.

## A.11. Exploiter un tableau de mesures

> **TL;DR.** « Montrer que $B$ est proportionnel à $I$ », puis « en déduire $n$ » : cette question vaut 2 points au test 1 et 3 points au test 2. Elle se traite toujours de la même façon, en quatre étapes.

Deux grandeurs sont **proportionnelles** quand leur rapport est constant. Sur un graphique, les points sont alors alignés sur une droite qui **passe par l'origine**.

### La méthode en quatre étapes

1. **Convertir** en unités SI : mA → A, mT → T.
2. **Calculer le rapport $B/I$** pour chaque colonne (sauf celle du zéro : $0/0$ n'a pas de sens). S'il est à peu près constant, $B$ est proportionnel à $I$. On écrit $B = k\,I$.
3. **Prendre la moyenne** des rapports : c'est $k$, en $\mathrm{T\,A^{-1}}$.
4. **Identifier** avec la formule du cours : $B = \mu_0\,n\,I$ et $B = k\,I$, donc $k = \mu_0\,n$, et

$$n = \frac{k}{\mu_0}$$

> **Astuce.** Des millitesla divisés par des milliampères donnent directement des teslas par ampère, car les deux « milli » se simplifient : $\dfrac{0{,}39\ \mathrm{mT}}{250\ \mathrm{mA}} = 1{,}56 \times 10^{-3}\ \mathrm{T\,A^{-1}}$. Mais des mT divisés par des **A** donnent des $\mathrm{mT\,A^{-1}}$ : il reste un $10^{-3}$ à ne pas oublier.

> **Exemple résolu — un solénoïde inconnu.**
> *On mesure $B = 0{,}63$ ; $1{,}25$ ; $1{,}89\ \mathrm{mT}$ pour $I = 0{,}50$ ; $1{,}00$ ; $1{,}50\ \mathrm{A}$.*
> Rapports : $1{,}26$ ; $1{,}25$ ; $1{,}26\ \mathrm{mT\,A^{-1}}$. Ils sont constants à 1 % près : $B$ est proportionnel à $I$, avec $k = 1{,}26 \times 10^{-3}\ \mathrm{T\,A^{-1}}$.
> $$n = \frac{k}{\mu_0} = \frac{1{,}26 \times 10^{-3}}{4\pi \times 10^{-7}} = 1{,}00 \times 10^{3}\ \text{spires par mètre}$$

### Et ensuite : $N$, et les couches

$n$ est le nombre de spires **par mètre**. Pour un solénoïde de longueur $L$, le nombre total est $N = n\,L$. Si le fil est bobiné en plusieurs couches superposées, on divise $N$ par le nombre de couches pour avoir les spires d'une couche.

> **À retenir pour les exercices**
>
> - Montrer une proportionnalité = calculer les **rapports** et constater qu'ils sont constants, ou tracer une droite passant par l'**origine**. Une droite qui n'y passe pas ne suffit pas.
> - $k = \mu_0\,n$, donc $n = k/\mu_0$ ; puis $N = n\,L$ ; puis $N$ divisé par le nombre de couches.
> - Ajouter la ligne $B/I$ dans le tableau : les lignes vides du sujet sont là pour ça.
> - Ne pas utiliser un seul point de mesure : la moyenne, ou la pente, utilise toutes les mesures.

## A.12. Unités, puissances de dix, chiffres significatifs

> **TL;DR.** Les tests notent « un nombre cohérent de chiffres significatifs et l'unité ». La règle : le résultat ne peut pas être plus précis que la **moins précise** des données.

| Préfixe | h | da | d | c | m | µ | n | p | f |
|---|---|---|---|---|---|---|---|---|---|
| Facteur | $10^{2}$ | $10^{1}$ | $10^{-1}$ | $10^{-2}$ | $10^{-3}$ | $10^{-6}$ | $10^{-9}$ | $10^{-12}$ | $10^{-15}$ |

### Compter les chiffres significatifs

On compte tous les chiffres à partir du premier qui n'est pas zéro. $0{,}0070$ en a deux ; $2{,}0$ en a deux ; $2$ en a un seul ; $6{,}371 \times 10^{3}$ en a quatre. Les puissances de dix ne comptent pas.

Un nombre **compté** (800 spires, 4 couches) est exact : il ne limite rien. Les constantes non plus, si on les prend avec assez de chiffres.

> **Exemple résolu.**
> *$B = \mu_0 N I / L$ avec $N = 800$, $I = 2{,}0\ \mathrm{A}$ et $L = 70\ \mathrm{cm}$.*
> La calculatrice donne $0{,}00287231\ \mathrm{T}$. Les données $2{,}0$ et $70$ ont deux chiffres significatifs, donc $B = 2{,}9 \times 10^{-3}\ \mathrm{T}$, soit $2{,}9\ \mathrm{mT}$.

### Présenter un calcul

Les deux tests l'écrivent en toutes lettres : **formule littérale, calcul, résultat arrondi, unité**. Dans cet ordre :

$$B = \frac{\mu_0\,N\,I}{L} \;\longrightarrow\; B = \frac{4\pi \times 10^{-7} \times 800 \times 2{,}0}{0{,}70} \;\longrightarrow\; B = 2{,}9 \times 10^{-3}\ \mathrm{T}$$

> **À retenir pour les exercices**
>
> - Formule en lettres → nombres en SI → résultat → unité. Même avec une erreur de calcul, la formule rapporte des points.
> - Arrondir **à la fin**, jamais au milieu : garder un ou deux chiffres de plus dans les étapes.
> - $\mu_0 = 4\pi \times 10^{-7}$ : taper $4 \times \pi \times 10^{-7}$ à la calculatrice, pas $4 \times 10^{-7}$.
> - Mettre au carré une puissance de dix double l'exposant : $(186{,}7 \times 10^{-12})^{2} = 3{,}486 \times 10^{-20}$.

## A.13. Lexique des symboles du chapitre

> **TL;DR.** Tous les symboles, leur nom et leur unité, sur une page. À consulter dès qu'une formule paraît obscure.

| Symbole | Se lit | Ce que c'est | Unité |
|---|---|---|---|
| $\vec{B}$ | champ magnétique | le champ créé par un courant ou un aimant | T |
| $I$ | intensité | le débit de charges dans le fil | A |
| $\mu_0$ | « mu zéro » | perméabilité du vide, $4\pi \times 10^{-7}$ | $\mathrm{T\,m\,A^{-1}}$ |
| $N$ | nombre de spires | le total, un nombre sans unité | — |
| $L$ (ou $l$) | longueur | celle du solénoïde, pas celle du fil | m |
| $n$ | densité de spires | $n = N/L$, spires par mètre | $\mathrm{m^{-1}}$ |
| $d$ | distance | au fil, ou entre deux plaques, ou entre deux masses | m |
| $\vec{E}$ | champ électrique | créé par des charges | $\mathrm{V\,m^{-1}}$ |
| $U$ | tension | différence de potentiel entre deux points | V |
| $C$ | capacité | charge stockée par volt | F |
| $\tau$ | « tau » | constante de temps, $RC$ | s |
| $e$ | charge élémentaire | $1{,}602 \times 10^{-19}$ | C |
| $\varepsilon_0$ | « epsilon zéro » | permittivité du vide, $8{,}854 \times 10^{-12}$ | $\mathrm{F\,m^{-1}}$ |
| $k$ | constante de Coulomb **ou** coefficient de proportionnalité | regarder le contexte ! | — |
| $G$ | constante de gravitation | $6{,}67 \times 10^{-11}$ | $\mathrm{N\,m^{2}\,kg^{-2}}$ |
| $\vec{g}$ | champ de pesanteur | environ 9,8 au sol | $\mathrm{N\,kg^{-1}}$ |
| $T$ | période | durée d'une oscillation | s |
| $\vec{i}$ | vecteur unitaire | donne la direction et le sens de l'axe | — |

> **Trois lettres pièges.** $T$ est la période (en italique) mais $\mathrm{T}$ est le tesla (droit). $E$ est un champ ou une énergie. $k$ est la constante de Coulomb ou la pente d'une droite. C'est toujours la phrase autour qui tranche.

> **À retenir pour les exercices**
>
> - $\mu_0$ a plusieurs écritures d'unité, toutes équivalentes : $\mathrm{T\,m\,A^{-1}}$, $\mathrm{H\,m^{-1}}$, $\mathrm{V\,s\,A^{-1}\,m^{-1}}$.
> - $n$ minuscule est **par mètre**, $N$ majuscule est le **total** : $N = n\,L$.
> - $L$ est la longueur de la bobine, jamais la longueur du fil déroulé.

---
# Partie B — Le cours

## Champ magnétique

### Expérience d'Oersted

> **TL;DR.** Un fil parcouru par un courant fait dévier une boussole : **un courant crée un champ magnétique**. Le sens de la déviation dépend du sens du courant, et du côté du fil où se trouve la boussole.

Oersted a organisé un circuit expérimental pour cette expérience. Il a disposé un fil droit AB qui est relié à une pile et à une clé. Il a placé une aiguille de boussole (un petit aimant) près du fil dans la direction N-S.

![**Animation.** L'expérience d'Oersted vue de dessus, avec un courant dirigé vers le Nord : à gauche la boussole est sous le fil, à droite elle est au-dessus.](figures/anim-02-oersted.svg)

**Observation**

1. Il n'y a pas de déviation dans l'aiguille lorsque le courant électrique est nul.
2. La déviation se produit lorsque le courant circule.
3. Si le courant augmente, la déflexion augmente.
4. La déviation de l'aiguille inverse la direction lorsque la direction du courant électrique est inversée.
5. Si le courant augmente dans le sens inverse, la déviation de l'aiguille augmente également dans le sens inverse.

Nous savons qu'une aiguille magnétique n'est déviée que par le champ magnétique externe.

**Conclusion**

Lorsqu'un courant électrique circule dans un fil conducteur, un champ magnétique est produit autour de celui-ci. C'est ce qu'on appelle l'effet magnétique du courant. La direction et l'intensité du champ magnétique dépendent de la direction du courant.

Lorsqu'un courant électrique passe à travers un fil conducteur, un champ magnétique est produit autour de celui-ci.

Si le courant passe dans le fil conducteur dans le sens Sud-Nord, l'aiguille de la boussole est déviée vers l'ouest géographique du pôle Nord.

Si le courant passe dans le fil conducteur dans le sens nord-sud, l'aiguille de la boussole est déviée vers l'est géographique du pôle Nord.

> **En clair.** Ces deux dernières phrases sont vraies quand le **fil est au-dessus de la boussole**, comme sur le schéma du polycopié. Dans le test 2, le fil est placé **sous** la boussole : la déviation est alors inversée ! Il ne faut donc pas apprendre « Sud-Nord donne Ouest » par cœur, mais savoir refaire le raisonnement avec la main droite.

![Le même fil, vu en coupe par quelqu'un qui regarde vers le Nord. Au-dessus du fil, le champ pointe vers l'Est ; au-dessous, vers l'Ouest.](figures/08-oersted-coupe.svg)

> **Pourquoi l'aiguille ne tourne-t-elle pas complètement ?** Elle subit deux champs à la fois : celui de la Terre, vers le Nord, et celui du fil, vers l'Est ou l'Ouest. Elle s'aligne sur leur somme, donc en biais, vers le Nord-Est ou le Nord-Ouest. Plus le courant est fort, plus elle s'écarte du Nord.

> **À retenir pour les exercices**
>
> - Un courant crée un champ magnétique autour de lui : c'est la conclusion de l'expérience d'Oersted (1820).
> - Courant vers le Nord : boussole **au-dessus** du fil → déviée vers l'**Est** ; boussole **au-dessous** → vers l'**Ouest**. Courant inversé : tout s'inverse.
> - Méthode : pouce de la main droite dans le sens de $I$, puis regarder où vont les doigts **du côté où se trouve la boussole**.
> - L'aiguille indique le champ **total** : champ terrestre + champ du fil.

### 3.1. Comment calculer le champ magnétique produit par un courant dans un fil droit ?

> **TL;DR.** Autour d'un fil, les lignes de champ sont des cercles, et la valeur du champ est $B = \mu_0 I/(2\pi d)$ : proportionnelle au courant, **inversement** proportionnelle à la distance.

Nous savons qu'une charge en mouvement, ou courant, produit un champ magnétique. Une longue section droite de fil transportant un courant $I$ est illustrée dans le schéma ci-dessous. Parce qu'il y a du courant présent dans le fil, un champ magnétique est produit autour du fil et est composé de cercles concentriques fermés, comme représenté par les boucles sur le schéma.

![Un fil droit et ses lignes de champ circulaires. La distance $d$ est mesurée perpendiculairement au fil.](figures/09-fil-anneaux.svg)

L'intensité du champ magnétique résultant, $B$, peut être déterminée à n'importe quelle distance $d$ du fil à l'aide de l'équation ci-dessous.

**L'intensité du champ magnétique dû à un courant dans un fil droit**

L'intensité d'un champ magnétique, $B$, à une certaine distance $d$ d'un fil droit transportant un courant, $I$, peut être déterminée à l'aide de l'équation

$$B = \frac{\mu_0}{2\pi d}\,I$$

où $\mu_0$ est une constante connue sous le nom de « perméabilité du vide » et a la valeur notée dans le formulaire $\mu_0 = 4\pi \times 10^{-7}\ \mathrm{T\,m\,A^{-1}}$ (ou $\mathrm{H\,m^{-1}}$).

Il convient de noter que la distance $d$ doit être mesurée perpendiculairement au fil.

L'intensité du champ, $B$, diminue à mesure que la distance du fil, $d$, augmente. Ceci est illustré dans le schéma ci-dessous, qui montre une vue sur la longueur d'un fil droit porteur de courant. Il convient de noter que le point au centre du fil indique que le courant pointe hors de la feuille et perpendiculairement à celle-ci.

![**Animation.** On s'éloigne du fil : la flèche $\vec{B}$ raccourcit et le point suit la courbe $B = \mu_0 I/(2\pi d)$.](figures/anim-03-fil-distance.svg)

Les zones où les lignes de champ sont plus proches les unes des autres indiquent où le champ est le plus fort. Bien que seules quelques lignes de champ soient montrées ci-dessus, le champ est techniquement présent même à l'infiniment loin du fil. Cependant, l'intensité du champ est négligeablement faible très loin. En effet, la distance $d$ apparaît dans le dénominateur de l'équation de l'intensité du champ magnétique ; ainsi, $B$ et $d$ sont inversement proportionnels l'un à l'autre et l'intensité du champ magnétique va à 0 lorsque $d$ va à l'infini. Cette proportionnalité inversée est illustrée dans le graphique ci-dessus.

> **En clair.** Attention à ne pas mélanger les lois : ici, c'est $1/d$, **pas** $1/d^{2}$. Deux fois plus loin du fil, le champ est **deux** fois plus faible (et non quatre, comme pour une charge ou une masse).
> Remarque aussi que le $4\pi$ de $\mu_0$ et le $2\pi$ du dénominateur se simplifient : $B = \dfrac{2 \times 10^{-7}\,I}{d}$. C'est très pratique pour vérifier un calcul de tête.

**Exemple 1 : calculer le champ magnétique dû à un courant dans un fil droit**

Un câble long et droit dans une centrale électrique industrielle transporte un courant continu de 100 A. Calculez l'intensité du champ magnétique résultant à une distance perpendiculaire de 0,06 m de ce câble. Donnez votre réponse en notation scientifique au centième près.

> **Exemple résolu.**
> $$B = \frac{\mu_0\,I}{2\pi d} = \frac{4\pi \times 10^{-7} \times 100}{2\pi \times 0{,}06} = 3{,}33 \times 10^{-4}\ \mathrm{T}$$
> Vérification avec la formule simplifiée : $\dfrac{2 \times 10^{-7} \times 100}{0{,}06} = 3{,}33 \times 10^{-4}\ \mathrm{T}$. C'est environ sept fois le champ terrestre.

> **À retenir pour les exercices**
>
> - $B = \dfrac{\mu_0\,I}{2\pi d}$, avec $I$ en **ampères** et $d$ en **mètres**.
> - Lignes de champ : des **cercles centrés sur le fil**, dans des plans perpendiculaires au fil.
> - Technique du rapport : $I \times 2$ → $B \times 2$ ; $d \times 2$ → $B \div 2$.
> - Contrôle de tête : $B = 2 \times 10^{-7} \times I/d$.

### 3.2. Champ magnétique à l'intérieur d'une seule boucle de courant et d'un solénoïde

> **TL;DR.** En refermant le fil en boucle, on concentre le champ au centre. En empilant beaucoup de boucles, on obtient un **solénoïde**, dont le champ intérieur est intense et uniforme.

Nous allons apprendre à calculer le champ magnétique produit par un courant dans un solénoïde.

Au centre de la boucle, le champ magnétique a une direction, comme le montre le schéma ci-dessous. La même boucle vue de face, avec la direction du champ magnétique pointant vers l'extérieur de la feuille, est représentée à droite.

![Une boucle de courant et le champ en son centre, de côté puis de face.](figures/10-boucle.svg)

Les symboles ci-dessous sont utilisés pour indiquer qu'une direction sort ou entre dans l'écran.

![À gauche : vers l'extérieur de l'écran. À droite : vers l'intérieur de l'écran.](figures/07-symboles.svg)

L'intensité du champ magnétique au centre d'une boucle peut être augmentée en plaçant plus de boucles alignées avec elle. *[Le polycopié compare ici deux ensembles de boucles avec le même courant et le même rayon.]* L'ensemble de boucles qui en contient le plus a un champ magnétique plus fort.

Au lieu d'utiliser un ensemble de boucles, le renforcement du champ magnétique au centre peut être réalisé à l'aide d'un seul fil avec plusieurs tours.

Un fil avec une série de tours comme celui-ci s'appelle un **solénoïde**. Chaque tour d'un solénoïde contribue à l'intensité du champ magnétique au centre, tout comme le ferait une boucle supplémentaire.

L'intensité et la direction du champ magnétique au centre même d'un solénoïde sont uniformes. Il a une direction et une grandeur. D'autres points autour du solénoïde ont des directions et des amplitudes de champ magnétique différentes.

Avant d'examiner les lignes de champ magnétique d'un solénoïde, considérons l'angle sous lequel nous le verrons à l'aide d'une seule boucle. La vue de haut en bas indique toujours la direction du courant, qui entre et sort de l'écran, mais elle n'affiche pas le bas de la boucle. Regardons maintenant la vue de haut en bas d'une seule boucle avec ses lignes de champ magnétique, dans le schéma ci-dessous.

![Les lignes de champ d'une seule boucle, vue de haut en bas.](figures/11-spire-lignes.svg)

Lorsqu'il y a plus de lignes de champ magnétique proches les unes des autres, cela signifie qu'il y a un champ magnétique plus fort. Nous pouvons voir qu'au centre même de la boucle, les lignes de champ magnétique sont très proches les unes des autres dans la même direction, ce qui signifie qu'il a un fort champ magnétique à ce point.

À l'extérieur de la boucle, les lignes de champ magnétique ressemblent à celles d'un aimant en barre.

> **En clair.** Définition à savoir écrire dans les deux tests : **un solénoïde est un fil conducteur enroulé régulièrement en hélice, formant une bobine longue** (sa longueur est grande devant son rayon). Parcouru par un courant, il crée un champ magnétique.

> **À retenir pour les exercices**
>
> - **Spire** = une boucle, un tour de fil. **Solénoïde** = bobine longue faite de nombreuses spires régulières.
> - Au centre d'une boucle, $\vec{B}$ est porté par l'**axe** ; son sens est donné par la main droite (doigts = courant, pouce = champ).
> - Plus il y a de spires, plus le champ est fort : leurs champs s'ajoutent.

### 3.3. Analogie entre le champ magnétique généré par un aimant droit et le champ magnétique au sein d'un solénoïde

> **TL;DR.** Vu de l'extérieur, un solénoïde parcouru par un courant se comporte comme un aimant droit, avec une face Nord et une face Sud. À l'intérieur, son champ est uniforme.

![Lignes de champ d'un aimant droit.](figures/04-aimant-droit.svg)

Regardons maintenant un solénoïde à sept tours sous cet angle. Le schéma ci-dessous le montre avec son champ magnétique correspondant.

![Lignes de champ d'un solénoïde à sept spires, calculées point par point. On retrouve à l'extérieur l'allure de l'aimant droit.](figures/13-solenoide-lignes.svg)

Notez comment les lignes de champ magnétique sont cohérentes et droites au centre même de ces spires de fil, mais deviennent moins cohérentes vers les extrémités du solénoïde. Plus on se rapproche de ces extrémités, moins les lignes de champ sont uniformes.

Considérons maintenant un solénoïde théorique très long. Il est si long que nous pouvons le traiter comme s'il n'avait pas de fin. Cela signifierait qu'il a un champ magnétique parfaitement uniforme dans les tours en tous points.

Si nous mesurions l'intensité du champ magnétique en différents points dans les tours de ce solénoïde théorique, dans chaque cas, l'amplitude et la direction de l'intensité du champ magnétique seraient les mêmes.

L'intensité du champ magnétique à l'intérieur des spires de ce solénoïde théorique peut être déterminée à l'aide d'une équation.

> **En clair.** Pour trouver les faces d'un solénoïde, on applique la définition de l'aimant : les lignes de champ **sortent** par la face **Nord** et **entrent** par la face **Sud**. Une fois le sens de $\vec{B}$ trouvé avec la main droite, la face Nord est simplement celle vers laquelle $\vec{B}$ pointe.

> **À retenir pour les exercices**
>
> - Un solénoïde a une face **Nord** (les lignes en sortent) et une face **Sud** (elles y entrent).
> - $\vec{B}$ à l'intérieur va de la face Sud **vers la face Nord** ; à l'extérieur, les lignes vont du Nord au Sud.
> - Lignes parallèles et équidistantes à l'intérieur = champ **uniforme**.
> - Si on inverse le courant, les deux faces s'échangent.

### 4. Expression de la valeur du champ magnétique au sein d'un solénoïde

> **TL;DR.** La formule centrale du chapitre : $B = \mu_0\,n\,I$ avec $n = N/L$. Elle sert dans les deux tests, à l'endroit pour calculer $B$, à l'envers pour trouver $n$.

**Programme**

> **Extrait du programme.** Le champ uniforme à l'intérieur d'un solénoïde : $B = \mu\,n\,I$, $n = \dfrac{N}{l}$.
>
> - **Rechercher** expérimentalement les facteurs qui influencent le champ magnétique à l'intérieur d'un solénoïde.
> - **Utiliser** la formule du champ à l'intérieur d'un solénoïde dans des calculs.
>
> Une sonde de Hall et un Slinky (long jouet métallique hélicoïdal) peuvent être utilisés pour étudier la dépendance entre le courant et de la densité de spires du solénoïde.

$$B = \frac{\mu_0\,N}{L}\,I$$

où $I$ est le courant du solénoïde (en A), $N$ est le nombre de tours du solénoïde, $L$ est la longueur du solénoïde (en m), et $\mu_0$ est la perméabilité de l'espace libre, $4\pi \times 10^{-7}\ \mathrm{T\,m\,A^{-1}}$.

> **En clair.** $N/L$, c'est le nombre de tours **par mètre**, noté $n$. La formule dit que seuls deux réglages comptent : combien de courant, et à quel point les spires sont serrées. Le diamètre de la bobine n'y figure pas, tant que la bobine est longue. Et la position dans la bobine non plus, puisque le champ est uniforme.

> **Les trois caractéristiques de $\vec{B}$ au centre d'un solénoïde.** **Direction** : l'axe du solénoïde. **Sens** : donné par la règle de la main droite, de la face Sud vers la face Nord. **Valeur** : $B = \mu_0\,N\,I/L$. C'est mot pour mot la réponse attendue aux deux tests.

> **À retenir pour les exercices**
>
> - $B = \mu_0\,n\,I = \dfrac{\mu_0\,N\,I}{L}$ avec $L$ en **mètres**.
> - Formules retournées : $I = \dfrac{B}{\mu_0 n}$, $n = \dfrac{B}{\mu_0 I}$, $N = n\,L$.
> - Doubler $N$ **et** $L$ ne change rien : seul leur rapport compte.
> - Ne pas confondre avec le fil : pour le solénoïde, il n'y a **pas** de $2\pi$ au dénominateur.

### Étude expérimentale : le matériel

> **TL;DR.** Le TP qui vérifie la formule : un solénoïde de 200 spires, un ampèremètre pour $I$, un teslamètre à sonde de Hall pour $B$.

L'objectif de cette étude est de tester la validité de la formule permettant de calculer l'intensité $B$ du champ magnétique à l'intérieur du centre d'un solénoïde.

**Solénoïde Jeulin (réf 292 076).** Ce solénoïde permet d'étudier les caractéristiques du champ magnétique produit. Il dispose de 2 enroulements distincts montés en parallèle sur un cylindre.

Le premier enroulement de 200 spires, dit infiniment long, permet de valider la relation liant le champ magnétique $B$ au courant $I$.

Le second, à sorties intermédiaires, permet de montrer les limites de la loi des ampères-tours (relation entre $B$ et $I$ que l'on cherche à vérifier) pour les petites longueurs. Les sorties intermédiaires permettent de maintenir un rapport $N/L$ constant.

**Teslamètre (TM206).** Cet appareil de mesure permet de mesurer le champ magnétique selon deux directions ($B_x$ et $B_z$) en un point et utilise une sonde à effet Hall. La sonde du teslamètre sera initialement positionnée et maintenue au niveau de la graduation 0 du solénoïde. La valeur $B_x$ sera essentiellement étudiée.

**Ampèremètre** : en mode continu. **Alimentation** par un générateur DC 6 V.

**Manipulations réalisables :**

- $B_x$ en fonction de la longueur $L$ du solénoïde ou du nombre de spires pour une longueur donnée.
- $B_x$ en fonction de l'intensité du courant : influence du nombre de spires par unité de longueur.
- Mesure de $B_x$ le long de l'axe du solénoïde.

> **En clair.** La sonde détecte aussi le champ ambiant, surtout celui de la Terre. On règle donc le **zéro** du teslamètre avant de faire passer le courant. Et on mesure deux composantes parce que $\vec{B}$ est un vecteur : sa valeur totale est $B = \sqrt{B_x^{2} + B_z^{2}}$.

> **À retenir pour les exercices**
>
> - Le nom du dispositif : **teslamètre** ; le nom du capteur : **sonde à effet Hall**.
> - L'ampèremètre se branche **en série** avec le solénoïde.
> - Pour étudier l'effet d'un paramètre, on garde **tous les autres constants**.

### Étude expérimentale : le champ est-il uniforme ?

> **TL;DR.** On déplace la sonde le long de l'axe. Le champ reste le même sur une quinzaine de centimètres de part et d'autre du centre, puis s'effondre à l'extrémité du solénoïde.

Mesurer la composante horizontale $B_x$ et la composante verticale $B_z$ du champ magnétique et la valeur du courant $I$ en faisant varier différents paramètres liés au solénoïde.

**1. Un champ magnétique uniforme dans le solénoïde ?**

- Connecter le solénoïde à l'alimentation : 6 V – courant continu (configuration 200 spires)
- Placer le teslamètre sur le support et régler le zéro sur la marque prévue à cet effet
- Mesurer la valeur pour $d = 0$ cm
- Déplacer la sonde du teslamètre de 2 cm
- Continuer de 2 cm en 2 cm jusqu'à atteindre le bout de la sonde
- Représenter graphiquement $B_x$ et $B_z$ en fonction de $I$ *[il faut lire : en fonction de $d$]*

> **Note manuscrite.** Mesures relevées pendant le TP, avec $I = 4{,}04\ \mathrm{A}$ :
>
> | $d$ (cm) | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
> |---|---|---|---|---|---|---|---|
> | $B_x$ (µT) | 2440 | 2490 | 2510 | 2510 | 2490 | 2510 | 2510 |
>
> | $d$ (cm) | 14 | 16 | 18 | 20 | 22 | 24 | 26 |
> |---|---|---|---|---|---|---|---|
> | $B_x$ (µT) | 2500 | 2440 | 2370 | 2240 | 1540 | 460 | 120 |
> | $B_z$ (µT) | | | 100 | 90 | 20 | 180 | 100 |

![Les mesures du TP. Le plateau correspond au champ uniforme.](figures/24-mesures-axe.svg)

> **Note manuscrite.** $B$ est constant tant que la mesure est proche du centre, loin des bords. $\vec{B}$ est globalement horizontal : sa direction est l'axe de révolution du solénoïde. $\vec{B}$ est orienté suivant la règle de la main droite.

**Bilan : le champ magnétique est uniforme dans un solénoïde, sauf au voisinage des extrémités.**

$B_x$ = cste et $B_z = 0$ jusqu'à $d$ = …… cm environ.

Plus la sonde s'approche de l'extrémité du solénoïde et plus le champ magnétique mesuré se rapproche du champ magnétique terrestre.

À partir de $d$ = …… cm le champ mesuré est le champ magnétique terrestre.

> **En clair : compléter les pointillés.** D'après le tableau, $B_x$ reste entre 2440 et 2510 µT jusqu'à **$d \approx 16$ cm**. Au-delà de **26 cm** environ, il ne reste presque rien du champ du solénoïde : on s'approche du champ terrestre (quelques dizaines de µT).

> **La formule est-elle vérifiée ?** 200 spires sur environ 40 cm, cela fait $n = 500\ \mathrm{m^{-1}}$. La théorie donne $B = 4\pi \times 10^{-7} \times 500 \times 4{,}04 = 2{,}54 \times 10^{-3}\ \mathrm{T} = 2540\ \mathrm{µT}$. La mesure donne 2510 µT : l'écart n'est que de 1 %.

> **À retenir pour les exercices**
>
> - Le champ est uniforme **au centre**, loin des bords. C'est pourquoi les énoncés précisent « au centre du solénoïde ».
> - $\vec{B}$ est porté par l'axe : $B_z \approx 0$, donc $B \approx B_x$.
> - Lire un graphique : un plateau horizontal = une grandeur constante.

### Étude expérimentale : l'effet de $I$, de $n$ et de $N$

> **TL;DR.** On change un seul paramètre à la fois. Résultat : $B$ est proportionnel à $I$ et à $n = N/L$. Les deux ensemble donnent $B = \mu_0\,n\,I$.

**2. Effet de la valeur du courant $I$**

La densité du flux magnétique ou valeur du champ magnétique $B$ est proportionnelle à l'intensité du courant $I$ qui traverse l'enroulement.

**3. Effet du rapport $n = N/L$**

Les sorties intermédiaires sont prévues pour maintenir le rapport $N/L$ constant :

- En alimentant le solénoïde via les douilles repérées 5 : $N = 10$ et $L = 2$ ($N/L = 5$)
- En alimentant le solénoïde via les douilles repérées 10 : $N = 20$ et $L = 4$ ($N/L = 5$)
- En alimentant le solénoïde via les douilles repérées 20 : $N = 40$ et $L = 8$ ($N/L = 5$)
- Et ainsi de suite pour les combinaisons de douilles (30, 50, 70, 100)…

> **En clair.** Ici $L$ est en **centimètres** : $N/L = 5$ spires par cm, c'est-à-dire **500 spires par mètre**. C'est cette dernière valeur qu'il faut mettre dans la formule.

> **Note manuscrite.** Mesures relevées pendant le TP, avec $N = 40$ spires et $I = 2\ \mathrm{A}$ :
>
> | $L$ (cm) | 15 | 25 | 35 | 45 | 55 | 65 | 75 |
> |---|---|---|---|---|---|---|---|
> | $n = N/L$ ($\mathrm{m^{-1}}$) | 266,7 | 160,0 | 114,3 | 88,9 | 72,7 | 61,5 | 53,3 |
> | $B_x$ (µT) | 580 | 380 | 280 | 220 | 200 | 170 | 140 |
> | $B_z$ (µT) | 40 | 50 | 30 | 20 | 20 | 0 | 10 |
> | $B = \sqrt{B_x^{2} + B_z^{2}}$ (µT) | 581,4 | 383,3 | 281,6 | 220,9 | 201 | 170 | 140 |

> **Exploiter ce tableau.** Quand on étire la bobine, $n$ diminue et $B$ aussi. Le rapport $B/n$ vaut entre $2{,}2$ et $2{,}8\ \mathrm{µT\,m}$, et la théorie prévoit $\mu_0 I = 2{,}5\ \mathrm{µT\,m}$. La proportionnalité est donc vérifiée, mais grossièrement. Le plus grand écart (13 %) est pour $L = 15$ cm : la bobine est alors trop **courte** pour être considérée comme « infiniment longue ».

**4. Effet du nombre de spires $N$**

Pour une intensité donnée et une longueur donnée, on double le nombre de spires.

> **En clair.** Le polycopié laisse la conclusion à écrire : si $N$ double alors que $L$ et $I$ ne changent pas, $n$ double, donc **$B$ double**.

**Bilan :**

$$B = \frac{\mu_0\,N}{L}\,I$$

> **À retenir pour les exercices**
>
> - $B$ est proportionnel à $I$ et à $n$. Il ne dépend ni de $N$ seul, ni de $L$ seul.
> - Convertir la densité : $5\ \text{spires par cm} = 500\ \text{spires par m}$. On **multiplie** par 100.
> - La formule suppose un solénoïde **long** ; pour une bobine courte, le champ réel est plus faible.

---

# Partie C — Exercices

### Exercice 1

Un solénoïde comporte $n = 1000$ spires par mètre. Il est parcouru par un courant d'intensité $I = 2{,}0\ \mathrm{A}$.

![Le solénoïde de l'exercice : le courant entre à gauche, monte devant et sort à droite.](figures/14-exercice1-enonce.svg)

1. Représenter les lignes de champ à l'intérieur du solénoïde ci-dessus.
2. Déterminer les caractéristiques du champ magnétique $\vec{B}$ à l'intérieur du solénoïde.
3. En déduire les positions de la face Nord et de la face Sud du solénoïde.

Donnée : $\mu_0 = 4\pi \times 10^{-7}$ SI.

#### Corrigé

**1.** Les lignes de champ sont **parallèles** à l'axe et régulièrement espacées, puisque le champ est uniforme.

![La solution : le champ pointe vers la gauche.](figures/15-exercice1-corrige.svg)

**2.** Caractéristiques de $\vec{B}$ :

- **direction** : l'axe de révolution du solénoïde ;
- **sens** : vers la gauche. Les doigts de la main droite suivent le courant, qui monte sur les brins de devant ; le pouce pointe à gauche ;
- **valeur** : $B = \mu_0\,n\,I = 4\pi \times 10^{-7} \times 1000 \times 2{,}0 = 2{,}5 \times 10^{-3}\ \mathrm{T}$.

> **Note manuscrite.** Lignes de champ parallèles. Vecteur : direction suivant l'axe de révolution ; sens vers la gauche ; norme $B = \mu_0 \times n \times I = 4\pi \times 10^{-7} \times 1000 \times 2 = 2{,}51 \times 10^{-3}\ \mathrm{T}$.

**3.** Les lignes de champ sortent par la face Nord. $\vec{B}$ pointe vers la gauche, donc la face **Nord est à gauche** et la face **Sud à droite**.

### Exercice 2

Un solénoïde de longueur $L = 40\ \mathrm{cm}$ comportant $N = 1000$ spires est traversé par un courant d'intensité $I = 2\ \mathrm{A}$.

Calculer la valeur du champ magnétique $\vec{B}$ créé au centre du solénoïde.

#### Corrigé

On convertit : $L = 40\ \mathrm{cm} = 0{,}40\ \mathrm{m}$.

$$B = \frac{\mu_0\,N\,I}{L} = \frac{4\pi \times 10^{-7} \times 1000 \times 2}{0{,}40} = 6{,}3 \times 10^{-3}\ \mathrm{T}$$

Soit $6{,}3\ \mathrm{mT}$.

> **Contrôle.** $n = 1000/0{,}40 = 2500$ spires par mètre, soit 2,5 fois plus que dans l'exercice 1, avec le même courant. Le champ doit être 2,5 fois plus grand : $2{,}5 \times 2{,}51 = 6{,}3\ \mathrm{mT}$. C'est cohérent.

### Exercice 3

Au cours d'une séance de TP, un groupe d'élèves doit utiliser un solénoïde de longueur $L$, dont le nombre de spires $N$, réparti sur quatre (4) couches, n'est malheureusement pas indiqué. Ces élèves mesurent alors la valeur du champ magnétique $\vec{B}$ à l'intérieur du solénoïde en faisant varier l'intensité $I$ du courant qui le traverse. Les résultats obtenus sont consignés dans le tableau suivant :

| $I$ (A) | 0 | 0,5 | 1 | 1,5 | 2 | 2,5 | 3 |
|---|---|---|---|---|---|---|---|
| $B$ (mT) | 0 | 1,00 | 2,00 | 2,95 | 4,10 | 5 | 5,95 |

Le but est de tracer la courbe $B = f(I)$ afin de déterminer le nombre de spires $N$ du solénoïde.

Données : $\mu_0 = 4\pi \times 10^{-7}$ S.I. ; $L = 40\ \mathrm{cm}$ ; échelle : 1 cm pour 1 mT et 2,5 cm pour 1 A.

- **1.1** Définir un solénoïde.
- **1.2** Donner l'expression du champ magnétique créé à l'intérieur d'un solénoïde en fonction de la longueur $L$ du solénoïde, du nombre de spires $N$, de l'intensité $I$ du courant et de la perméabilité du vide.
- **2** Tracer la courbe $B = f(I)$.
- **3** Montrer que $B$ est proportionnel à $I$ à partir de la courbe $B = f(I)$.
- **4** Déterminer : **4.1** le coefficient de proportionnalité $k$ (exprimé en S.I.) ; **4.2** le nombre de spires par unité de longueur $n$ ; **4.3** le nombre de spires $N$ ; **4.4** le nombre de spires par couche.

#### Corrigé

**1.1** Un solénoïde est un fil conducteur enroulé régulièrement en hélice, qui forme une bobine dont la longueur est grande devant le rayon.

**1.2** $B = \dfrac{\mu_0\,N}{L}\,I$.

**2** « $B = f(I)$ » veut dire : $B$ en **ordonnée** (axe vertical), $I$ en **abscisse** (axe horizontal). Avec l'échelle donnée, l'axe horizontal mesure $3 \times 2{,}5 = 7{,}5\ \mathrm{cm}$ et l'axe vertical environ 6 cm.

![La courbe $B = f(I)$ : on trace **une** droite au plus près de tous les points, sans les relier un à un.](figures/23-graphe-exercice3.svg)

**3** Les points sont alignés sur une droite qui passe par l'**origine** : $B$ est donc proportionnel à $I$, et $B = k\,I$.

**4.1** $k$ est la pente de la droite. On la lit entre l'origine et un point **de la droite**, par exemple $I = 2{,}5\ \mathrm{A}$ et $B = 5{,}0\ \mathrm{mT}$ :

$$k = \frac{5{,}0 \times 10^{-3} - 0}{2{,}5 - 0} = 2{,}0 \times 10^{-3}\ \mathrm{T\,A^{-1}}$$

**4.2** Par identification avec $B = \mu_0\,n\,I$, on a $k = \mu_0\,n$ :

$$n = \frac{k}{\mu_0} = \frac{2{,}0 \times 10^{-3}}{4\pi \times 10^{-7}} = 1{,}6 \times 10^{3}\ \text{spires par mètre}$$

**4.3** $N = n\,L = 1592 \times 0{,}40 \approx 637$ spires, soit environ **640 spires**.

**4.4** Sur quatre couches : $637/4 \approx 159$, soit environ **160 spires par couche**.

> **Attention à l'arrondi.** On garde $n = 1592$ dans la calculatrice pour calculer $N$, même si on écrit $1{,}6 \times 10^{3}$ dans le résultat.

### Exercice 4

Un solénoïde de longueur $l = 80\ \mathrm{cm}$, parcouru par un courant électrique d'intensité $I = 2{,}5\ \mathrm{A}$, génère un champ magnétique de valeur $B = 12{,}0\ \mathrm{mT}$.

1. Détermine le nombre $n$ de spires par mètre qu'il comporte.
2. Déduire le nombre $N$ de spires de ce solénoïde.
3. Déterminer l'intensité $I'$ du courant électrique dans les spires de ce solénoïde pour que la valeur de $B$ soit de $24\ \mathrm{mT}$.

Données : $\mu_0 = 4\pi \times 10^{-7}$ S.I.

#### Corrigé

**1.** De $B = \mu_0\,n\,I$ on tire :

$$n = \frac{B}{\mu_0\,I} = \frac{12{,}0 \times 10^{-3}}{4\pi \times 10^{-7} \times 2{,}5} = 3{,}8 \times 10^{3}\ \text{spires par mètre}$$

**2.** $N = n\,l = 3820 \times 0{,}80 \approx 3{,}1 \times 10^{3}$ spires.

**3.** Le solénoïde ne change pas, donc $B$ est proportionnel à $I$. Le champ double (de 12 à 24 mT), donc l'intensité double : $I' = 2 \times 2{,}5 = 5{,}0\ \mathrm{A}$.

> **Astuce.** On peut aussi écrire $I' = B'/(\mu_0 n)$, mais le raisonnement par proportionnalité est plus rapide et évite les erreurs de calculatrice.

### Exercice 5

Au cours d'une expérience, on dispose une aiguille aimantée au centre O d'un solénoïde.

Vous constatez qu'à l'absence d'un courant électrique dans les spires du solénoïde, la direction de l'aiguille est perpendiculaire à l'axe du solénoïde. Mais quand le professeur fait passer un courant dans les spires l'aiguille dévie d'un angle $\alpha = 30°$.

Le professeur vous demande d'exploiter les données.

Donnée : $B_h$ = valeur du champ magnétique terrestre = $2 \times 10^{-5}\ \mathrm{T}$.

1. Nomme le champ magnétique au centre du solénoïde à l'absence du courant électrique.
2. Justifie la déviation de l'aiguille aimantée lorsque le solénoïde est parcouru par un courant.
3. Représente qualitativement au centre O du solénoïde les champs magnétiques existants lorsqu'il est parcouru par un courant électrique.
4. Détermine les valeurs du champ magnétique $B_0$ créé par le solénoïde et du champ magnétique résultant $B$.

#### Corrigé

**1.** C'est le **champ magnétique terrestre** (sa composante horizontale $\vec{B_h}$).

**2.** Le courant crée un champ $\vec{B_0}$ dirigé suivant l'axe du solénoïde. L'aiguille s'aligne sur le champ **total** $\vec{B} = \vec{B_h} + \vec{B_0}$, qui n'a plus la direction de $\vec{B_h}$ : elle dévie.

**3.** $\vec{B_h}$ est perpendiculaire à l'axe, $\vec{B_0}$ est suivant l'axe : les deux vecteurs forment un angle droit, et $\vec{B}$ est la diagonale du rectangle.

![Les trois champs au centre du solénoïde.](figures/21-boussole-solenoide.svg)

**4.** Dans le triangle rectangle, $B_h$ est le côté **adjacent** à l'angle $\alpha$, $B_0$ le côté **opposé** et $B$ l'hypoténuse :

$$\tan\alpha = \frac{B_0}{B_h} \quad\Rightarrow\quad B_0 = B_h\tan\alpha = 2 \times 10^{-5} \times \tan 30° = 1{,}2 \times 10^{-5}\ \mathrm{T}$$

$$\cos\alpha = \frac{B_h}{B} \quad\Rightarrow\quad B = \frac{B_h}{\cos\alpha} = \frac{2 \times 10^{-5}}{\cos 30°} = 2{,}3 \times 10^{-5}\ \mathrm{T}$$

> **Contrôle avec Pythagore.** $\sqrt{2{,}0^{2} + 1{,}15^{2}} = 2{,}3$ : c'est cohérent. Vérifie aussi que ta calculatrice est en **degrés**.

---
# Partie D — Les deux tests

> **D'où viennent ces sujets.** Ce sont deux tests B donnés en S6 à l'École européenne Jacques Delors. Les questions, les données et le barème sont ceux des sujets ; les énoncés ont été **reformulés** et les schémas redessinés. Le test 1 date de 2024-2025. Le test 2 réunit deux sujets de 2025-2026 : un devoir sur le champ magnétique et le test B du 21 janvier 2026.

## Test 1 — Exercice 1 : le condensateur

*5 points.* Un générateur charge un condensateur à travers un résistor. Les armatures sont parallèles et distantes de $d$ ; la tension entre elles, une fois la charge terminée, est $U$.

![Le circuit du sujet. L'axe $(Ox)$ part de l'armature de droite et va vers la gauche.](figures/26-enonce-condensateur.svg)

Avant de mesurer quoi que ce soit, on attend le **régime permanent** : tensions et intensités ne changent plus. Entre $t = 0$ et ce moment, on est en **régime transitoire**.

**1. Caractéristiques du condensateur**

- **i.** Citer deux grandeurs physiques qui influencent la durée du régime transitoire (sans justifier). *1 point*
- **ii.** Donner l'expression de l'énergie stockée dans le condensateur chargé sous la tension $U$, avec le nom et l'unité de chaque grandeur. *1 point*
- **iii.** Citer une application technologique du condensateur. *0,5 point*

**2. Champ électrique dans le condensateur.** Le champ est supposé uniforme entre les plaques.

- **i.** Donner trois caractéristiques de ce champ, par une phrase ou une relation littérale. *1,5 point*
- **ii.** Donner l'expression vectorielle du champ en un point $M$ situé à la distance $x$ de $O$, l'axe $(Ox)$ étant orienté par le vecteur unitaire $\vec{i}$. *1 point*

### Corrigé

**1.i.** La **résistance $R$** du résistor et la **capacité $C$** du condensateur. (Leur produit est la constante de temps $\tau = RC$.)

**1.ii.**

$$E = \frac{1}{2}\,C\,U^{2}$$

avec $E$ l'énergie stockée en **joules** (J), $C$ la capacité en **farads** (F) et $U$ la tension en **volts** (V).

**1.iii.** Au choix : flash d'appareil photo, défibrillateur, écran tactile capacitif, filtrage d'une alimentation électrique, minuterie.

**2.i.** Entre les armatures :

- **direction** : perpendiculaire aux armatures ;
- **sens** : de l'armature positive vers l'armature négative, donc ici de la droite vers la gauche ;
- **valeur** : $E = \dfrac{U}{d}$, la même en tout point.

![Les signes des armatures, et le champ qui en résulte.](figures/16-condensateur-circuit.svg)

**2.ii.** L'armature de droite est reliée à la borne $+$ du générateur, celle de gauche à la borne $-$. Le champ va donc de la droite vers la gauche, dans le **même sens que $\vec{i}$** :

$$\vec{E}(M) = \frac{U}{d}\,\vec{i}$$

> **Le piège.** L'énoncé donne la distance $x$, mais elle **n'apparaît pas** dans la réponse : le champ est uniforme, il est le même en $M$ que partout ailleurs. Une phrase pour le dire rassure le correcteur.

> **Et si on ne voit pas quelle plaque est positive ?** On suit le fil depuis la borne $+$ du générateur. Le résistor ne change rien au signe : en régime permanent, le courant est nul, donc la tension aux bornes de $R$ est nulle aussi.

## Test 1 — Exercice 2 : la protonthérapie

*4 points.* À Nice, le cyclotron Medicyc accélère des protons qui vont détruire des tumeurs au fond de l'œil en épargnant les tissus voisins. On étudie le mouvement d'un proton dans l'appareil.

Un cyclotron contient deux cavités semi-circulaires (zones B et C, de rayon $R_{\max} = 69\ \mathrm{cm}$), séparées par une fente étroite, la zone A. Un champ électrique $\vec{E}$ règne dans la zone A, un champ magnétique $\vec{B}$ dans les zones B et C.

![Les deux premières étapes : de $O$ à $M_1$ dans la zone A, puis le demi-tour de $M_1$ à $N_1$ dans la zone B.](figures/27-enonce-proton.svg)

**Données :** charge du proton $+e$ ; masse $m = 1{,}67 \times 10^{-27}\ \mathrm{kg}$ ; largeur de la zone A : $d = 1{,}0\ \mathrm{cm}$ ; tension appliquée : $U = 50\ \mathrm{kV}$. Le poids du proton est négligeable devant la force électrique.

**Dans la zone A**, modélisée par un condensateur plan, règne un champ uniforme de valeur $E = U/d$. Le proton part de $O$ sans vitesse initiale et arrive en $M_1$ avec la vitesse $v_1$.

- **i.** En appliquant la deuxième loi de Newton ($\vec{F} = m\,\vec{a}$), exprimer le vecteur accélération $\vec{a}$ du proton en fonction de $e$, $m$ et $\vec{E}$. *1 point*
- **ii.** En déduire sa direction, son sens et sa valeur. *1,5 point*

**Dans la zone B** règne seulement un champ magnétique uniforme.

- **iii.** Ce champ vaut $B = 1{,}7$ USI. Quelle est l'unité du champ magnétique ? Comment s'appelle l'appareil qui le mesure ? *1 point*
- **iv.** Pour un proton, la règle de la main droite donne la direction de $\vec{B}$, mais le pouce indique le sens **opposé** au champ. Préciser la direction et le sens de $\vec{B}$ dans la zone B. *0,5 point*

### Corrigé

**i.** Le proton n'est soumis qu'à la force électrique $\vec{F} = q\,\vec{E} = e\,\vec{E}$, son poids étant négligeable. La deuxième loi de Newton donne :

$$m\,\vec{a} = e\,\vec{E} \qquad \text{donc} \qquad \vec{a} = \frac{e}{m}\,\vec{E}$$

**ii.** Comme $e/m$ est positif, $\vec{a}$ a la même direction et le même sens que $\vec{E}$ :

- **direction** : celle de l'axe $(Ox)$, perpendiculaire aux armatures ;
- **sens** : de $O$ vers $M_1$ ;
- **valeur** :

$$a = \frac{e\,E}{m} = \frac{e\,U}{m\,d} = \frac{1{,}60 \times 10^{-19} \times 50 \times 10^{3}}{1{,}67 \times 10^{-27} \times 1{,}0 \times 10^{-2}} = 4{,}8 \times 10^{14}\ \mathrm{m\,s^{-2}}$$

**iii.** L'unité est le **tesla** (T), l'appareil est le **teslamètre** (avec une sonde à effet Hall).

**iv.** Le proton tourne dans le sens **antihoraire**. En enroulant les doigts de la main droite dans ce sens, le pouce **sort** de la feuille. Pour un proton, $\vec{B}$ est à l'opposé : il est **perpendiculaire à la feuille et y entre** ($\otimes$).

![Les forces sur le proton dans les deux zones.](figures/17-proton-zones.svg)

> **Contrôle de l'ordre de grandeur.** $4{,}8 \times 10^{14}\ \mathrm{m\,s^{-2}}$ paraît énorme, mais la masse du proton est minuscule. L'accélération ne dure que $6{,}5 \times 10^{-9}\ \mathrm{s}$, et le proton en sort à $3{,}1 \times 10^{6}\ \mathrm{m\,s^{-1}}$, environ 1 % de la vitesse de la lumière.

> **Pour aller plus loin.** En revenant dans la zone A, le proton doit être accéléré dans l'autre sens. C'est pour cela que la tension $U(t)$ est alternative.

## Test 1 — Exercice 3 : le solénoïde

*5 points.* Donnée : $\mu_0 = 4\pi \times 10^{-7}$ USI.

On considère un solénoïde. Le courant $I$ arrive par la borne de droite et **monte** dans le brin de devant.

![Le solénoïde du sujet.](figures/29-enonce-solenoide.svg)

- **i.** Donner les caractéristiques du champ magnétique $\vec{B}$ près du centre du solénoïde, avec la formule de sa valeur. *1 point*
- **ii.** Placer les faces Nord et Sud, en justifiant. *0,5 point*
- **iii.** Définir un solénoïde. *0,5 point*

*Pour la suite, chaque raisonnement doit montrer la formule littérale, le calcul, et le résultat avec l'unité et un nombre cohérent de chiffres significatifs.*

- **iv.** Un solénoïde de longueur $L = 75\ \mathrm{cm}$ comporte $N = 800$ spires et il est parcouru par $I = 2\ \mathrm{A}$. Calculer la valeur du champ au centre. *1 point*
- **v.** Pour un **autre** solénoïde, des élèves mesurent :

| $I$ (mA) | 0 | 150 | 300 | 450 | 600 | 750 | 900 |
|---|---|---|---|---|---|---|---|
| $B$ (mT) | 0 | 1,00 | 2,00 | 2,95 | 4,10 | 5,01 | 5,95 |

Déterminer le nombre $n$ de spires par unité de longueur, en justifiant les étapes. *2 points*

### Corrigé

**i.** Près du centre, le champ est uniforme :

- **direction** : l'axe du solénoïde ;
- **sens** : donné par la règle de la main droite (doigts dans le sens du courant, pouce dans le sens de $\vec{B}$), ici vers la gauche ;
- **valeur** : $B = \dfrac{\mu_0\,N\,I}{L}$.

**ii.** Le courant monte sur les brins de devant : le pouce de la main droite pointe vers la gauche. Les lignes de champ sortent donc par la gauche : la face **Nord est à gauche**, la face **Sud à droite**.

![Les faces du solénoïde du sujet.](figures/12-solenoide-faces.svg)

**iii.** Un solénoïde est un fil conducteur enroulé régulièrement en hélice, formant une bobine dont la longueur est grande devant le rayon.

**iv.** On convertit $L = 0{,}75\ \mathrm{m}$ :

$$B = \frac{\mu_0\,N\,I}{L} = \frac{4\pi \times 10^{-7} \times 800 \times 2}{0{,}75} = 2{,}7 \times 10^{-3}\ \mathrm{T} = 2{,}7\ \mathrm{mT}$$

**v.** *Étape 1 : montrer la proportionnalité.* On calcule $B/I$ dans chaque colonne. Des mT divisés par des mA donnent directement des $\mathrm{T\,A^{-1}}$ :

| $I$ (mA) | 150 | 300 | 450 | 600 | 750 | 900 |
|---|---|---|---|---|---|---|
| $B/I$ ($10^{-3}\ \mathrm{T\,A^{-1}}$) | 6,67 | 6,67 | 6,56 | 6,83 | 6,68 | 6,61 |

Le rapport est constant à moins de 3 % près : $B$ est proportionnel à $I$, soit $B = k\,I$, avec en moyenne $k = 6{,}67 \times 10^{-3}\ \mathrm{T\,A^{-1}}$.

*Étape 2 : identifier.* Dans un solénoïde, $B = \mu_0\,n\,I$. Donc $k = \mu_0\,n$.

*Étape 3 : calculer.*

$$n = \frac{k}{\mu_0} = \frac{6{,}67 \times 10^{-3}}{4\pi \times 10^{-7}} = 5{,}3 \times 10^{3}\ \text{spires par mètre}$$

> **Variante graphique.** On peut aussi tracer $B = f(I)$, constater que les points sont alignés sur une droite passant par l'origine, et mesurer sa pente : on retrouve $k$.

> **Est-ce réaliste ?** 5300 spires par mètre, c'est 53 spires par centimètre. Avec un fil de 0,75 mm de diamètre, il faut quatre couches superposées : c'est une bobine de laboratoire ordinaire.

## Test 1 — Exercice 4 : des forces dans l'atome

*3,5 points.* Dans le modèle planétaire de l'atome d'hydrogène, un électron tourne autour d'un proton, à une distance $R$.

**Données :** $R = 53\ \mathrm{pm} = 5{,}3 \times 10^{-2}\ \mathrm{nm}$ ; $m_e = 9{,}11 \times 10^{-31}\ \mathrm{kg}$ ; $m_p = 1{,}67 \times 10^{-27}\ \mathrm{kg}$ ; $g = 9{,}8\ \mathrm{m\,s^{-2}}$ ; $k = 9{,}0 \times 10^{9}\ \mathrm{N\,m^{2}\,C^{-2}}$ ; $e$ est supposée connue. ($G$ est donnée dans l'exercice 5 : $6{,}67 \times 10^{-11}\ \mathrm{m^{3}\,kg^{-1}\,s^{-2}}$.)

- **i.** Écrire la loi de Coulomb, puis calculer la valeur de la force électrostatique $F_e$. *1 point*
- **ii.** Écrire la relation donnant la force de gravitation entre les deux particules, puis calculer sa valeur. *1 point*
- **iii.** Calculer le poids de chaque particule. *1 point*
- **iv.** Que conclure en comparant ces forces ? *0,5 point*

### Corrigé

On convertit d'abord : $R = 53\ \mathrm{pm} = 5{,}3 \times 10^{-11}\ \mathrm{m}$, donc $R^{2} = 2{,}81 \times 10^{-21}\ \mathrm{m^{2}}$.

**i.** Les deux charges valent $+e$ et $-e$ :

$$F_e = k\,\frac{\lvert q_p \rvert\,\lvert q_e \rvert}{R^{2}} = k\,\frac{e^{2}}{R^{2}} = \frac{9{,}0 \times 10^{9} \times (1{,}60 \times 10^{-19})^{2}}{(5{,}3 \times 10^{-11})^{2}} = 8{,}2 \times 10^{-8}\ \mathrm{N}$$

**ii.**

$$F_g = G\,\frac{m_p\,m_e}{R^{2}} = \frac{6{,}67 \times 10^{-11} \times 1{,}67 \times 10^{-27} \times 9{,}11 \times 10^{-31}}{(5{,}3 \times 10^{-11})^{2}} = 3{,}6 \times 10^{-47}\ \mathrm{N}$$

**iii.** Avec $P = m\,g$ :

- électron : $P_e = 9{,}11 \times 10^{-31} \times 9{,}8 = 8{,}9 \times 10^{-30}\ \mathrm{N}$ ;
- proton : $P_p = 1{,}67 \times 10^{-27} \times 9{,}8 = 1{,}6 \times 10^{-26}\ \mathrm{N}$.

**iv.** On compare en faisant des **rapports** :

$$\frac{F_e}{F_g} = \frac{8{,}2 \times 10^{-8}}{3{,}6 \times 10^{-47}} \approx 2 \times 10^{39} \qquad\qquad \frac{F_e}{P_p} \approx 5 \times 10^{18}$$

![Les quatre forces sur une échelle en puissances de dix.](figures/25-echelle-forces.svg)

La force électrique est **immensément** plus grande que toutes les autres. À l'échelle de l'atome, la gravitation et le poids sont négligeables : c'est la force électrique qui lie l'électron au proton et assure la cohésion de l'atome.

> **Piège de conversion.** $53\ \mathrm{pm}$, c'est $53 \times 10^{-12}\ \mathrm{m} = 5{,}3 \times 10^{-11}\ \mathrm{m}$. Oublier de convertir le picomètre fausse le résultat d'un facteur $10^{24}$, à cause du carré.

## Test 1 — Exercice 5 : peser la Terre

*3,5 points.*

**Données :** $G = 6{,}67 \times 10^{-11}\ \mathrm{m^{3}\,kg^{-1}\,s^{-2}}$ ; $g = 9{,}8\ \mathrm{m\,s^{-2}}$ ; $R_T = 6{,}371 \times 10^{3}\ \mathrm{km}$ ; longueur du pendule $l = 100\ \mathrm{cm}$.

**Méthode 1 : la gravitation**

- **i.** Montrer comment, en connaissant $G$ et en mesurant le poids d'un objet, on peut déterminer la masse $M_T$ de la Terre. Exprimer $M_T$ en fonction de $G$, $g_0$ et $R_T$. *1 point*
- **ii.** Calculer $M_T$. *0,5 point*

**Méthode 2 : le pendule.** La période d'une oscillation est $T = 2\pi\sqrt{\dfrac{l}{g}}$, avec $l$ en mètres. On a mesuré dix fois :

| Mesure | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $T$ (s) | 1,98 | 2,00 | 2,02 | 2,03 | 2,04 | 2,01 | 2,01 | 1,99 | 2,00 | 1,97 |

- **iii.** Déterminer la période moyenne. *1 point*
- **iv.** Exprimer puis calculer la valeur expérimentale de $g$. *1 point*

### Corrigé

**i.** On pose un objet de masse $m$ au sol. Son poids mesuré vaut $P = m\,g_0$, ce qui donne $g_0 = P/m$. Or ce poids est la force de gravitation exercée par la Terre, dont le centre est à la distance $R_T$ :

$$m\,g_0 = G\,\frac{M_T\,m}{R_T^{2}}$$

On simplifie par $m$, puis on isole $M_T$ :

$$g_0 = G\,\frac{M_T}{R_T^{2}} \qquad\Rightarrow\qquad M_T = \frac{g_0\,R_T^{2}}{G}$$

**ii.** Avec $R_T = 6{,}371 \times 10^{6}\ \mathrm{m}$ :

$$M_T = \frac{9{,}8 \times (6{,}371 \times 10^{6})^{2}}{6{,}67 \times 10^{-11}} = 6{,}0 \times 10^{24}\ \mathrm{kg}$$

**iii.** La somme des dix mesures vaut $20{,}05\ \mathrm{s}$ :

$$T_{\mathrm{moy}} = \frac{20{,}05}{10} = 2{,}005\ \mathrm{s}$$

Chaque mesure est donnée au centième, on retient donc $T_{\mathrm{moy}} \approx 2{,}01\ \mathrm{s}$, en gardant $2{,}005$ pour la suite du calcul.

**iv.** On élève au carré, puis on isole $g$ :

$$T^{2} = 4\pi^{2}\,\frac{l}{g} \qquad\Rightarrow\qquad g = \frac{4\pi^{2}\,l}{T^{2}} = \frac{4\pi^{2} \times 1{,}00}{(2{,}005)^{2}} = 9{,}82\ \mathrm{m\,s^{-2}}$$

> **Commentaire attendu.** La valeur trouvée est très proche de la valeur de référence $9{,}8\ \mathrm{m\,s^{-2}}$ : l'écart est de 0,2 %. La méthode du pendule est fiable. (Si tu as arrondi $T$ à $2{,}01\ \mathrm{s}$ avant de calculer, tu trouves $9{,}77$ : c'est acceptable, mais cela montre pourquoi on arrondit à la fin.)

## Test 2 — Devoir, partie 1 : l'expérience d'Oersted

*4 points.* En 1820, pendant un cours à Copenhague, Oersted remarque qu'une aiguille aimantée posée près d'un fil se met à bouger quand il branche la pile. Elle dévie d'autant plus qu'elle est proche du fil.

- **a.** Donner l'unité du champ magnétique et son symbole. *0,25 point*
- **b.** Donner le nom de l'appareil qui mesure le champ magnétique, et celui de la sonde utilisée en TP. *0,25 point*

On refait l'expérience. Le fil $AB$ est orienté Sud-Nord ($A$ au Sud, $B$ au Nord) et placé **sous** l'aiguille de la boussole. Sans courant, l'aiguille indique le Nord. On ferme l'interrupteur : l'aiguille dévie **vers la droite**, c'est-à-dire vers le Nord-Est.

- **c.** À l'aide de la règle de la main droite, faire un schéma indiquant le sens du courant, une ligne de champ à la distance $d$ du fil, son orientation, et la direction et le sens du champ qui fait dévier l'aiguille. *2 points*
- **d.** À la distance $d$ du fil, $B = \dfrac{\mu_0}{2\pi d}\,I$. Calculer $B$ pour $d = 1{,}00\ \mathrm{cm}$ et $I = 2500\ \mathrm{mA}$. *1 point*
- **e.** Le courant garde le même sens, mais la boussole est maintenant **sous** le fil. Dans quelle direction l'aiguille dévie-t-elle ? *0,5 point*

### Corrigé

**a.** Le **tesla**, symbole **T**.

**b.** Le **teslamètre**, équipé d'une **sonde à effet Hall**.

**c.** L'aiguille part du Nord vers l'Est. Le fil crée donc, à l'endroit de la boussole, un champ dirigé **vers l'Est**. La boussole est **au-dessus** du fil. On cherche dans quel sens mettre le pouce droit pour que les doigts, au-dessus du fil, aillent vers l'Est : il faut le pointer vers le **Nord**.

Le courant va donc de $A$ vers $B$, du **Sud vers le Nord**. Les lignes de champ sont des cercles centrés sur le fil :

![Schéma à rendre : le fil vu en coupe quand on regarde vers le Nord. Le courant s'éloigne ($\otimes$), les cercles tournent dans le sens horaire. Au-dessus du fil, le champ pointe vers l'Est.](figures/08-oersted-coupe.svg)

> **Ce que le schéma doit montrer.** Un fil avec une flèche $I$ ; un **cercle** de rayon $d$ centré sur le fil ; une **flèche** sur ce cercle ; et au point où se trouve la boussole, le vecteur $\vec{B}$ **tangent** au cercle, dirigé vers l'Est. Quatre éléments, deux points.

**d.** On convertit : $d = 1{,}00 \times 10^{-2}\ \mathrm{m}$ et $I = 2{,}500\ \mathrm{A}$.

$$B = \frac{\mu_0\,I}{2\pi d} = \frac{4\pi \times 10^{-7} \times 2{,}500}{2\pi \times 1{,}00 \times 10^{-2}} = 5{,}00 \times 10^{-5}\ \mathrm{T}$$

**e.** Sous le fil, les doigts vont dans l'autre sens : le champ pointe vers l'**Ouest**. L'aiguille dévie donc vers la **gauche**, vers le **Nord-Ouest**.

> **Ne pas se tromper avec le cours.** Le polycopié dit « courant Sud-Nord → déviation vers l'Ouest » : c'est le cas où la boussole est **sous** le fil, celui de la question **e**. La question **c** est le cas contraire. Toujours lire où se trouve la boussole.

## Test 2 — Devoir, partie 2 : lignes de champ et faces

*1,5 point.* On considère un solénoïde. Le courant $I$ arrive par la borne de droite et **monte** dans le brin de devant.

![Le solénoïde du sujet.](figures/29-enonce-solenoide.svg)

- **a.** Donner deux caractéristiques du champ magnétique $\vec{B}$ près du centre du solénoïde. *0,5 point*
- **b.** Ajouter les faces Nord et Sud sur le schéma, en justifiant. *0,5 point*
- **c.** Dessiner deux lignes de champ orientées autour d'un aimant droit, en indiquant clairement les pôles Nord et Sud. *0,5 point*

### Corrigé

**a.** Deux caractéristiques au choix parmi :

- sa **direction** est celle de l'axe du solénoïde ;
- son **sens** est donné par la règle de la main droite, ici vers la gauche ;
- sa **valeur** est $B = \mu_0\,n\,I$ ;
- il est **uniforme** près du centre.

**b.** Les doigts de la main droite suivent le courant, qui monte devant ; le pouce pointe vers la **gauche**. C'est par là que sortent les lignes de champ : face **Nord à gauche**, face **Sud à droite**.

![Les faces du solénoïde du sujet.](figures/12-solenoide-faces.svg)

**c.** À l'extérieur de l'aimant, les lignes vont du Nord vers le Sud. Il suffit d'en dessiner une au-dessus et une au-dessous de l'aimant, symétriques.

![Lignes de champ d'un aimant droit.](figures/04-aimant-droit.svg)

> **Ce qui fait perdre des points.** Oublier les flèches ; faire partir les lignes du Sud ; croiser deux lignes ; laisser une ligne s'arrêter en plein vide.

## Test 2 — Devoir, partie 3 : mesures sur un solénoïde

*4,5 points.* Chaque raisonnement doit montrer la formule littérale, le calcul, et le résultat avec l'unité et un nombre cohérent de chiffres significatifs.

**1.** Un solénoïde de longueur $L = 70\ \mathrm{cm}$ et de $N = 800$ spires est parcouru par $I = 2{,}0\ \mathrm{A}$. Calculer la valeur du champ au centre. *1 point*

**2.** On utilise un **autre** solénoïde, de longueur $L = 500\ \mathrm{mm}$, dont les $N$ spires sont réparties sur **quatre couches**. On mesure :

| $B$ (mT) | 0 | 0,39 | 0,78 | 1,41 | 1,94 | 2,72 | 4,28 |
|---|---|---|---|---|---|---|---|
| $I$ (mA) | 0 | 250 | 500 | 900 | 1250 | 1750 | 2750 |

- **a.** Définir un solénoïde. *0,5 point*
- **b.** Montrer à partir du tableau que $B$ est proportionnel à $I$ et calculer le coefficient de proportionnalité en unités SI. *1,5 point*
- **c.** Déterminer le nombre $n$ de spires par unité de longueur. *0,5 point*
- **d.** Déterminer $N$ et le nombre de spires par couche. *1 point*

### Corrigé

**1.** $L = 0{,}70\ \mathrm{m}$ :

$$B = \frac{\mu_0\,N\,I}{L} = \frac{4\pi \times 10^{-7} \times 800 \times 2{,}0}{0{,}70} = 2{,}9 \times 10^{-3}\ \mathrm{T} = 2{,}9\ \mathrm{mT}$$

**2.a.** Un solénoïde est un fil conducteur enroulé régulièrement en hélice, formant une bobine dont la longueur est grande devant le rayon.

**2.b.** On remplit les lignes vides du tableau avec le rapport $B/I$ :

| $B$ (mT) | 0,39 | 0,78 | 1,41 | 1,94 | 2,72 | 4,28 |
|---|---|---|---|---|---|---|
| $I$ (mA) | 250 | 500 | 900 | 1250 | 1750 | 2750 |
| $B/I$ ($10^{-3}\ \mathrm{T\,A^{-1}}$) | 1,56 | 1,56 | 1,57 | 1,55 | 1,55 | 1,56 |

Le rapport est constant (à 1 % près) : $B$ est **proportionnel** à $I$. Le coefficient de proportionnalité est la moyenne :

$$k = \frac{B}{I} = 1{,}56 \times 10^{-3}\ \mathrm{T\,A^{-1}}$$

![Le même résultat vu sur un graphique : les points sont alignés avec l'origine.](figures/22-graphe-test2.svg)

**2.c.** Par identification avec $B = \mu_0\,n\,I$ :

$$k = \mu_0\,n \qquad\Rightarrow\qquad n = \frac{k}{\mu_0} = \frac{1{,}56 \times 10^{-3}}{4\pi \times 10^{-7}} = 1{,}24 \times 10^{3}\ \text{spires par mètre}$$

**2.d.** $L = 500\ \mathrm{mm} = 0{,}500\ \mathrm{m}$ :

$$N = n\,L = 1{,}24 \times 10^{3} \times 0{,}500 = 620\ \text{spires}$$

Réparties sur quatre couches : $\dfrac{620}{4} = 155$ spires par couche.

> **Trois conversions, trois pièges.** $\mathrm{mT/mA}$ donne directement des $\mathrm{T\,A^{-1}}$ ; $500\ \mathrm{mm}$ font $0{,}500\ \mathrm{m}$ ; et $n$ est par **mètre**, pas par millimètre.

## Test 2 — Partie Cu–O : autour de la liaison ionique

*5 points. Les constantes sont à prendre avec 4 chiffres significatifs :* $e = 1{,}602 \times 10^{-19}\ \mathrm{C}$, $\varepsilon_0 = 8{,}854 \times 10^{-12}\ \mathrm{F\,m^{-1}}$.

Dans un cristal de sulfate de cuivre, un ion cuivrique $\mathrm{Cu^{2+}}$ est entouré de six atomes d'oxygène. Pour simplifier, on considère que **deux seulement** portent une charge, $q_O = -e$. Ils sont de part et d'autre du cuivre, sur la même droite, chacun à $186{,}7\ \mathrm{pm}$ (distance entre les centres).

![La géométrie simplifiée. Seuls les deux oxygènes de l'axe horizontal sont chargés.](figures/28-enonce-cuivre-oxygene.svg)

- **Q1.** Exprimer puis calculer la force exercée par l'ion cuivrique sur chacun des deux ions oxygène. *1 point*
- **Q2.** Cette force est-elle attractive ou répulsive ? Justifier. *1 point*
- **Q3.** Exprimer puis calculer la valeur du champ électrique créé par l'ion cuivrique à l'endroit d'un ion oxygène. *1 point*
- **Q4.** L'ion cuivrique est assimilé à une charge ponctuelle. Caractériser son champ par **deux adjectifs**, puis représenter **trois lignes de champ**. *1 point*
- **Q5.** Que dire du champ électrique total créé par les **deux ions oxygène** à l'endroit de l'ion cuivrique ? Justifier. *1 point*

### Corrigé

**Q1.** Les charges sont $q_{Cu} = +2e$ et $q_O = -e$. La loi de Coulomb donne :

$$F = \frac{1}{4\pi\varepsilon_0} \times \frac{\lvert q_{Cu} \rvert\,\lvert q_O \rvert}{r^{2}} = \frac{1}{4\pi\varepsilon_0} \times \frac{2e^{2}}{r^{2}}$$

$$F = \frac{1}{4\pi \times 8{,}854 \times 10^{-12}} \times \frac{2 \times (1{,}602 \times 10^{-19})^{2}}{(186{,}7 \times 10^{-12})^{2}} = 1{,}323 \times 10^{-8}\ \mathrm{N}$$

Les deux ions oxygène ont la même charge et sont à la même distance : la valeur est la **même** pour les deux.

**Q2.** Elle est **attractive**, car les deux charges sont de **signes opposés** ($+2e$ et $-e$).

**Q3.** *Méthode rapide* : on connaît déjà la force, et le champ est la force par unité de charge :

$$E = \frac{F}{\lvert q_O \rvert} = \frac{F}{e} = \frac{1{,}323 \times 10^{-8}}{1{,}602 \times 10^{-19}} = 8{,}26 \times 10^{10}\ \mathrm{V\,m^{-1}}$$

*Méthode directe* : $E = \dfrac{1}{4\pi\varepsilon_0} \times \dfrac{2e}{r^{2}}$ donne $8{,}261 \times 10^{10}\ \mathrm{V\,m^{-1}}$.

> **8,258 ou 8,261 ?** Le corrigé distribué donne $8{,}258 \times 10^{10}$. C'est ce qu'on obtient en réutilisant la force **déjà arrondie** à $1{,}323 \times 10^{-8}$. Sans arrondi intermédiaire, on trouve $8{,}261 \times 10^{10}$. L'écart est de 0,04 % : les deux réponses sont justes.

**Q4.** Le champ est **radial** (porté par les rayons) et **centrifuge** (il s'éloigne du centre, car la charge est positive).

![Trois lignes de champ : des demi-droites partant de l'ion, fléchées vers l'extérieur.](figures/19-cuivre-lignes.svg)

**Q5.** Le champ total est **nul**. Les deux ions oxygène ont la même charge et sont à la même distance du cuivre, donc leurs champs ont la **même valeur** et la **même direction**. Mais ils sont de part et d'autre : leurs **sens sont opposés**.

$$\vec{E}_{\mathrm{total}} = \vec{E_1} + \vec{E_2} = \vec{0}$$

![Les forces sur les deux oxygènes, et les deux champs qui se compensent à la place du cuivre.](figures/18-cuivre-oxygene.svg)

> **Autre justification acceptée.** L'ion cuivrique subit deux forces égales et opposées, donc une force totale nulle ; or $\vec{F} = q\,\vec{E}_{\mathrm{total}}$, donc $\vec{E}_{\mathrm{total}} = \vec{0}$.

## Test 2 — Partie couleurs : séparer le bleu et le magenta

*6,5 points.* Une bande de papier est imbibée d'une solution conductrice. On y dépose une goutte d'un mélange de deux solutions :

- le sulfate de cuivre, **bleu** à cause de l'ion cuivrique $\mathrm{Cu^{2+}}$ ;
- le permanganate de potassium, **magenta** à cause de l'ion permanganate $\mathrm{MnO_4^{-}}$.

Les deux extrémités de la bande sont pincées entre des conducteurs métalliques reliés à un générateur. La borne $+$ est du côté gauche. La tension est de $6{,}0\ \mathrm{V}$ et la bande mesure $5{,}0\ \mathrm{cm}$.

![Le montage : la goutte est déposée au milieu de la bande.](figures/30-enonce-bandelette.svg)

- **Q6.** Faire un schéma avec le générateur, les deux armatures et les charges $+$ et $-$ des plaques. *0,5 point*
- **Q7.** a. Nommer ce dispositif formé de deux plaques chargées. b. Nommer le milieu situé entre les plaques. c. Citer une utilisation technologique. *0,75 point*
- **Q8.** Donner les trois caractéristiques du vecteur champ électrique dans ce dispositif. *1,25 point*
- **Q9.** Représenter ce champ sur le schéma, à l'échelle 1 cm pour $100\ \mathrm{V\,m^{-1}}$. *0,5 point*
- **Q10.** Donner l'expression vectorielle et la valeur de la force électrique sur un ion cuivrique, puis sur un ion permanganate. *1,5 point*
- **Q11.** Expliquer dans quel sens migre chaque couleur. Prévoir, en justifiant, laquelle migrera a priori le plus vite. *2 points*

### Corrigé

**Q6 et Q9.** La plaque reliée à la borne $+$ porte des charges $+$, l'autre des charges $-$.

![Le schéma complet, avec le champ et les deux forces.](figures/20-electrophorese.svg)

**Q7.** a. Un **condensateur** (plan). b. Le **diélectrique**. c. Par exemple l'électrophorèse, un capteur capacitif (écran tactile), le flash d'un appareil photo.

**Q8.** Le champ est uniforme :

- **direction** : perpendiculaire aux plaques ;
- **sens** : de la plaque positive vers la plaque négative ;
- **valeur** : $E = \dfrac{U}{d} = \dfrac{6{,}0}{5{,}0 \times 10^{-2}} = 1{,}2 \times 10^{2}\ \mathrm{V\,m^{-1}}$.

**Q9.** Longueur de la flèche : $\dfrac{120}{100} = 1{,}2\ \mathrm{cm}$, dessinée de la plaque $+$ vers la plaque $-$.

**Q10.** On applique $\vec{F} = q\,\vec{E}$ :

| Ion | Expression vectorielle | Valeur |
|---|---|---|
| $\mathrm{Cu^{2+}}$, $q = +2e$ | $\vec{F}_{Cu} = +2e\,\vec{E}$ | $2 \times 1{,}602 \times 10^{-19} \times 120 = 3{,}8 \times 10^{-17}\ \mathrm{N}$ |
| $\mathrm{MnO_4^{-}}$, $q = -e$ | $\vec{F}_{MnO_4} = -e\,\vec{E}$ | $1{,}602 \times 10^{-19} \times 120 = 1{,}9 \times 10^{-17}\ \mathrm{N}$ |

> **Le signe moins est dans le vecteur, pas dans la valeur.** $-e\,\vec{E}$ signifie « sens opposé à $\vec{E}$ ». La valeur de la force, elle, est toujours positive.

**Q11.** *Le sens.*

- L'ion cuivrique est positif : $\vec{F}_{Cu}$ a le sens de $\vec{E}$. La couleur **bleue** se déplace vers la plaque **négative**.
- L'ion permanganate est négatif : $\vec{F}_{MnO_4}$ est opposée à $\vec{E}$. La couleur **magenta** se déplace vers la plaque **positive**.

![**Animation.** La goutte se sépare en deux taches.](figures/anim-06-migration.svg)

*La vitesse.* La force sur l'ion cuivrique est **deux fois plus grande**, car sa charge est double. A priori, c'est donc la couleur **bleue** qui migre le plus vite.

> **Pourquoi « a priori » ?** La vitesse dépend aussi du frottement dans le papier mouillé, donc de la taille de l'ion et des molécules d'eau qu'il entraîne. L'énoncé demande une prévision à partir des seules forces : c'est la réponse ci-dessus.

---

# Partie E — Les champs au travail

Quatre appareils où les notions du chapitre servent directement. Chacun peut être cité comme « application » dans un test.

## E.1. Le cyclotron et la protonthérapie

> **TL;DR.** Pour détruire une tumeur au fond de l'œil, on lui envoie des protons lancés à plus de 100 000 km/s. Un cyclotron les amène à cette vitesse sur moins d'un mètre et demi de diamètre, en repassant plus d'un millier de fois dans la même fente.

Une radiothérapie classique utilise des rayons X, qui abîment aussi les tissus situés avant et après la tumeur. Un proton, lui, dépose l'essentiel de son énergie **juste avant de s'arrêter**. En choisissant sa vitesse, on choisit la profondeur atteinte.

![**Animation.** Le trajet d'un proton dans un cyclotron.](figures/anim-05-cyclotron.svg)

Pourquoi enrouler la trajectoire ? Une seule traversée de la zone A, sous 50 kV, donne une vitesse d'environ $3 \times 10^{6}\ \mathrm{m\,s^{-1}}$. C'est trop peu. Le champ magnétique ramène le proton à l'entrée de la fente, encore et encore : la **même** tension sert plus d'un millier de fois.

> **Le détail remarquable.** Plus le proton va vite, plus son cercle est grand, exactement dans la même proportion. Chaque demi-tour dure donc **toujours le même temps**, environ $2 \times 10^{-8}\ \mathrm{s}$ pour $B = 1{,}7\ \mathrm{T}$. C'est ce qui permet d'utiliser une tension alternative de fréquence fixe.

> **À retenir pour les exercices**
>
> - Rôle de $\vec{E}$ : **accélérer**. Rôle de $\vec{B}$ : **faire tourner**. Ne pas les échanger.
> - Le champ magnétique ne donne **aucune énergie** au proton, car sa force est perpendiculaire au mouvement.
> - La tension est alternative pour que $\vec{E}$ change de sens entre deux passages.

## E.2. Le défibrillateur et le flash : des condensateurs

> **TL;DR.** Une pile donne beaucoup d'énergie, mais lentement. Un condensateur en stocke peu, mais la rend d'un coup. Le flash d'un appareil photo et le défibrillateur exploitent cette différence.

Dans un défibrillateur, un condensateur est chargé pendant quelques secondes sous une tension élevée, puis déchargé en quelques millièmes de seconde à travers la poitrine du patient.

> **Exemple résolu.**
> *Un condensateur de $150\ \mathrm{µF}$ est chargé sous $2{,}0\ \mathrm{kV}$. Quelle énergie contient-il ?*
> $$E = \tfrac{1}{2}\,C\,U^{2} = 0{,}5 \times 150 \times 10^{-6} \times (2{,}0 \times 10^{3})^{2} = 3{,}0 \times 10^{2}\ \mathrm{J}$$

C'est aussi un régime transitoire : pour que la décharge soit brève, le produit $RC$ doit être petit.

> **À retenir pour les exercices**
>
> - $E = \tfrac{1}{2}CU^{2}$ avec $C$ en **farads** : $150\ \mathrm{µF} = 150 \times 10^{-6}\ \mathrm{F}$.
> - Applications faciles à citer : flash, défibrillateur, écran tactile.
> - $RC$ petit → charge et décharge rapides.

## E.3. L'IRM : un solénoïde géant

> **TL;DR.** Le tunnel d'un appareil d'IRM est l'intérieur d'un solénoïde : on y a besoin d'un champ intense **et** uniforme, exactement ce que donne une longue bobine.

Le patient est allongé dans l'axe d'une grande bobine qui crée un champ de 1,5 à 3 T, soit plusieurs dizaines de milliers de fois le champ terrestre. La formule $B = \mu_0\,n\,I$ montre la difficulté : avec un fil de cuivre ordinaire, le courant nécessaire ferait fondre la bobine. On utilise donc des fils **supraconducteurs**, refroidis à $-269\ \mathrm{°C}$, qui conduisent sans chauffer.

> **Exemple résolu.**
> *Quelle densité de spires faut-il pour obtenir $1{,}5\ \mathrm{T}$ avec $I = 500\ \mathrm{A}$ ?*
> $$n = \frac{B}{\mu_0\,I} = \frac{1{,}5}{4\pi \times 10^{-7} \times 500} = 2{,}4 \times 10^{3}\ \text{spires par mètre}$$

> **À retenir pour les exercices**
>
> - Pour augmenter $B$, on ne peut jouer que sur $n$ et sur $I$.
> - Le champ est uniforme **au centre** : c'est là que se fait l'image.
> - Une bobine avec un noyau de fer donne un champ beaucoup plus grand : c'est un **électroaimant**.

## E.4. L'électrophorèse

> **TL;DR.** L'expérience du papier filtre du test 2 est une vraie technique de laboratoire. Elle sépare des molécules selon leur charge et leur taille : analyses de sang, empreintes génétiques.

On dépose un mélange sur un gel placé dans un champ électrique uniforme. Les molécules chargées migrent :

- le **signe** de la charge décide du **sens** ;
- la **valeur** de la charge augmente la force $F = \lvert q\rvert E$ ;
- la **taille** freine : une grosse molécule se faufile moins facilement.

Des fragments d'ADN, tous négatifs, partent dans le même sens, mais les plus courts vont plus loin. On obtient des bandes, comparables d'une personne à l'autre.

> **À retenir pour les exercices**
>
> - Ion positif → vers la plaque $\ominus$ ; ion négatif → vers la plaque $\oplus$.
> - À champ égal, la force est proportionnelle à la charge : $2e$ subit le double de $e$.
> - Pour aller plus vite, on augmente $U$ ou on raccourcit la bande, car $E = U/d$.

---

# Partie F — Méthode, erreurs et auto-test

## F.1. Quelle formule pour quelle question ?

> **TL;DR.** Un tableau pour passer de la phrase de l'énoncé à la formule, puis cinq étapes pour rédiger. À relire la veille.

| L'énoncé parle de… | Formule | Page à revoir |
|---|---|---|
| deux masses, la Lune, la Terre | $F = G\,m_1m_2/d^{2}$, $g = GM/d^{2}$ | A.2 |
| un poids | $P = m\,g$ | A.2 |
| un pendule | $T = 2\pi\sqrt{l/g}$ | A.3 |
| deux charges, deux ions | $F = \lvert q_1q_2\rvert/(4\pi\varepsilon_0 r^{2})$ | A.7 |
| deux plaques, un condensateur | $E = U/d$ ; énergie $\tfrac{1}{2}CU^{2}$ | A.8 |
| une particule entre deux plaques | $\vec{F} = q\vec{E}$, $\vec{a} = q\vec{E}/m$ | A.9 |
| un fil droit | $B = \mu_0 I/(2\pi d)$ | 3.1 |
| une bobine, un solénoïde | $B = \mu_0 N I/L$ | 4 |
| un tableau de $B$ et $I$ | $k = B/I$, puis $n = k/\mu_0$ | A.11 |

### La rédaction en cinq étapes

1. **Schéma.** Avec les sens : courant, charges, axes.
2. **Conversions** en unités SI, écrites avant le calcul.
3. **Formule littérale**, dans laquelle on isole l'inconnue **en lettres**.
4. **Application numérique** en une seule fois, sans arrondi intermédiaire.
5. **Résultat** : unité, chiffres significatifs, et un coup d'œil à l'ordre de grandeur.

### Quand on demande un vecteur

Trois lignes, toujours les mêmes : **Direction : … Sens : … Valeur : …** C'est ainsi que les deux tests distribuent les points.

> **À retenir pour les exercices**
>
> - Lire d'abord le **verbe** : *citer* (un mot suffit), *exprimer* (une formule), *calculer* (un nombre et une unité), *justifier* (une phrase avec « car »).
> - Le nombre de points indique le nombre d'éléments attendus : 1,5 point pour trois caractéristiques, soit 0,5 chacune.
> - Fil → $2\pi d$ au dénominateur ; solénoïde → $L$ au dénominateur.

## F.2. Les erreurs classiques

> **TL;DR.** Les onze erreurs les plus probables sur ces deux tests, avec leur correction.

| Erreur | Correction |
|---|---|
| Laisser $L$ en cm ou $I$ en mA | tout en m et en A **avant** le calcul |
| Laisser $R_T$ en km | $6{,}371 \times 10^{6}\ \mathrm{m}$ |
| Oublier le $\pi$ de $\mu_0 = 4\pi \times 10^{-7}$ | $\mu_0 \approx 1{,}257 \times 10^{-6}$ |
| Utiliser $1/d^{2}$ pour un fil | pour un fil, c'est $1/d$ |
| Réciter « Sud-Nord → Ouest » | vérifier si la boussole est au-dessus ou au-dessous du fil |
| Se servir de la main gauche en écrivant de la droite ! | poser le stylo, puis prendre la main **droite** |
| Mettre $x$ dans le champ d'un condensateur | le champ est **uniforme**, sans $x$ |
| Donner la valeur d'un champ quand on demande ses caractéristiques | ajouter **direction** et **sens** |
| Confondre $n$ et $N$ | $n$ est par mètre, $N$ est le total |
| Prouver la proportionnalité avec un seul point | calculer **tous** les rapports |
| Écrire une force négative | la valeur est positive ; le signe va dans le vecteur |

> **À retenir pour les exercices**
>
> - Trois conversions à vérifier systématiquement : **cm → m**, **mA → A**, **mT → T**.
> - Deux lois en $1/d^{2}$ (masses, charges), une en $1/d$ (fil), et un champ qui ne dépend **pas** de la distance (solénoïde, condensateur).
> - Une réponse sans unité est une réponse fausse.

## F.3. Auto-test

1. Quelle est l'unité du champ magnétique ? Avec quel appareil le mesure-t-on ?
2. Le courant d'un fil vertical monte. Vu de dessus, dans quel sens tournent les lignes de champ ?
3. On triple la distance à un fil. Que devient $B$ ?
4. On double à la fois le nombre de spires et la longueur d'un solénoïde. Que devient $B$ ?
5. Un solénoïde a 300 spires sur 15 cm. Que vaut $n$ ?
6. Par quelle face les lignes de champ sortent-elles d'un solénoïde ?
7. Comment s'appelle l'isolant entre les armatures d'un condensateur ?
8. On double la tension d'un condensateur. Que devient l'énergie stockée ?
9. Un ion $\mathrm{Ca^{2+}}$ est placé entre deux plaques chargées. Vers laquelle va-t-il ?
10. Un champ magnétique peut-il augmenter la vitesse d'un proton ?
11. À une distance de $2R_T$ du centre de la Terre, que vaut $g$ ?
12. On quadruple la longueur d'un pendule. Que devient sa période ?

### Réponses

1. Le **tesla** (T) ; avec un **teslamètre** à sonde de Hall.
2. Dans le sens **antihoraire** : le pouce pointe vers toi, les doigts tournent dans ce sens.
3. Il est divisé par **3** (et non par 9).
4. **Rien** : $n = N/L$ n'a pas changé.
5. $n = 300/0{,}15 = 2{,}0 \times 10^{3}$ spires par mètre.
6. Par la face **Nord**.
7. Le **diélectrique**.
8. Elle est multipliée par **4**, car $E = \tfrac{1}{2}CU^{2}$.
9. Vers la plaque **négative** : il est positif, il suit le sens de $\vec{E}$.
10. **Non.** Sa force est toujours perpendiculaire à la vitesse : elle change la direction, pas la valeur.
11. Il est divisé par $2^{2} = 4$ : $9{,}8/4 \approx 2{,}5\ \mathrm{N\,kg^{-1}}$.
12. Elle est multipliée par $\sqrt{4} = 2$.

---

# Partie G — Entraînement supplémentaire

> **Origine de ces exercices.** Les énoncés qui suivent sont **adaptés en français** des chapitres 8 (*Gravitational Forces and Fields*), 9 (*Simple Harmonic Motion*), 18 (*Magnetic Fields*) et 22 (*Capacitors*) de *Advanced Physics for You*, de K. Johnson, S. Hewett, S. Holt et J. Miller (Oxford University Press, 2<sup>e</sup> édition, 2015). Les situations et les valeurs numériques sont conservées, les textes ont été réécrits et les corrigés entièrement rédigés ici. Pour les énoncés d'origine, les figures et le reste des chapitres, réfère-toi au manuel.
>
> **Données utiles :** $\mu_0 = 4\pi \times 10^{-7}\ \mathrm{T\,m\,A^{-1}}$ ; $G = 6{,}67 \times 10^{-11}\ \mathrm{N\,m^{2}\,kg^{-2}}$ ; $k = 9{,}0 \times 10^{9}\ \mathrm{N\,m^{2}\,C^{-2}}$ ; $e = 1{,}6 \times 10^{-19}\ \mathrm{C}$ ; $g = 9{,}81\ \mathrm{N\,kg^{-1}}$ ; masse de la Terre $6{,}00 \times 10^{24}\ \mathrm{kg}$ ; rayon de la Terre $6{,}4 \times 10^{6}\ \mathrm{m}$.

## G.1. Questions de cours

**1.** Compléter, à propos du champ magnétique :

a) Plus les lignes de champ sont ……, plus le champ est intense.
b) Autour d'un fil droit parcouru par un courant, les lignes de champ sont des …… centrés sur le …… .
c) À l'intérieur d'un solénoïde, les lignes de champ sont …… et régulièrement …… : le champ y est …… .
d) À l'extérieur, le champ d'un solénoïde ressemble à celui d'un …… .
e) Pour augmenter le champ d'un solénoïde, on peut augmenter le nombre de spires par …… ou l'…… du courant.

> **Corrigé.** a) serrées — b) cercles ; fil — c) parallèles ; espacées ; uniforme — d) aimant droit — e) mètre ; intensité.

**2.** Compléter, à propos de la gravitation :

a) La force de gravitation entre deux objets dépend de leurs …… et de leur …… .
b) Si la distance double, la force est …… par …… .
c) Vu de loin, le champ de gravitation de la Terre a une forme …… .
d) Au sol, le champ $g$ vaut environ …… $\mathrm{N\,kg^{-1}}$.

> **Corrigé.** a) masses ; distance — b) divisée ; 4 — c) radiale — d) 9,81.

**3.** Compléter, à propos du condensateur, puis répondre à la question :

a) Pendant la charge, une armature devient …… et l'autre devient …… , de la même quantité.
b) La charge s'arrête quand la …… aux bornes du condensateur est égale à celle du …… .
c) Si la tension double, l'…… stockée est multipliée par 4.
d) Comment peut-il y avoir un courant dans le circuit, alors qu'aucune charge ne traverse l'isolant ?

> **Corrigé.** a) positive ; négative — b) tension ; générateur — c) énergie.
> d) Les électrons s'accumulent sur une armature, et leur présence en repousse autant hors de l'autre armature. Des charges circulent donc dans les **fils**, des deux côtés, sans jamais franchir l'isolant. Ce courant cesse quand la charge est terminée.

## G.2. Gravitation et pendule

**4.** Une masse de $2{,}0\ \mathrm{kg}$ est posée au sol.
a) Calculer son poids avec $P = m\,g$. b) Calculer la force de gravitation que la Terre exerce sur elle avec la loi de Newton. c) Que remarque-t-on ?

> **Corrigé.** a) $P = 2{,}0 \times 9{,}81 = 19{,}6\ \mathrm{N}$, soit $20\ \mathrm{N}$.
> b) $F = G\,\dfrac{M_T\,m}{R_T^{2}} = \dfrac{6{,}67 \times 10^{-11} \times 6{,}00 \times 10^{24} \times 2{,}0}{(6{,}4 \times 10^{6})^{2}} = 19{,}5\ \mathrm{N}$, soit $20\ \mathrm{N}$.
> c) Les deux résultats sont égaux, aux arrondis des données près : **le poids est la force de gravitation**. C'est cette égalité qui permet de peser la Terre.

**5.** Deux protons (masse $1{,}67 \times 10^{-27}\ \mathrm{kg}$) sont distants de $1{,}40 \times 10^{-14}\ \mathrm{m}$.
a) Calculer la force de gravitation entre eux. b) Calculer la force électrique entre eux. c) Laquelle l'emporte, et est-elle attractive ou répulsive ?

> **Corrigé.** a) $F_g = \dfrac{6{,}67 \times 10^{-11} \times (1{,}67 \times 10^{-27})^{2}}{(1{,}40 \times 10^{-14})^{2}} = 9{,}5 \times 10^{-37}\ \mathrm{N}$.
> b) $F_e = \dfrac{9{,}0 \times 10^{9} \times (1{,}6 \times 10^{-19})^{2}}{(1{,}40 \times 10^{-14})^{2}} = 1{,}2\ \mathrm{N}$.
> c) La force électrique est environ $10^{36}$ fois plus grande. Elle est **répulsive** (deux charges positives), alors que la gravitation est attractive. Si les noyaux tiennent malgré tout, c'est grâce à une autre force, l'interaction forte.

**6.** Deux billes dont les centres sont distants de $1{,}0\ \mathrm{m}$ s'attirent avec une force de $8{,}0 \times 10^{-14}\ \mathrm{N}$. Que devient cette force si on les éloigne à $4{,}0\ \mathrm{m}$ ? Répondre sans utiliser $G$.

> **Corrigé.** La distance est multipliée par 4, la force est donc divisée par $4^{2} = 16$ : $F = \dfrac{8{,}0 \times 10^{-14}}{16} = 5{,}0 \times 10^{-15}\ \mathrm{N}$.

**7.** Une étoile de rayon $1{,}2 \times 10^{6}\ \mathrm{m}$ a une masse de $1{,}5 \times 10^{30}\ \mathrm{kg}$. Calculer le champ de gravitation :
a) à sa surface ; b) à $1{,}0 \times 10^{6}\ \mathrm{m}$ **au-dessus** de sa surface.

> **Corrigé.** a) $g = \dfrac{G\,M}{R^{2}} = \dfrac{6{,}67 \times 10^{-11} \times 1{,}5 \times 10^{30}}{(1{,}2 \times 10^{6})^{2}} = 6{,}9 \times 10^{7}\ \mathrm{N\,kg^{-1}}$.
> b) La distance se compte depuis le **centre** : $d = 1{,}2 \times 10^{6} + 1{,}0 \times 10^{6} = 2{,}2 \times 10^{6}\ \mathrm{m}$. Donc $g = \dfrac{6{,}67 \times 10^{-11} \times 1{,}5 \times 10^{30}}{(2{,}2 \times 10^{6})^{2}} = 2{,}1 \times 10^{7}\ \mathrm{N\,kg^{-1}}$.

**8.** Prendre $g = 9{,}81\ \mathrm{m\,s^{-2}}$.
a) Quelle est la période d'un pendule de longueur $2{,}0\ \mathrm{m}$ ? b) Quelle longueur donner à un pendule pour que sa période soit de $2{,}00\ \mathrm{s}$ ?

> **Corrigé.** a) $T = 2\pi\sqrt{\dfrac{l}{g}} = 2\pi\sqrt{\dfrac{2{,}0}{9{,}81}} = 2{,}8\ \mathrm{s}$.
> b) $T^{2} = 4\pi^{2}\,l/g$, donc $l = \dfrac{g\,T^{2}}{4\pi^{2}} = \dfrac{9{,}81 \times 2{,}00^{2}}{4\pi^{2}} = 0{,}994\ \mathrm{m}$. C'est presque exactement un mètre : on retrouve le pendule du test 1.

**9.** Un pendule bat avec une période de $2{,}0\ \mathrm{s}$ sur la Terre. On l'emporte sur la Lune, où $g = 1{,}62\ \mathrm{N\,kg^{-1}}$. Sa période augmente-t-elle ou diminue-t-elle ? La calculer.

> **Corrigé.** $g$ est au dénominateur : s'il diminue, $T$ **augmente**. La longueur ne change pas, donc le rapport des périodes est $\dfrac{T_L}{T_T} = \sqrt{\dfrac{g_T}{g_L}} = \sqrt{\dfrac{9{,}81}{1{,}62}} = 2{,}46$.
> $T_L = 2{,}0 \times 2{,}46 = 4{,}9\ \mathrm{s}$. Le pendule oscille au ralenti.

**10.** On mesure la période d'un pendule pour plusieurs longueurs :

| $l$ (m) | 0,20 | 0,40 | 0,80 | 1,60 | 3,20 |
|---|---|---|---|---|---|
| $T$ (s) | 0,90 | 1,25 | 1,80 | 2,53 | 3,59 |

a) $T$ est-elle proportionnelle à $l$ ? b) Montrer que $T^{2}$ est proportionnel à $l$. c) En déduire $g$.

> **Corrigé.** a) Non : quand $l$ double de 0,20 à 0,40 m, $T$ passe de 0,90 à 1,25 s, elle ne double pas.
> b) Les rapports $T^{2}/l$ valent $4{,}05$ ; $3{,}91$ ; $4{,}05$ ; $4{,}00$ ; $4{,}03\ \mathrm{s^{2}\,m^{-1}}$. Ils sont constants à quelques pour cent près : $T^{2}$ est proportionnel à $l$, de moyenne $4{,}01\ \mathrm{s^{2}\,m^{-1}}$.
> c) La théorie donne $T^{2} = \dfrac{4\pi^{2}}{g}\,l$, donc le coefficient vaut $\dfrac{4\pi^{2}}{g}$, et $g = \dfrac{4\pi^{2}}{4{,}01} = 9{,}8\ \mathrm{m\,s^{-2}}$.
> *C'est la même méthode que pour $B$ et $I$ : des rapports constants, une moyenne, une identification.*

## G.3. Champ magnétique d'un fil

**11.** Quelle est la valeur du champ magnétique à $5{,}0\ \mathrm{cm}$ d'un long fil droit parcouru par un courant de $4{,}0\ \mathrm{A}$ ?

> **Corrigé.** $B = \dfrac{\mu_0\,I}{2\pi d} = \dfrac{4\pi \times 10^{-7} \times 4{,}0}{2\pi \times 5{,}0 \times 10^{-2}} = 1{,}6 \times 10^{-5}\ \mathrm{T}$, soit $16\ \mathrm{µT}$ : un peu moins que la composante horizontale du champ terrestre.

**12.** Le champ créé en un point par un long fil parcouru par $2{,}0\ \mathrm{A}$ vaut $2{,}0 \times 10^{-5}\ \mathrm{T}$. À quelle distance du fil se trouve ce point ?

> **Corrigé.** On isole $d$ : $d = \dfrac{\mu_0\,I}{2\pi B} = \dfrac{4\pi \times 10^{-7} \times 2{,}0}{2\pi \times 2{,}0 \times 10^{-5}} = 2{,}0 \times 10^{-2}\ \mathrm{m}$, soit $2{,}0\ \mathrm{cm}$.

**13.** Un fil vertical est parcouru par un courant de $5{,}0\ \mathrm{A}$. En promenant une boussole autour du fil, on trouve à $50\ \mathrm{mm}$ un point où le champ horizontal total est **nul**.
a) Comment est-ce possible ? b) En déduire la composante horizontale du champ terrestre.

> **Corrigé.** a) En ce point, le champ du fil et le champ terrestre ont la même valeur et des sens **opposés** : leur somme vectorielle est nulle.
> b) $B_h = B_{\mathrm{fil}} = \dfrac{4\pi \times 10^{-7} \times 5{,}0}{2\pi \times 50 \times 10^{-3}} = 2{,}0 \times 10^{-5}\ \mathrm{T}$. C'est la valeur utilisée dans l'exercice 5 du cours.

**14.** Deux longs fils verticaux $P$ et $Q$, distants de $10\ \mathrm{mm}$, sont parcourus par des courants de **même sens** : $4{,}0\ \mathrm{A}$ dans $P$ et $1{,}0\ \mathrm{A}$ dans $Q$. À quelle distance de $P$, entre les deux fils, le champ total est-il nul ?

> **Corrigé.** Entre deux courants de même sens, les deux champs sont de sens opposés : ils peuvent s'annuler. Soit $x$ la distance à $P$, en mm ; la distance à $Q$ est $10 - x$.
> $\dfrac{\mu_0 \times 4{,}0}{2\pi x} = \dfrac{\mu_0 \times 1{,}0}{2\pi(10 - x)}$, soit $4{,}0\,(10 - x) = x$, donc $x = 8{,}0\ \mathrm{mm}$.
> Le point est plus proche du fil où le courant est le plus **faible**, ce qui est logique.

## G.4. Champ magnétique d'un solénoïde

**15.** Un solénoïde de $40\ \mathrm{cm}$ de long compte $1200$ spires. Quelle est la valeur du champ en son centre quand il est parcouru par $2{,}5\ \mathrm{A}$ ?

> **Corrigé.** $B = \dfrac{\mu_0\,N\,I}{L} = \dfrac{4\pi \times 10^{-7} \times 1200 \times 2{,}5}{0{,}40} = 9{,}4 \times 10^{-3}\ \mathrm{T}$, soit $9{,}4\ \mathrm{mT}$.

**16.** Un solénoïde supporte au maximum un courant de $10\ \mathrm{A}$. On veut un champ de $0{,}20\ \mathrm{T}$.
a) Combien de spires par mètre faut-il ? b) Le fil a un diamètre de $1{,}0\ \mathrm{mm}$. Combien de couches faut-il superposer ?

> **Corrigé.** a) $n = \dfrac{B}{\mu_0\,I} = \dfrac{0{,}20}{4\pi \times 10^{-7} \times 10} = 1{,}6 \times 10^{4}$ spires par mètre.
> b) Avec un fil de $1{,}0\ \mathrm{mm}$, une couche contient au plus 1000 spires par mètre. Il faut donc **16 couches**. On comprend pourquoi les bobines des exercices sont souvent « réparties sur plusieurs couches ».

## G.5. Condensateur et particules chargées

**17.** Un condensateur branché sur une alimentation de $12\ \mathrm{V}$ reçoit une charge de $6{,}0\ \mathrm{µC}$.
a) Quelle est sa capacité ? b) Quelle énergie a-t-il stockée ?

> **Corrigé.** a) $C = \dfrac{Q}{U} = \dfrac{6{,}0 \times 10^{-6}}{12} = 5{,}0 \times 10^{-7}\ \mathrm{F}$, soit $0{,}50\ \mathrm{µF}$.
> b) $E = \tfrac{1}{2}\,C\,U^{2} = 0{,}5 \times 5{,}0 \times 10^{-7} \times 12^{2} = 3{,}6 \times 10^{-5}\ \mathrm{J}$.

**18.** Un condensateur de $500\ \mathrm{µF}$ se charge à travers un résistor de $56\ \mathrm{k\Omega}$.
a) Calculer la constante de temps. b) Au bout de combien de temps peut-on considérer que le régime permanent est atteint ? c) On remplace le résistor par un autre, deux fois plus petit. Que devient cette durée ?

> **Corrigé.** a) $\tau = R\,C = 56 \times 10^{3} \times 500 \times 10^{-6} = 28\ \mathrm{s}$.
> b) Environ $5\tau = 140\ \mathrm{s}$, un peu plus de deux minutes.
> c) $\tau$ est proportionnelle à $R$ : la durée est divisée par 2, soit $70\ \mathrm{s}$.

**19.** Un électron (masse $9{,}1 \times 10^{-31}\ \mathrm{kg}$) se déplace à $2{,}0 \times 10^{7}\ \mathrm{m\,s^{-1}}$ perpendiculairement à un champ magnétique de $2{,}5 \times 10^{-2}\ \mathrm{T}$.
a) Quelle force subit-il ? b) Pourquoi sa trajectoire est-elle un cercle ? c) *(plus difficile)* Pour un mouvement circulaire, $F = m\,v^{2}/r$. En déduire le rayon.

> **Corrigé.** a) $F = \lvert q\rvert\,v\,B = 1{,}6 \times 10^{-19} \times 2{,}0 \times 10^{7} \times 2{,}5 \times 10^{-2} = 8{,}0 \times 10^{-14}\ \mathrm{N}$.
> b) La force est toujours **perpendiculaire** à la vitesse et sa valeur ne change pas : elle courbe la trajectoire de la même façon partout, sans modifier la valeur de la vitesse.
> c) $\lvert q\rvert\,v\,B = \dfrac{m\,v^{2}}{r}$, donc $r = \dfrac{m\,v}{\lvert q\rvert\,B} = \dfrac{9{,}1 \times 10^{-31} \times 2{,}0 \times 10^{7}}{1{,}6 \times 10^{-19} \times 2{,}5 \times 10^{-2}} = 4{,}6 \times 10^{-3}\ \mathrm{m}$, soit $4{,}6\ \mathrm{mm}$.

**20.** Une particule $X$ entre, en allant vers la droite, dans une zone où règne un champ magnétique uniforme qui **entre** dans la feuille. Sa trajectoire se courbe **vers le bas**.
a) Quel est le signe de sa charge ? b) Que devient la trajectoire si la particule va moins vite ? c) Si on augmente $B$ ? d) Si on inverse le sens de $\vec{B}$ ?

> **Corrigé.** a) Dans le test 1, avec un champ entrant, un **proton** allant vers la droite est dévié vers le **haut**. La particule $X$ part vers le bas : elle est **négative**.
> b) Elle tourne plus **serré** : le rayon est proportionnel à la vitesse.
> c) La force est plus grande, le cercle est plus **petit**.
> d) La force change de sens : la particule est déviée vers le **haut**, avec le même rayon.

---

## Formulaire — récapitulatif

> **TL;DR.** Toutes les relations utiles aux deux tests, avec leurs unités, sur une seule page.

| Grandeur | Relation | Unité |
|---|---|---|
| Force de gravitation | $F = G\,\dfrac{m_1\,m_2}{d^{2}}$ | N |
| Poids | $\vec{P} = m\,\vec{g}$ | N |
| Champ de gravitation | $g = G\,\dfrac{M}{d^{2}}$ | $\mathrm{N\,kg^{-1}}$ |
| Masse de la Terre | $M_T = \dfrac{g_0\,R_T^{2}}{G}$ | kg |
| Période du pendule | $T = 2\pi\sqrt{\dfrac{l}{g}}$, soit $g = \dfrac{4\pi^{2}l}{T^{2}}$ | s ; $\mathrm{m\,s^{-2}}$ |
| Loi de Coulomb | $F = \dfrac{1}{4\pi\varepsilon_0}\,\dfrac{\lvert q_1 \rvert\,\lvert q_2 \rvert}{r^{2}}$ | N |
| Champ d'une charge ponctuelle | $E = \dfrac{F}{\lvert q \rvert} = \dfrac{1}{4\pi\varepsilon_0}\,\dfrac{\lvert Q \rvert}{r^{2}}$ | $\mathrm{V\,m^{-1}}$ |
| Champ entre deux plaques | $E = \dfrac{U}{d}$ | $\mathrm{V\,m^{-1}}$ |
| Force électrique | $\vec{F} = q\,\vec{E}$ | N |
| Accélération dans $\vec{E}$ | $\vec{a} = \dfrac{q}{m}\,\vec{E}$ | $\mathrm{m\,s^{-2}}$ |
| Énergie d'un condensateur | $E = \dfrac{1}{2}\,C\,U^{2}$ | J |
| Constante de temps | $\tau = R\,C$ | s |
| Champ d'un fil droit | $B = \dfrac{\mu_0\,I}{2\pi d}$ | T |
| Champ d'un solénoïde | $B = \mu_0\,n\,I$, avec $n = \dfrac{N}{L}$ | T |
| Force magnétique | $F = \lvert q \rvert\,v\,B$ si $\vec{v} \perp \vec{B}$ | N |

| Constante | Valeur |
|---|---|
| Perméabilité du vide | $\mu_0 = 4\pi \times 10^{-7} \approx 1{,}257 \times 10^{-6}\ \mathrm{T\,m\,A^{-1}}$ |
| Constante de gravitation | $G = 6{,}67 \times 10^{-11}\ \mathrm{N\,m^{2}\,kg^{-2}}$ |
| Charge élémentaire | $e = 1{,}602 \times 10^{-19}\ \mathrm{C}$ |
| Permittivité du vide | $\varepsilon_0 = 8{,}854 \times 10^{-12}\ \mathrm{F\,m^{-1}}$ |
| Constante de Coulomb | $k = \dfrac{1}{4\pi\varepsilon_0} \approx 8{,}99 \times 10^{9}\ \mathrm{N\,m^{2}\,C^{-2}}$ |

> **Comment choisir sa formule**
>
> - Fil droit → $B = \mu_0 I/(2\pi d)$. Bobine → $B = \mu_0 N I/L$. Ne pas mélanger les deux.
> - Masses → $G$ et $1/d^{2}$. Charges → $1/(4\pi\varepsilon_0)$ et $1/r^{2}$. Plaques → $E = U/d$, sans carré.
> - Un tableau de $B$ et de $I$ → rapport $B/I = k$, puis $n = k/\mu_0$, puis $N = nL$.
> - Le sens de $\vec{B}$ → main **droite** : pouce sur $I$ pour un fil, doigts sur $I$ pour une bobine.
