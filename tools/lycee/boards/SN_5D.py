# سبورة كاملة لكل درس من كتاب علوم الطبيعة 5D
BOARDS = {}

BOARDS["Chapitre I : Les échanges cellulaires — les échanges d’eau"] = [
 {"h": "Situation de départ", "lines": ["Pourquoi une salade se ramollit-elle quand on la sale trop tôt ? Parce que ses cellules perdent de l’eau."]},
 {"h": "I. Mise en évidence (cellule végétale)", "lines": [
  "Cylindres de pomme de terre dans des solutions de saccharose : dans l’eau distillée ou à 10 %, ils s’allongent ; à 20 %, longueur inchangée ; à 30 et 40 %, ils raccourcissent.",
  "Au microscope (épiderme d’oignon violet) :",
  "Milieu hypotonique (moins concentré que la vacuole) : l’eau entre, la vacuole gonfle : cellule turgescente.",
  "Milieu isotonique (même concentration) : pas d’échange net d’eau.",
  "Milieu hypertonique (plus concentré) : l’eau sort, la vacuole se rétracte, le cytoplasme se décolle de la paroi : cellule plasmolysée.",
  "La plasmolyse est réversible : replacée dans l’eau, la cellule se déplasmolyse."],
  "fig": {"page": 13, "rect": [0.03, 0.06, 0.97, 0.68], "caption": "Cellule d’épiderme d’oignon : A turgescente, B schéma, C plasmolysée (légendes 1 à 7)"}},
 {"h": "II. Cellule animale (globules rouges)", "lines": [
  "Eau distillée (hypotonique) : l’eau entre, les globules rouges gonflent et éclatent : hémolyse.",
  "NaCl à 9 g/L (isotonique) : forme normale.",
  "NaCl à 100 g/L (hypertonique) : l’eau sort, les globules rouges se ratatinent (crénelés)."]},
 {"h": "III. L’osmose", "lines": [
  "L’eau traverse la membrane du milieu le moins concentré vers le milieu le plus concentré : c’est l’osmose.",
  "Le sens des échanges d’eau dépend de la différence de concentration entre la cellule et le milieu."]},
 {"h": "À retenir", "lines": [
  "Osmose : l’eau va du moins concentré vers le plus concentré.",
  "Hypotonique → turgescence (végétal) ou hémolyse (globule rouge).",
  "Isotonique → aucun échange net.",
  "Hypertonique → plasmolyse ou hématies crénelées."]},
 {"h": "Application 1", "lines": [
  "Un globule rouge est placé dans l’eau distillée. Que se passe-t-il ? Pourquoi ?",
  "Solution : il éclate (hémolyse) : l’eau entre par osmose car le milieu est moins concentré que le cytoplasme."]},
 {"h": "Application 2", "lines": [
  "Une cellule plasmolysée est replacée dans l’eau distillée. Que devient-elle ?",
  "Solution : l’eau rentre, la vacuole regonfle : elle se déplasmolyse et redevient turgescente."]},
 {"h": "Application 3", "lines": [
  "Longueur de cylindres de pomme de terre (5 cm au départ) après 1 h : 0 % : 5,4 cm ; 10 % : 5,2 cm ; 20 % : 5 cm ; 30 % : 4,7 cm. Quelle est la concentration isotonique ? Expliquer à 30 %.",
  "Solution : environ 20 % (longueur inchangée) ; à 30 % le milieu est hypertonique : les cellules perdent de l’eau, se plasmolysent et le cylindre raccourcit."]},
]

