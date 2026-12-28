# -*- coding: utf-8 -*-
"""Narration du chapitre « Champs magnétique, gravitationnel et électrique ».

Fil directeur : un proton dans un cyclotron de protonthérapie. Les trois champs
du chapitre agissent sur lui. Un exemple chiffré est résolu après chaque notion ;
les exemples posent les mêmes types de questions que les deux tests du chapitre,
avec d'autres nombres. Ce texte est lu tel quel par la synthèse vocale et sert de
sous-titres. Une entrée de SCENES = (identifiant de la scène dans scenes.py,
titre du bandeau, liste des phrases) ; une phrase = un plan.
"""

SORTIE = "cours-trois-champs.mp4"
VOIX = "fr-FR-Chirp3-HD-Charon"
RATE = 0.92

SCENES = [
 ("titre", "Trois champs", [
   "Pour détruire une tumeur au fond de l'œil, on peut lui envoyer des protons, lancés à plus de cent mille kilomètres par seconde.",
   "La machine qui les lance s'appelle un cyclotron, et elle tient dans une pièce.",
   "Comment accélérer un proton, et comment le faire tourner, sans jamais le toucher ?",
   "La réponse, ce sont les champs. Nous allons les construire un par un, et à la fin, nous suivrons ce proton pas à pas.",
 ]),
 ("enigme", "Le fil directeur", [
   "Voici le cyclotron, vu de dessus : deux boîtes en forme de demi-cercle, séparées par une fente étroite.",
   "Dans la fente, un champ électrique pousse le proton. Dans les deux boîtes, un champ magnétique le fait tourner.",
   "À chaque passage dans la fente, il va plus vite, et son cercle s'agrandit, jusqu'à la sortie.",
   "Il y a aussi un troisième champ, celui de la Terre : le proton a un poids. Faut-il s'en occuper ? Nous le calculerons.",
   "Trois champs, donc : gravitationnel, électrique, magnétique. À chaque étape, un exemple chiffré, du même type que ceux des tests.",
 ]),
 ("idee", "Une seule idée", [
   "Commençons par l'idée commune. Un champ, c'est une propriété de l'espace : en chaque point, il y a une flèche, avec une direction, un sens et une valeur.",
   "Une masse crée un champ de gravitation, noté g. Une autre masse, posée là, subit une force.",
   "Une charge électrique crée un champ électrique, noté E. Une autre charge, posée là, subit une force.",
   "Un aimant ou un courant crée un champ magnétique, noté B. Une aiguille aimantée, posée là, s'oriente.",
   "Quand on te demande les caractéristiques d'un champ, réponds toujours par trois lignes : la direction, le sens, la valeur. Les points sont distribués comme ça.",
 ]),
 ("gravite", "Le champ de gravitation", [
   "Premier champ : la gravitation. Deux masses s'attirent toujours, et c'est la loi de Newton.",
   "La force vaut grand G, fois la première masse, fois la deuxième, divisé par le carré de la distance entre les centres.",
   "Grand G est la constante de gravitation. Elle est minuscule : six virgule six sept fois dix puissance moins onze. Il faut donc une masse énorme pour que l'effet se sente.",
   "Près du sol, on écrit cette même force plus simplement : le poids, P égale m fois g.",
   "Écrivons que les deux expressions sont égales. La masse m de l'objet se simplifie, et il reste : g égale grand G, fois M, divisé par R au carré.",
   "Le champ g ne dépend donc que de la planète. Et comme il est en un sur la distance au carré, à deux rayons du centre, il est quatre fois plus faible.",
 ]),
 ("ex1", "Exemple 1 — peser la Lune", [
   "Premier exemple : pesons la Lune, sans balance.",
   "Un astronaute y mesure un champ de un virgule six deux newton par kilogramme. Le rayon de la Lune est de mille sept cent trente-sept kilomètres. Quelle est sa masse ?",
   "On part de g égale grand G M sur R au carré.",
   "On isole M, en lettres : M égale g fois R au carré, divisé par grand G.",
   "On convertit le rayon en mètres : un virgule sept trois sept fois dix puissance six. Et on remplace.",
   "La masse de la Lune est de sept virgule trois fois dix puissance vingt-deux kilogrammes.",
   "Pour la Terre, la méthode est exactement la même : il suffit de mesurer g. Reste à savoir comment le mesurer.",
 ]),
 ("pendule", "Le pendule", [
   "Pour mesurer g, une ficelle, une bille et un chronomètre suffisent.",
   "On lâche la bille. Le temps d'un aller-retour complet, c'est la période, notée grand T.",
   "Pour de petites oscillations, elle vaut deux pi, fois la racine carrée de l sur g, où l est la longueur du fil en mètres.",
   "La masse de la bille n'y figure pas : lourde ou légère, elle bat au même rythme.",
   "Pour isoler g, on élève au carré, puis on échange : g égale quatre pi au carré, fois l, divisé par T au carré.",
 ]),
 ("ex2", "Exemple 2 — mesurer g", [
   "Deuxième exemple. Un pendule mesure cinquante centimètres. On mesure cinq fois sa période.",
   "On trouve : un virgule quarante-deux, un virgule quarante et un, un virgule quarante-trois, un virgule quarante-deux et un virgule quarante et un seconde.",
   "On fait d'abord la moyenne : la somme, sept virgule zéro neuf, divisée par cinq, donne un virgule quatre cent dix-huit seconde.",
   "On remplace dans la formule, avec zéro virgule cinquante mètre, sans arrondir en cours de route.",
   "On trouve neuf virgule huit deux mètres par seconde au carré.",
   "La valeur attendue est de neuf virgule huit : la méthode est bonne. C'est ce commentaire que le correcteur attend.",
 ]),
 ("coulomb", "Le champ électrique", [
   "Deuxième champ : le champ électrique. La loi de Coulomb ressemble beaucoup à celle de Newton.",
   "La force vaut k, fois la valeur absolue des deux charges, divisé par la distance au carré.",
   "k vaut environ neuf fois dix puissance neuf. On le trouve aussi écrit un sur quatre pi epsilon zéro : c'est le même nombre.",
   "Il y a une grande différence avec la gravitation : il existe deux signes. Des charges de signes opposés s'attirent, des charges de même signe se repoussent.",
   "Le champ, c'est la force divisée par la charge qui la subit. En vecteur : F égale q fois E.",
   "Autour d'une charge positive, le champ est radial et centrifuge : ses lignes sont des rayons qui s'éloignent. Autour d'une charge négative, il est radial et centripète.",
   "Le chapitre précédent détaille tout cela. Ici, ces deux formules suffisent.",
 ]),
 ("ex3", "Exemple 3 — deux ions dans le sel", [
   "Troisième exemple : le sel de cuisine. Un ion sodium, de charge plus e, touche un ion chlorure, de charge moins e.",
   "Leurs centres sont à deux cent quatre-vingt-deux picomètres. Quelle force s'exerce entre eux, et quel champ le sodium crée-t-il sur le chlore ?",
   "On écrit la formule : ici, les deux charges valent e, donc F égale k, e au carré, sur r au carré.",
   "Un picomètre, c'est dix puissance moins douze mètre. La distance vaut donc deux virgule huit deux fois dix puissance moins dix mètre, et on met tout au carré, y compris la puissance de dix.",
   "On trouve deux virgule neuf fois dix puissance moins neuf newton. Les signes sont opposés : la force est attractive.",
   "Pour le champ, inutile de tout recommencer : on divise la force par e. Un virgule huit fois dix puissance dix volts par mètre.",
   "Et si le sodium est exactement entre deux ions chlorure ? Ils créent sur lui deux champs de même valeur, mais de sens opposés. La somme est nulle.",
 ]),
 ("compare", "Qui l'emporte ?", [
   "Entre ces deux ions, il y a aussi une force de gravitation. Est-elle importante ?",
   "Avec leurs masses, la loi de Newton donne un virgule neuf fois dix puissance moins quarante-deux newton.",
   "Pour comparer deux forces, on calcule leur rapport. La force électrique est ici un virgule cinq fois dix puissance trente-trois fois plus grande.",
   "À l'échelle des atomes, la gravitation est donc totalement négligeable : c'est la force électrique qui tient la matière.",
   "À l'échelle des planètes, c'est l'inverse : la matière est neutre, les charges se compensent, et il ne reste que les masses.",
 ]),
 ("condo", "Le condensateur", [
   "Comment fabriquer un champ électrique bien régulier ? Avec deux plaques métalliques face à face : un condensateur.",
   "On les relie à un générateur. L'une se charge positivement, l'autre négativement. L'isolant entre les deux s'appelle le diélectrique.",
   "Entre les plaques, le champ est uniforme. Sa direction est perpendiculaire aux plaques. Son sens va du plus vers le moins.",
   "Et sa valeur est E égale U sur d : la tension, divisée par la distance entre les plaques.",
   "Si un axe est orienté par un vecteur unitaire i, dans le sens du champ, on écrit : le vecteur E égale U sur d, fois i.",
   "Remarque bien : la position x du point n'apparaît pas. Le champ est le même partout. C'est un piège classique.",
 ]),
 ("charge", "Charger un condensateur", [
   "La charge n'est pas instantanée. Au début, la tension du condensateur augmente vite, puis de plus en plus lentement.",
   "Tant qu'elle change, c'est le régime transitoire. Quand elle ne bouge plus, c'est le régime permanent.",
   "Deux grandeurs fixent la durée : la résistance R du circuit, et la capacité C du condensateur. Leur produit donne un temps, en secondes.",
   "Une fois chargé, le condensateur contient une énergie : un demi de C fois U au carré. C en farads, U en volts, et l'énergie en joules.",
   "Exemple : deux cents microfarads sous trois cents volts, comme dans un flash d'appareil photo. L'énergie est de neuf joules.",
   "Neuf joules, c'est peu. Mais libérés en un millième de seconde, cela donne un éclair. C'est aussi le principe du défibrillateur.",
 ]),
 ("ex4", "Exemple 4 — séparer deux couleurs", [
   "Quatrième exemple. Sur un papier mouillé, on dépose un mélange de deux ions : le nickel, vert, qui porte deux charges plus, et le permanganate, violet, qui porte une charge moins.",
   "Aux deux bouts, une tension de neuf volts, sur six centimètres. C'est un condensateur.",
   "Le champ vaut U sur d : neuf divisé par zéro virgule zéro six, soit cent cinquante volts par mètre, du plus vers le moins.",
   "La force sur l'ion nickel est plus deux e fois E : même sens que le champ. Elle vaut quatre virgule huit fois dix puissance moins dix-sept newton.",
   "La force sur l'ion permanganate est moins e fois E : sens opposé au champ. Elle vaut deux virgule quatre fois dix puissance moins dix-sept newton.",
   "Le vert part donc vers la plaque négative, et le violet vers la plaque positive : les couleurs se séparent.",
   "Lequel va le plus vite ? A priori, le nickel, car sa charge est double, donc la force aussi. Cette technique s'appelle l'électrophorèse.",
 ]),
 ("fil1", "Le proton — accélérer", [
   "Revenons à notre proton. La fente du cyclotron, c'est un condensateur : deux centimètres de large, et quarante mille volts.",
   "Le champ y vaut U sur d, soit deux fois dix puissance six volts par mètre.",
   "Le proton subit la force e fois E, soit trois virgule deux fois dix puissance moins treize newton. Son poids est vingt mille milliards de fois plus petit : on le néglige.",
   "La deuxième loi de Newton dit : la force égale la masse fois l'accélération. Donc le vecteur a égale e sur m, fois le vecteur E.",
   "Comme e et m sont positifs, l'accélération a la même direction et le même sens que le champ.",
   "Sa valeur : un virgule neuf fois dix puissance quatorze mètres par seconde au carré.",
   "Après deux centimètres, le proton file déjà à deux mille huit cents kilomètres par seconde. Mais il en faut quarante fois plus. Il va falloir le faire repasser.",
 ]),
 ("aimant", "Le champ magnétique", [
   "Troisième champ : le champ magnétique. Un aimant a toujours deux pôles, un Nord et un Sud. Deux pôles identiques se repoussent, deux pôles différents s'attirent.",
   "Une boussole est un petit aimant qui tourne librement. Elle s'aligne sur le champ : c'est elle qui le rend visible.",
   "En suivant la boussole de proche en proche, on dessine les lignes de champ. À l'extérieur de l'aimant, elles vont du Nord vers le Sud.",
   "Quand tu les dessines, mets toujours des flèches, et ne croise jamais deux lignes.",
   "Le champ magnétique se note B. Son unité est le tesla. On le mesure avec un teslamètre, équipé d'une sonde à effet Hall.",
   "Pour te repérer : le champ de la Terre vaut environ cinquante microteslas ; un aimant de frigo, quelques milliteslas ; un appareil d'IRM, un virgule cinq tesla, ou plus.",
 ]),
 ("oersted", "L'expérience d'Oersted", [
   "En mille huit cent vingt, au Danemark, Oersted remarque qu'une aiguille aimantée bouge quand il fait passer un courant dans un fil voisin.",
   "Conclusion : un courant électrique crée un champ magnétique. Autour d'un fil droit, ses lignes sont des cercles centrés sur le fil.",
   "Pour le sens, une seule règle : la main droite. Le pouce suit le courant, et les doigts s'enroulent dans le sens du champ.",
   "Sur un schéma vu en coupe, un point dans un cercle veut dire : le courant vient vers toi. Une croix veut dire : il s'éloigne. Pense à la pointe et à l'empennage d'une flèche.",
   "Attention au piège. Un courant qui va du Sud vers le Nord dévie la boussole vers l'Est si elle est au-dessus du fil…",
   "… mais vers l'Ouest si elle est au-dessous. Il ne faut donc rien réciter : regarde où est la boussole, et refais la main droite.",
 ]),
 ("ex5", "Exemple 5 — le champ d'un fil", [
   "Quelle est la valeur de ce champ ? Pour un long fil droit, B égale mu zéro fois I, divisé par deux pi d.",
   "Mu zéro est une constante : quatre pi fois dix puissance moins sept. Et d est la distance au fil, en mètres.",
   "Cinquième exemple : un courant de quatre ampères. Que vaut le champ à deux centimètres du fil ?",
   "On remplace, avec d égale deux fois dix puissance moins deux mètre.",
   "On trouve quatre fois dix puissance moins cinq tesla. C'est comparable au champ de la Terre : la boussole le sent très bien.",
   "Ici, la distance n'est pas au carré. Deux fois plus loin, le champ est seulement deux fois plus faible.",
 ]),
 ("solenoide", "Le solénoïde", [
   "Un fil seul crée un champ faible, et qui n'est pas uniforme. Alors, on l'enroule.",
   "Avec une seule boucle, les champs de tous les morceaux de fil s'ajoutent au centre.",
   "Avec beaucoup de boucles côte à côte, on obtient un solénoïde : un fil enroulé régulièrement en hélice, formant une bobine bien plus longue que large.",
   "À l'intérieur, les lignes sont parallèles et serrées : le champ est uniforme et intense. À l'extérieur, il ressemble à celui d'un aimant droit.",
   "Pour le sens, la main droite change de rôle : les doigts suivent le courant dans les spires, et le pouce donne le champ.",
   "Ici, le courant descend devant. Le pouce pointe vers la droite. Le champ sort par la droite : c'est la face Nord. La face Sud est à gauche.",
 ]),
 ("ex6", "Exemple 6 — le champ d'un solénoïde", [
   "Au centre du solénoïde, la valeur du champ est mu zéro, fois N, fois I, divisé par L.",
   "N est le nombre total de spires, L la longueur de la bobine en mètres. Le rapport N sur L se note petit n : c'est le nombre de spires par mètre.",
   "Sixième exemple : mille spires sur cinquante centimètres, et un courant de un virgule cinq ampère.",
   "On convertit : cinquante centimètres, c'est zéro virgule cinquante mètre. On remplace.",
   "On trouve trois virgule huit fois dix puissance moins trois tesla, soit trois virgule huit milliteslas.",
   "Pour le fil, il y a deux pi d en bas. Pour le solénoïde, il y a L. Ne mélange pas les deux formules.",
 ]),
 ("ex7", "Exemple 7 — exploiter des mesures", [
   "Septième exemple, celui qui rapporte le plus de points. On fait varier le courant dans un solénoïde, et on mesure le champ.",
   "La question : montrer que B est proportionnel à I. Pour cela, on ajoute une ligne au tableau, avec le rapport B sur I.",
   "Des milliteslas divisés par des milliampères donnent directement des teslas par ampère : les deux milli se simplifient.",
   "Tous les rapports sont presque égaux : deux virgule cinq fois dix puissance moins trois. Donc B est proportionnel à I, et la moyenne donne le coefficient k.",
   "Sur un graphique, on verrait la même chose : des points alignés avec l'origine, et k est la pente de la droite.",
   "Ensuite, on compare à la formule du cours : B égale mu zéro, petit n, I. Donc k, c'est mu zéro fois petit n.",
   "Petit n vaut k divisé par mu zéro : deux mille spires par mètre.",
   "La bobine mesure trente centimètres : elle a donc six cents spires. Réparties sur trois couches, cela fait deux cents spires par couche.",
 ]),
 ("fil2", "Le proton — tourner", [
   "Revenons au proton. Il entre maintenant dans un champ magnétique uniforme de un virgule cinq tesla.",
   "Une charge en mouvement y subit une force, perpendiculaire à la fois au champ et à la vitesse.",
   "Comme cette force est toujours de côté, elle ne le fait ni accélérer ni freiner : elle courbe sa trajectoire. Il décrit un cercle, à vitesse constante en valeur.",
   "Dans quel sens est le champ ? Enroule les doigts de la main droite dans le sens où le proton tourne : ici, le sens antihoraire. Le pouce sort de la feuille.",
   "Pour un proton, le champ est à l'opposé du pouce : il entre dans la feuille. C'est la règle donnée dans l'énoncé du test.",
   "Le rayon du cercle vaut m v sur e B. À deux mille huit cents kilomètres par seconde, cela fait un virgule neuf centimètre.",
 ]),
 ("fil3", "Le proton — la spirale", [
   "Il ne reste qu'à répéter. Le proton fait un demi-tour, et se présente de nouveau devant la fente.",
   "Mais cette fois, il va dans l'autre sens. Il faut donc que le champ électrique se soit inversé : c'est pour cela que la tension est alternative.",
   "Il est accéléré de nouveau. Il va plus vite, donc son cercle est plus grand. Et ainsi de suite : une spirale.",
   "Voici le plus beau : le cercle grandit dans la même proportion que la vitesse. Chaque demi-tour dure donc toujours le même temps, environ vingt-deux milliardièmes de seconde.",
   "Après plus d'un millier de passages, à quatre-vingts centimètres du centre, il dépasse cent mille kilomètres par seconde.",
   "Voilà la réponse à la question du début. Le champ électrique accélère, le champ magnétique fait tourner, et la gravitation ne compte pas.",
 ]),
 ("methode", "La méthode, et les pièges", [
   "Pour le test, la méthode tient en cinq étapes.",
   "Un : un schéma, avec tous les sens. Le courant, les charges, les axes.",
   "Deux : les conversions. Centimètres en mètres, milliampères en ampères, kilomètres en mètres, picomètres en mètres.",
   "Trois : la formule en lettres, avec l'inconnue isolée. C'est elle qui rapporte des points, même si le calcul est faux.",
   "Quatre : le calcul, en une seule fois, sans arrondi intermédiaire.",
   "Cinq : le résultat, avec son unité, et un coup d'œil à l'ordre de grandeur.",
   "Et quatre pièges. La distance est au carré pour les masses et les charges, pas pour le fil. Le champ d'un condensateur ne dépend pas de x. Petit n est par mètre, grand N est le total. Et la main, c'est la droite.",
 ]),
 ("final", "Ce qu'il faut retenir", [
   "Résumons les trois champs.",
   "La gravitation : une force en un sur d au carré, le poids, et la période du pendule pour mesurer g.",
   "L'électricité : la loi de Coulomb, le champ U sur d entre deux plaques, la force q fois E, et l'énergie du condensateur.",
   "Le magnétisme : le fil droit, le solénoïde, et la règle de la main droite.",
   "Sur le site, les deux tests sont corrigés en entier. Essaie d'abord de les faire seul, sur une feuille : tu as maintenant tout ce qu'il faut. Bon travail.",
 ]),
]

if __name__ == "__main__":
    n = sum(len(s[2]) for s in SCENES)
    mots = sum(len(p.split()) for s in SCENES for p in s[2])
    print("%d scènes, %d phrases, %d mots → environ %.1f min" % (len(SCENES), n, mots, mots / 145.0))