BOARDS["Chapitre I : Substances dissoutes, pression osmotique et perméabilité"] = [
 {"h": "Situation de départ", "lines": ["Pourquoi une cellule plasmolysée dans l’acétate d’ammonium redevient-elle turgescente quelques minutes plus tard ?"]},
 {"h": "I. Échanges de substances dissoutes", "lines": [
  "Dans l’acétate d’ammonium à 4 %, les cellules de chou rouge se plasmolysent puis redeviennent turgescentes et la vacuole vire au bleu : la substance a pénétré dans la cellule.",
  "Diffusion : une substance dissoute se déplace du milieu le plus concentré vers le moins concentré."]},
 {"h": "II. Pression osmotique", "lines": [
  "Osmomètre de Dutrochet : l’eau traverse une membrane semi-perméable vers la solution la plus concentrée et fait monter le liquide dans le tube.",
  "Pression osmotique : P = i × C × R × T.",
  "C : concentration (mol/L) ; R = 0,082 L·atm/(mol·K) ; T = t(°C) + 273 (K) ; i : nombre de particules libérées par molécule (glucose i = 1 ; NaCl i = 2).",
  "Concentration molaire = concentration massique (g/L) / masse molaire (g/mol)."]},
 {"h": "III. Modes de passage à travers la membrane", "lines": [
  "Diffusion libre : dans le sens du gradient, sans énergie (petites molécules, O₂, CO₂).",
  "Diffusion facilitée : dans le sens du gradient, grâce à des protéines transporteuses, sans énergie (glucose).",
  "Transport actif : contre le gradient, avec consommation d’énergie (ATP) : pompe Na⁺/K⁺.",
  "La membrane est sélective : sa perméabilité varie selon les substances (modèle de la mosaïque fluide : bicouche de phospholipides + protéines)."]},
 {"h": "IV. Endocytose et exocytose", "lines": [
  "Endocytose : entrée de grosses particules par déformation de la membrane (phagocytose : particules solides ; pinocytose : gouttelettes).",
  "Exocytose : rejet de substances hors de la cellule par fusion de vésicules avec la membrane."]},
 {"h": "À retenir", "lines": [
  "P = i·C·R·T.",
  "Passif (diffusion libre, facilitée) : sans énergie ; actif : contre le gradient, avec énergie.",
  "Endocytose : entrée ; exocytose : sortie."]},
 {"h": "Application 1", "lines": [
  "Pression osmotique d’une solution de glucose à 0,3 mol/L à 27 °C.",
  "Solution : P = 1 × 0,3 × 0,082 × 300 ≈ 7,38 atm."]},
 {"h": "Application 2", "lines": [
  "Pression osmotique d’une solution de NaCl à 0,15 mol/L à 27 °C.",
  "Solution : i = 2 (Na⁺ + Cl⁻) : P = 2 × 0,15 × 0,082 × 300 ≈ 7,38 atm : même pression que le glucose à 0,3 mol/L."]},
 {"h": "Application 3", "lines": [
  "La concentration de K⁺ est 30 fois plus forte dans la cellule que dehors, et pourtant K⁺ continue d’entrer. Quel est ce mode de transport ? Que se passe-t-il si on bloque la respiration ?",
  "Solution : transport actif (contre le gradient) ; sans ATP la pompe s’arrête et K⁺ n’entre plus."]},
]

BOARDS["Chapitre II : L’alimentation de l’homme"] = [
 {"h": "Situation de départ", "lines": ["Un élève saute le petit déjeuner et se sent faible en milieu de matinée. De quoi notre corps a-t-il besoin chaque jour ?"]},
 {"h": "I. Les constituants des aliments", "lines": [
  "Substances organiques : glucides, lipides, protides ; vitamines.",
  "Substances minérales : eau, sels minéraux (Ca, Fe, P, Na, I…).",
  "Mise en évidence : eau iodée → amidon (bleu) ; liqueur de Fehling à chaud → sucres réducteurs (rouge brique) ; papier → tache translucide des lipides ; réaction du biuret ou xanthoprotéique → protides."]},
 {"h": "II. Rôles des aliments", "lines": [
  "Aliments énergétiques : glucides (17 kJ/g) et lipides (38 kJ/g).",
  "Aliments bâtisseurs (construction et renouvellement) : protides, calcium, phosphore.",
  "Aliments protecteurs (fonctionnement) : vitamines, sels minéraux, eau."]},
 {"h": "III. Besoins et ration alimentaire", "lines": [
  "Les besoins énergétiques varient selon l’âge, le sexe, l’activité et le climat.",
  "Ration équilibrée : environ 55 % glucides, 30 % lipides, 15 % protides de l’énergie ; apport suffisant de protides animaux et végétaux.",
  "Les 6 groupes d’aliments : lait et produits laitiers ; viandes, poissons, œufs ; céréales et féculents ; fruits et légumes ; matières grasses ; sucres."]},
 {"h": "IV. Mauvaise alimentation", "lines": [
  "Carences : kwashiorkor (manque de protides), marasme (manque global), rachitisme (vitamine D, calcium), anémie (fer), goitre (iode), scorbut (vitamine C).",
  "Excès : obésité, diabète, maladies cardio-vasculaires."]},
 {"h": "À retenir", "lines": [
  "Énergétiques : glucides, lipides ; bâtisseurs : protides ; protecteurs : vitamines, sels minéraux.",
  "Ration équilibrée : variée et adaptée aux besoins."]},
 {"h": "Application 1", "lines": [
  "Un repas apporte 80 g de glucides, 20 g de lipides et 30 g de protides. Calculer l’énergie apportée (glucides et protides 17 kJ/g, lipides 38 kJ/g).",
  "Solution : 80 × 17 + 20 × 38 + 30 × 17 = 1 360 + 760 + 510 = 2 630 kJ."]},
 {"h": "Application 2", "lines": [
  "Un aliment broyé donne une coloration bleue avec l’eau iodée et rouge brique avec la liqueur de Fehling à chaud. Que contient-il ?",
  "Solution : de l’amidon et des sucres réducteurs (glucose…)."]},
 {"h": "Application 3", "lines": [
  "Un enfant nourri presque uniquement de bouillie de mil présente un ventre gonflé et des œdèmes. Quelle carence ? Quel conseil ?",
  "Solution : kwashiorkor, carence en protides ; ajouter lait, œufs, poisson, viande ou légumineuses."]},
]

BOARDS["Chapitre II : La digestion et le devenir des nutriments"] = [
 {"h": "Situation de départ", "lines": ["Le pain que l’on mange contient de l’amidon, mais le sang ne transporte que du glucose. Comment l’amidon est-il transformé ?"]},
 {"h": "I. L’appareil digestif", "lines": [
  "Tube digestif : bouche, pharynx, œsophage, estomac, intestin grêle (duodénum, jéjunum, iléon), gros intestin, rectum, anus.",
  "Glandes annexes : glandes salivaires, foie (bile), pancréas (suc pancréatique)."]},
 {"h": "II. Digestion mécanique et chimique", "lines": [
  "Mécanique : mastication, brassage gastrique, contractions de l’intestin.",
  "Chimique : hydrolyse des grosses molécules par des enzymes.",
  "Bouche : amylase salivaire : amidon → maltose.",
  "Estomac : pepsine (pH acide, HCl) : protéines → polypeptides.",
  "Intestin grêle : amylase pancréatique, lipase (avec la bile qui émulsionne les lipides), trypsine, peptidases, maltase…",
  "Produits finaux (nutriments) : glucose, acides aminés, acides gras + glycérol."]},
 {"h": "III. Les enzymes digestives", "lines": [
  "Ce sont des protéines qui catalysent une réaction.",
  "Spécificité : une enzyme agit sur un seul type de substrat.",
  "Action optimale à 37 °C et à un pH précis ; détruites par la chaleur, ralenties par le froid."]},
 {"h": "IV. Absorption et devenir des nutriments", "lines": [
  "Absorption au niveau des villosités intestinales (grande surface, paroi fine, riche vascularisation).",
  "Glucose et acides aminés → sang → veine porte → foie ; acides gras et glycérol → lymphe (chylifères).",
  "Les nutriments sont utilisés par les cellules pour produire de l’énergie (respiration) ou construire la matière ; le glucose en excès est stocké sous forme de glycogène (foie, muscles) ou de graisses."]},
 {"h": "À retenir", "lines": [
  "Amidon → maltose → glucose ; protéines → acides aminés ; lipides → acides gras + glycérol.",
  "Enzymes : spécifiques, sensibles à la température et au pH.",
  "Absorption : villosités de l’intestin grêle."]},
 {"h": "Application 1", "lines": [
  "Tube A : empois d’amidon + salive à 37 °C ; tube B : empois + salive bouillie ; tube C : empois + salive à 0 °C. Résultats au test à l’eau iodée après 15 min ?",
  "Solution : A : pas de bleu (amidon hydrolysé) ; B : bleu (enzyme détruite) ; C : bleu (enzyme inactive au froid)."]},
 {"h": "Application 2", "lines": [
  "Pourquoi l’intestin grêle est-il adapté à l’absorption ?",
  "Solution : grande longueur, replis, villosités et microvillosités (très grande surface), paroi fine, riche réseau sanguin et lymphatique."]},
 {"h": "Application 3", "lines": [
  "Un blanc d’œuf cuit est placé avec de la pepsine à 37 °C dans deux tubes : l’un à pH 2, l’autre à pH 8. Où sera-t-il digéré ? Pourquoi ?",
  "Solution : à pH 2 : la pepsine (enzyme gastrique) agit en milieu acide."]},
]

BOARDS["Chapitre III : Nutrition des plantes — eau, sels minéraux et besoins"] = [
 {"h": "Situation de départ", "lines": ["Une plante en pot cesse de grandir et jaunit malgré l’arrosage. De quoi a-t-elle besoin pour se nourrir ?"]},
 {"h": "I. Besoins de la plante", "lines": [
  "Une plante verte est autotrophe : elle fabrique sa matière organique à partir de matière minérale (eau, sels minéraux, CO₂) et de lumière.",
  "Cultures sur solutions nutritives (Knop) : la plante se développe normalement si la solution contient N, P, K, Ca, Mg, S, Fe… ; l’absence d’un élément provoque une carence (jaunissement, retard de croissance)."]},
 {"h": "II. Absorption de l’eau et des sels minéraux", "lines": [
  "Par les poils absorbants de la racine (grande surface, paroi fine).",
  "L’eau entre par osmose (la vacuole du poil est hypertonique par rapport au sol).",
  "Les ions minéraux entrent par diffusion ou par transport actif (sélectivité, énergie).",
  "La sève brute (eau + sels minéraux) circule dans les vaisseaux du xylème des racines vers les feuilles."]},
 {"h": "III. Circulation et transpiration", "lines": [
  "Montée de la sève brute : poussée racinaire et surtout aspiration foliaire due à la transpiration.",
  "Transpiration : perte d’eau sous forme de vapeur par les stomates des feuilles.",
  "La sève élaborée (matière organique) circule dans le phloème des feuilles vers les autres organes."]},
 {"h": "À retenir", "lines": [
  "Plante verte autotrophe : eau, sels minéraux, CO₂, lumière.",
  "Poils absorbants → xylème (sève brute) ; feuilles → phloème (sève élaborée).",
  "Transpiration : moteur de la montée de sève."]},
 {"h": "Application 1", "lines": [
  "Une plante cultivée dans une solution nutritive sans azote reste petite et jaunit. Conclusion ?",
  "Solution : l’azote est indispensable à la croissance de la plante (synthèse des protéines et de la chlorophylle)."]},
 {"h": "Application 2", "lines": [
  "On recouvre une plante d’un sac plastique ; des gouttelettes apparaissent. Expliquer.",
  "Solution : c’est la vapeur d’eau rejetée par transpiration au niveau des stomates qui se condense."]},
 {"h": "Application 3", "lines": [
  "Une plante arrosée avec de l’eau très salée fane. Expliquer par l’osmose.",
  "Solution : le sol devient hypertonique ; l’eau sort des poils absorbants au lieu d’entrer : les cellules se plasmolysent et la plante fane."]},
]

BOARDS["Chapitre III : Échanges gazeux chlorophylliens et photosynthèse"] = [
 {"h": "Situation de départ", "lines": ["Une plante aquatique éclairée dégage des bulles. Quel est ce gaz et à quoi correspond ce dégagement ?"]},
 {"h": "I. Échanges gazeux", "lines": [
  "À la lumière, une plante verte absorbe du CO₂ et rejette de l’O₂ : échanges chlorophylliens.",
  "Les cellules respirent en permanence (absorbent O₂, rejettent CO₂), à la lumière comme à l’obscurité.",
  "À forte lumière, la photosynthèse l’emporte sur la respiration.",
  "Les échanges se font par les stomates."]},
 {"h": "II. La photosynthèse", "lines": [
  "Elle se déroule dans les chloroplastes (chlorophylle), à la lumière.",
  "6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂ (énergie lumineuse).",
  "Le glucose formé est transformé en amidon (mis en évidence par l’eau iodée sur une feuille décolorée).",
  "L’oxygène dégagé provient de l’eau."]},
 {"h": "III. Facteurs influençant la photosynthèse", "lines": [
  "Intensité lumineuse, concentration en CO₂, température, présence de chlorophylle.",
  "Facteur limitant : celui dont la valeur limite l’intensité de la photosynthèse."]},
 {"h": "À retenir", "lines": [
  "Photosynthèse : CO₂ + H₂O + lumière → glucose + O₂.",
  "Chloroplastes, chlorophylle, lumière indispensables.",
  "Respiration permanente ; photosynthèse seulement à la lumière."]},
 {"h": "Application 1", "lines": [
  "Une feuille panachée (vert et blanc) éclairée puis testée à l’eau iodée : seules les parties vertes bleuissent. Conclusion ?",
  "Solution : l’amidon n’est fabriqué que dans les parties contenant de la chlorophylle."]},
 {"h": "Application 2", "lines": [
  "Le dégagement de bulles d’une élodée augmente avec la lumière puis se stabilise. Expliquer.",
  "Solution : la photosynthèse augmente avec la lumière jusqu’à ce qu’un autre facteur (CO₂, température) devienne limitant."]},
 {"h": "Application 3", "lines": [
  "Une feuille est placée 48 h à l’obscurité puis éclairée en partie couverte d’un cache. Résultat au test d’amidon ?",
  "Solution : seule la partie éclairée bleuit : la lumière est nécessaire à la photosynthèse."]},
]

BOARDS["Chapitre IV : Mobilité des plaques lithosphériques — séismes et volcans"] = [
 {"h": "Situation de départ", "lines": ["Pourquoi les séismes et les volcans se concentrent-ils sur certaines zones du globe, comme la ceinture de feu du Pacifique ?"]},
 {"h": "I. Les séismes", "lines": [
  "Séisme : vibrations du sol dues à une rupture brutale des roches en profondeur.",
  "Foyer (hypocentre) : point de rupture ; épicentre : point de la surface à la verticale du foyer.",
  "Ondes sismiques P, S (de volume) et L (de surface) enregistrées par les sismographes.",
  "Intensité (échelle MSK, dégâts) ; magnitude (échelle de Richter, énergie libérée)."]},
 {"h": "II. Les volcans", "lines": [
  "Volcan : sortie de magma à la surface par une cheminée.",
  "Volcanisme effusif : lave fluide (basalte), coulées : volcans en bouclier.",
  "Volcanisme explosif : lave visqueuse (andésite), nuées ardentes, explosions : stratovolcans.",
  "Produits : laves, gaz, projections (bombes, lapillis, cendres)."]},
 {"h": "III. Tectonique des plaques", "lines": [
  "La lithosphère (croûte + manteau supérieur rigide) est découpée en plaques qui se déplacent sur l’asthénosphère.",
  "Divergence (dorsales) : écartement, volcanisme effusif.",
  "Convergence (subduction) : plongée d’une plaque, séismes profonds, volcanisme explosif.",
  "Coulissage (failles transformantes) : séismes.",
  "Séismes et volcans soulignent les limites des plaques."]},
 {"h": "IV. Prévention", "lines": [
  "Constructions parasismiques, surveillance des volcans, plans d’évacuation, information de la population."]},
 {"h": "À retenir", "lines": [
  "Foyer, épicentre, ondes P, S, L ; magnitude de Richter.",
  "Effusif (fluide) / explosif (visqueux).",
  "Séismes et volcans localisés aux limites des plaques."]},
 {"h": "Application 1", "lines": [
  "Distinguer intensité et magnitude d’un séisme.",
  "Solution : l’intensité mesure les effets et dégâts en un lieu ; la magnitude mesure l’énergie libérée au foyer (une seule valeur par séisme)."]},
 {"h": "Application 2", "lines": [
  "Un volcan émet des coulées de lave fluide noire. Type d’éruption ? Où le trouve-t-on ?",
  "Solution : éruption effusive (basalte) : dorsales ou points chauds."]},
 {"h": "Application 3", "lines": [
  "Pourquoi le Japon connaît-il à la fois des séismes fréquents et des volcans explosifs ?",
  "Solution : il est situé sur une zone de subduction (convergence de plaques)."]},
]

BOARDS["Chapitre V : Ensembles géologiques et potentialités de la Mauritanie"] = [
 {"h": "Situation de départ", "lines": ["La Mauritanie exporte du fer et de l’or et possède du gaz au large. Pourquoi ces richesses se trouvent-elles à ces endroits ?"]},
 {"h": "I. Les grands ensembles géologiques", "lines": [
  "Dorsale Réguibat (nord) : socle très ancien (précambrien), granites et roches métamorphiques.",
  "Bassin de Taoudéni (est et centre) : roches sédimentaires (grès, calcaires) déposées sur le socle.",
  "Chaîne des Mauritanides (ouest/sud) : chaîne plissée ancienne.",
  "Bassin côtier (sénégalo-mauritanien) : sédiments récents ; hydrocarbures en mer."]},
 {"h": "II. Les potentialités", "lines": [
  "Fer : Kédia d’Idjil (Zouérate), dans la dorsale Réguibat.",
  "Or et cuivre : Tasiast, Akjoujt (Guelb Moghrein).",
  "Gypse, sel, phosphates, quartz.",
  "Pétrole et gaz : bassin côtier (champ Chinguetti, gaz Grand Tortue).",
  "Eau souterraine : nappes (Trarza, Taoudéni)."]},
 {"h": "III. Exploitation et environnement", "lines": [
  "Les ressources sont non renouvelables : nécessité d’une exploitation raisonnée.",
  "Impacts : poussières, pollution des eaux, dégradation des sols ; protéger l’environnement."]},
 {"h": "À retenir", "lines": [
  "Réguibat (socle), Taoudéni (sédiments), Mauritanides (chaîne), bassin côtier.",
  "Fer à Zouérate, or et cuivre à Akjoujt et Tasiast, hydrocarbures en mer."]},
 {"h": "Application 1", "lines": [
  "Dans quel ensemble géologique se trouve le gisement de fer de Zouérate ?",
  "Solution : la dorsale Réguibat (socle ancien)."]},
 {"h": "Application 2", "lines": [
  "Pourquoi cherche-t-on le pétrole dans le bassin côtier plutôt que dans la dorsale Réguibat ?",
  "Solution : le pétrole se forme et s’accumule dans les roches sédimentaires, absentes du socle cristallin."]},
 {"h": "Application 3", "lines": [
  "Citer deux impacts de l’exploitation minière et une mesure de protection.",
  "Solution : poussières et pollution des eaux ; réhabilitation des sites et traitement des déchets."]},
]


def _F(t, h, page, rect, caption):
    """يضع رسم الكتاب في القسم الذي يشرحه (القسم الذي يبدأ عنوانه بـ h)؛ رسم ثانٍ للقسم نفسه يوضع في قسم «Document» بعده."""
    ks = [k for k in BOARDS if t in k]
    assert len(ks) == 1, t
    secs = BOARDS[ks[0]]
    i = [j for j, s in enumerate(secs) if s["h"].startswith(h)][0]
    f = {"page": page, "rect": list(rect), "caption": caption}
    if not secs[i].get("fig"):
        secs[i]["fig"] = f
        return
    j = i + 1
    while j < len(secs) and secs[j]["h"].startswith(("Document", "وثيقة")):
        j += 1
    ar = any("؀" <= c <= "ۿ" for c in ks[0])
    secs.insert(j, {"h": ("وثيقة : " if ar else "Document : ") + caption, "lines": [], "fig": f})


def _R(t, old, new):
    """تصحيح نص في سطور درس (بالرجوع إلى صفحة الكتاب)."""
    ks = [k for k in BOARDS if t in k]
    assert len(ks) == 1, t
    n = 0
    for s in BOARDS[ks[0]]:
        for i, l in enumerate(s.get("lines", [])):
            if old in l:
                s["lines"][i] = l.replace(old, new)
                n += 1
    assert n, (t, old)

_R("les échanges d’eau", "NaCl à 9 g/L (isotonique)", "NaCl à 8 g/L (isotonique)")
_T = "les échanges d’eau"
_F(_T, "I.", 12, (0.468, 0.326, 0.914, 0.436), "Longueur des cylindres de pomme de terre selon la concentration de saccharose")
_F(_T, "II.", 14, (0.623, 0.244, 0.891, 0.405), "Sang dans l’eau distillée, la solution isotonique et la solution hypertonique")
_F(_T, "II.", 14, (0.417, 0.674, 0.905, 0.912), "Globules rouges en milieu hypotonique, isotonique et hypertonique")
_T = "Substances dissoutes, pression osmotique"
_F(_T, "I.", 16, (0.53, 0.16, 0.91, 0.28), "Diffusion du sulfate de cuivre à travers une membrane (début et fin de l’expérience)")
_F(_T, "I.", 29, (0.527, 0.150, 0.910, 0.348), "Principe de l’hémodialyse : diffusion à travers une membrane")
_F(_T, "III.", 18, (0.492, 0.216, 0.909, 0.349), "Flux du glucose et du mannitol en fonction de la concentration extracellulaire")
_F(_T, "III.", 28, (0.204, 0.383, 0.796, 0.591), "Modèle de la mosaïque fluide de la membrane plasmique")
_F(_T, "IV.", 20, (0.604, 0.371, 0.909, 0.667), "Phagocytose, pinocytose et exocytose")
_T = "L’alimentation de l’homme"
_F(_T, "I.", 32, (0.60, 0.49, 0.91, 0.59), "Mise en évidence des protides : réaction du biuret")
_F(_T, "I.", 33, (0.618, 0.064, 0.908, 0.207), "Test à la liqueur de Fehling sur le petit lait")
_F(_T, "I.", 35, (0.494, 0.104, 0.909, 0.246), "Séparation des constituants du lait")
_F(_T, "II.", 36, (0.548, 0.747, 0.910, 0.934), "Alimentation des rats : maïs seul, puis avec tryptophane et lysine")
_F(_T, "III.", 40, (0.144, 0.440, 0.867, 0.759), "Dépense énergétique selon l’activité et selon la température extérieure")
_F(_T, "III.", 36, (0.217, 0.151, 0.784, 0.319), "Recommandations pour une alimentation équilibrée")
_F(_T, "IV.", 49, (0.79, 0.43, 0.91, 0.59), "Enfant atteint de kwashiorkor")
_T = "La digestion et le devenir"
_F(_T, "I.", 48, (0.148, 0.529, 0.852, 0.914), "L’appareil digestif et ses fonctions")
_F(_T, "II.", 44, (0.086, 0.063, 0.905, 0.485), "Transformation des aliments le long du tube digestif")
_F(_T, "II.", 60, (0.093, 0.063, 0.910, 0.421), "Hydrolyse de l’amidon par la salive : test à l’eau iodée toutes les 5 min")
_F(_T, "III.", 42, (0.529, 0.666, 0.910, 0.852), "Action de la salive sur l’amidon : salive bouillie, à 37 °C et à 0 °C")
_F(_T, "III.", 41, (0.573, 0.310, 0.902, 0.478), "Digestion expérimentale du blanc d’œuf cuit par le suc gastrique")
_F(_T, "IV.", 46, (0.160, 0.167, 0.847, 0.429), "Paroi de l’intestin grêle : replis et villosités")
_F(_T, "IV.", 47, (0.294, 0.083, 0.706, 0.452), "Devenir des nutriments : sang, lymphe et foie")
_T = "Nutrition des plantes"
_F(_T, "I.", 70, (0.496, 0.672, 0.910, 0.892), "Nécessité des sels minéraux pour la plante (orge germée)")
_F(_T, "II.", 66, (0.75, 0.54, 0.92, 0.69), "Poils absorbants de la racine")
_F(_T, "II.", 66, (0.528, 0.755, 0.909, 0.938), "Un poil absorbant : entrée de l’eau et des ions")
_F(_T, "II.", 68, (0.112, 0.494, 0.888, 0.726), "Coupe de racine : pression osmotique croissante du poil absorbant au cylindre central")
_F(_T, "III.", 67, (0.514, 0.257, 0.913, 0.588), "Relation entre l’absorption et la transpiration")
_F(_T, "III.", 67, (0.56, 0.77, 0.92, 0.93), "Stomate ouvert et stomate fermé")
_F(_T, "III.", 93, (0.234, 0.499, 0.764, 0.930), "Circulation de la sève brute (xylème) et de la sève élaborée (phloème)")
_T = "Échanges gazeux chlorophylliens"
_F(_T, "I.", 72, (0.513, 0.296, 0.910, 0.432), "Absorption du CO₂ par la potasse (KOH) : rouge de crésol")
_F(_T, "I.", 72, (0.194, 0.480, 0.806, 0.718), "Absorption du CO₂ par une feuille verte à la lumière et à l’obscurité")
_F(_T, "II.", 76, (0.408, 0.577, 0.911, 0.729), "Le chloroplaste")
_F(_T, "II.", 81, (0.507, 0.095, 0.909, 0.262), "Mise en évidence de l’amidon dans les parties éclairées de la feuille")
_F(_T, "II.", 78, (0.610, 0.694, 0.909, 0.935), "Séparation des pigments de la chlorophylle brute par chromatographie")
_F(_T, "II.", 82, (0.442, 0.402, 0.914, 0.653), "Schéma de la photosynthèse dans le chloroplaste")
_F(_T, "III.", 75, (0.568, 0.087, 0.911, 0.270), "Photosynthèse nette en fonction de l’éclairement")
_F(_T, "III.", 75, (0.625, 0.343, 0.908, 0.458), "Dégagement d’O₂ en fonction de la température")
_F(_T, "III.", 75, (0.690, 0.486, 0.908, 0.644), "Photosynthèse en fonction de la concentration en CO₂")
_F(_T, "III.", 80, (0.096, 0.063, 0.902, 0.286), "Spectre d’absorption de la chlorophylle brute")
_T = "Mobilité des plaques"
_F(_T, "I.", 104, (0.22, 0.63, 0.78, 0.78), "Foyer, épicentre et propagation des ondes sismiques")
_F(_T, "I.", 106, (0.196, 0.292, 0.802, 0.440), "Sismographes et vitesse des ondes sismiques selon la profondeur")
_F(_T, "II.", 112, (0.134, 0.123, 0.866, 0.344), "Mécanisme d’une éruption effusive")
_F(_T, "II.", 112, (0.464, 0.443, 0.909, 0.912), "Volcanisme effusif (basaltique) et explosif (andésitique)")
_F(_T, "III.", 97, (0.213, 0.243, 0.790, 0.552), "Les plaques lithosphériques et leurs mouvements")
_F(_T, "III.", 99, (0.424, 0.287, 0.911, 0.544), "Subduction de la plaque Nazca sous la plaque sud-américaine")
_F(_T, "III.", 113, (0.206, 0.522, 0.794, 0.930), "Répartition mondiale des séismes et des volcans")
_F(_T, "III.", 115, (0.090, 0.205, 0.910, 0.722), "Structure interne du globe")
_T = "Ensembles géologiques"
_F(_T, "I.", 129, (0.531, 0.255, 0.909, 0.517), "Les grands ensembles géologiques de la Mauritanie")
_F(_T, "I.", 128, (0.170, 0.315, 0.830, 0.676), "Les ères géologiques")
_F(_T, "II.", 132, (0.225, 0.378, 0.776, 0.705), "Ressources minières de la Mauritanie")
_F(_T, "II.", 137, (0.284, 0.325, 0.907, 0.605), "Blocs de prospection de pétrole en Mauritanie")
_F(_T, "II.", 141, (0.174, 0.064, 0.819, 0.709), "Types d’aquifères de la Mauritanie")
_F(_T, "III.", 135, (0.373, 0.122, 0.914, 0.385), "Exploitation du sel à N’Térert (Trarza)")
_R("Ensembles géologiques", "Chaîne des Mauritanides (ouest/sud) : chaîne plissée ancienne.",
   "Chaîne des Mauritanides (ouest/sud) : chaîne plissée ancienne (formations sédimentaires et métamorphiques plissées, surtout lors de l’orogenèse hercynienne, ≈ 300 Ma) ; cuivre-or d’Akjoujt.")
_R("Ensembles géologiques", "Bassin côtier (sénégalo-mauritanien) : sédiments récents ; hydrocarbures en mer.",
   "Bassin côtier (sénégalo-mauritanien) : sédiments du Jurassique au Quaternaire ; hydrocarbures en mer.")
for _k in BOARDS:
    if "Ensembles géologiques" in _k:
        for _s in BOARDS[_k]:
            if _s["h"].startswith("I. Les grands ensembles"):
                _s["lines"].insert(0, "La Mauritanie se subdivise en 5 grands ensembles géologiques :")
                _s["lines"].append("Bassin de Tindouf (extrême nord) : remplissage sédimentaire surtout gréseux, discordant sur le socle.")
_R("Ensembles géologiques", "Réguibat (socle), Taoudéni (sédiments), Mauritanides (chaîne), bassin côtier.", "Réguibat (socle), Taoudéni (sédiments), Mauritanides (chaîne), bassin côtier, bassin de Tindouf.")
