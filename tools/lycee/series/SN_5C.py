# Série d'exercices de fin de chapitre — Sciences naturelles 5C.
# k = "book" : exercice du manuel (src = page et numéro) ; "extra" : exercice du même type ; "int" : situation d'intégration.
SERIES = {}

SERIES["Unité I : Substances dissoutes, pression osmotique et perméabilité"] = [
 {"k": "book", "src": "p. 19, QCM 2", "q": "Choisir la (les) bonne(s) réponse(s) :\n1) Le passage de l’eau du milieu le moins concentré vers le plus concentré est : a) diffusion active ; b) osmose ; c) phagocytose ; d) pinocytose.\n2) Une hématie ayant absorbé de l’eau est : a) crénelée ; b) en milieu isotonique ; c) en milieu hypertonique ; d) aucune proposition.\n4) L’aspect réduit et crénelé des hématies montre qu’elles : a) ont absorbé de l’eau ; b) sont en milieu hypertonique ; c) ont éclaté ; d) sont en milieu isotonique.\n5) Caractéristique d’un transport actif : a) formation d’une vésicule ; b) consommation d’ATP ; c) diffusion sans ATP ; d) passage de l’eau.\n6) Transport contre le gradient de concentration : a) l’eau ; b) transport actif ; c) transport facilité ; d) diffusion passive.",
  "a": "1) b. 2) d (elle a gonflé : elle était en milieu hypotonique). 4) b. 5) b. 6) b."},
 {"k": "book", "src": "p. 20, ex. 3", "q": "Des cellules d’épiderme de chou rouge sont placées dans du saccharose : 0,2 ; 0,4 ; 0,6 ; 0,8 ; 1 mol/L donnent 8 ; 75 ; 95 ; 100 ; 100 cellules plasmolysées sur 100. 1) Pourquoi les cellules ne se plasmolysent-elles pas toutes à la même concentration ? 2) Calculer la pression osmotique moyenne (équilibre à 50 % de cellules plasmolysées ; 27 °C ; R = 0,082 L·atm·mol⁻¹·K⁻¹).",
  "a": "1) Les cellules n’ont pas toutes la même concentration vacuolaire : chacune se plasmolyse quand le milieu devient hypertonique pour elle.\n2) Par interpolation entre 0,2 (8 %) et 0,4 mol/L (75 %), 50 % correspond à C ≈ 0,33 mol/L. P = CRT = 0,33 × 0,082 × 300 ≈ 8,0 atm."},
 {"k": "book", "src": "p. 20, ex. 4", "q": "Des cellules de pétales de canna sont placées dans l’urée à 12 g/L (vacuole très développée, rose), 13,5 g/L (léger décollement) et 15 g/L (vacuole très rétractée). 1) Interpréter. 2) Pression osmotique du contenu cellulaire (20 °C). 3) Concentration en NaCl donnant les mêmes effets que la solution 1.",
  "a": "1) Solution 1 : hypotonique, l’eau entre (turgescence). Solution 2 : début de plasmolyse, proche de l’isotonie. Solution 3 : hypertonique, plasmolyse marquée.\n2) Isotonie ≈ 13,5 g/L d’urée (60 g/mol) : 0,225 mol/L ; P = 0,225 × 0,082 × 293 ≈ 5,4 atm.\n3) 12 g/L d’urée = 0,2 mol/L de particules ; NaCl donne 2 ions : 0,1 mol/L × 58,5 ≈ 5,85 g/L."},
 {"k": "book", "src": "p. 21, ex. 5 (1, 3 b)", "q": "1) Vrai ou faux : a) la diffusion de substances dissoutes à travers une membrane perméable s’appelle dialyse ; d) la perméabilité est différentielle si la membrane laisse passer certaines substances et pas d’autres ; f) la membrane cellulosique peut éclater sous une entrée excessive d’eau. 2) Concentration en g/L d’une solution de NaCl isotonique à une solution d’urée à 0,5 mol/L.",
  "a": "1) a) Vrai. d) Vrai. f) Faux : la paroi cellulosique résiste et limite l’entrée d’eau (turgescence) ; ce sont les cellules animales (hématies) qui éclatent.\n2) Il faut 0,5 mol/L de particules, soit 0,25 mol/L de NaCl : 0,25 × 58,5 ≈ 14,6 g/L."},
 {"k": "book", "src": "p. 21, ex. 6", "q": "Des cellules de pétale colorées sont placées dans l’urée à 1 % (vacuole grande), 1,8 % (cellule normale) et 6 % (vacuole petite). 1) Phénomènes dans 1 et 3. 2) Pression osmotique du milieu intracellulaire (20 °C).",
  "a": "1) 1 % : milieu hypotonique, turgescence ; 6 % : milieu hypertonique, plasmolyse. (Colorant vital : rouge neutre.)\n2) 1,8 % = 18 g/L = 0,3 mol/L : P = 0,3 × 0,082 × 293 ≈ 7,2 atm."},
 {"k": "book", "src": "p. 22, ex. 8", "q": "Des cylindres de pomme de terre de 30 mm séjournent dans des solutions de 0 à 0,7 mol/L ; longueurs finales : 31,6 ; 30,5 ; 30,2 ; 29,2 ; 28,5 ; 28,5 ; 28,4 ; 28,4 mm. Concentration isotonique et pression osmotique (17 °C).",
  "a": "La longueur reste 30 mm entre 0,2 (30,2) et 0,3 mol/L (29,2) : C ≈ 0,22 mol/L. P = 0,22 × 0,082 × 290 ≈ 5,2 atm."},
 {"k": "extra", "src": "", "q": "Dans une solution d’urée hypertonique, une cellule se plasmolyse puis redevient turgescente après un certain temps ; dans le saccharose de même concentration, elle reste plasmolysée. Expliquer.",
  "a": "La membrane est perméable à l’urée, qui pénètre peu à peu dans la cellule : les concentrations s’égalisent et l’eau rentre (déplasmolyse spontanée). Elle est imperméable au saccharose : la plasmolyse persiste."},
 {"k": "int", "src": "", "q": "Un agriculteur arrose son jardin avec une eau trop salée et constate que ses plantes se fanent ; un infirmier prépare du sérum physiologique à 9 g/L de NaCl pour une perfusion.\n1) Expliquer pourquoi les plantes fanent.\n2) Pourquoi le sérum doit-il être à 9 g/L et pas de l’eau pure ? Calculer sa pression osmotique à 37 °C.",
  "a": "1) Le sol devient hypertonique : l’eau sort des cellules des racines (plasmolyse), la plante perd sa turgescence.\n2) Le sérum doit être isotonique au plasma : dans l’eau pure les hématies éclateraient (hémolyse). C(particules) = 2 × 9/58,5 ≈ 0,31 mol/L ⇒ P ≈ 0,31 × 0,082 × 310 ≈ 7,8 atm."},
]

SERIES["Unité II : La digestion et le devenir des nutriments"] = [
 {"k": "book", "src": "p. 51, QCM", "q": "1) Principale source d’énergie immédiate : protéines, lipides, glucides ou vitamines ? 2) Nutriment de construction et de réparation des tissus ? 3) Vitamine liposoluble : C, B12, A ou B6 ? 6) Une carence prolongée en fer provoque ? 10) La digestion commence dans ? 11) Rôle de la bile ? 12) Où les nutriments passent-ils dans le sang ?",
  "a": "1) Les glucides. 2) Les protéines. 3) La vitamine A. 6) L’anémie ferriprive. 10) La bouche. 11) Faciliter la digestion des graisses (émulsion). 12) Au niveau de l’intestin grêle (villosités)."},
 {"k": "book", "src": "p. 53, ex. 2 et 3", "q": "1) Calculer et interpréter l’IMC d’une personne de 78 kg mesurant 1,78 m. 2) Besoins énergétiques journaliers d’une femme sédentaire de 60 kg (25 à 30 kcal/kg/jour).",
  "a": "1) IMC = 78/1,78² ≈ 24,6 kg/m² : corpulence normale (18,5 à 25), proche de la limite du surpoids.\n2) 60 × 25 = 1500 à 60 × 30 = 1800 kcal par jour."},
 {"k": "book", "src": "p. 53, ex. 1 (2) et ex. 6", "q": "Vrai ou faux ? Corriger les fausses : a) Les vitamines sont des nutriments énergétiques. b) Les lipides apportent plus d’énergie que les glucides. c) L’eau est une boisson riche en vitamines. d) Une personne de 50 ans a des besoins énergétiques plus importants qu’un adolescent. e) La sous-alimentation est une alimentation par excès de glucides.",
  "a": "a) Faux : elles n’apportent pas d’énergie, elles sont indispensables au fonctionnement. b) Vrai (9 kcal/g contre 4). c) Faux : l’eau n’apporte pas de vitamines (elle peut contenir des sels minéraux). d) Faux : l’adolescent, en croissance et actif, a des besoins plus élevés. e) Faux : c’est un apport insuffisant en quantité."},
 {"k": "book", "src": "p. 54, ex. 9", "q": "1) Citer quatre aliments riches en protéines. 2) Une ration de 2400 kcal comprend 60 g de protides : combien de calories apportent-ils ?",
  "a": "1) Viande, poisson, œufs, lait, légumineuses (niébé, lentilles), arachide.\n2) 60 × 4 = 240 kcal, soit 10 % de la ration."},
 {"k": "book", "src": "p. 54, ex. 10", "q": "Un jeune a besoin de 2400 kcal par jour. Avec la répartition conseillée 15 % de protéines, 30 % de lipides et 55 % de glucides : calories et masses de chaque nutriment (4, 9 et 4 kcal/g).",
  "a": "Protéines : 360 kcal ⇒ 90 g ; lipides : 720 kcal ⇒ 80 g ; glucides : 1320 kcal ⇒ 330 g. Il faut aussi de l’eau, des sels minéraux, des vitamines et des fibres."},
 {"k": "book", "src": "p. 54, ex. 12", "q": "Des rats reçoivent une nourriture sans glucose, sans protéines, contenant des lipides et de l’amidon. 1) Ce régime apporte-t-il tous les aliments simples nécessaires ? 2) Sous quelles formes les trouve-t-on dans le sang ? 3) Que faut-il ajouter ?",
  "a": "1) Non : il manque les protéines (acides aminés), indispensables à la construction de l’organisme.\n2) L’amidon est digéré en glucose ; les lipides en acides gras et glycérol.\n3) Des aliments riches en protéines (viande, lait, œufs…)."},
 {"k": "extra", "src": "", "q": "Compléter le tableau des digestions : amidon → ? (enzymes : amylase salivaire et pancréatique, maltase) ; protéines → ? (pepsine, trypsine, peptidases) ; lipides → ? (lipase, avec la bile).",
  "a": "Amidon → maltose → glucose ; protéines → polypeptides → acides aminés ; lipides → acides gras + glycérol."},
 {"k": "int", "src": "", "q": "Un enfant de 3 ans, nourri presque uniquement de bouillie de mil, présente un ventre gonflé, des œdèmes, une peau abîmée et un retard de croissance.\n1) Quelle maladie peut-on soupçonner ? Quelle est sa cause ?\n2) Proposer une ration améliorée avec des aliments disponibles localement.",
  "a": "1) Le kwashiorkor : carence en protéines (malnutrition protéino-énergétique).\n2) Ajouter du lait, du poisson séché, des œufs, de la viande ou des légumineuses (niébé, arachide) à chaque repas, avec des fruits et légumes pour les vitamines et les minéraux."},
]

SERIES["Unité III : Séisme et volcanisme"] = [
 {"k": "book", "src": "p. 82, QCM 1 et 2", "q": "1) Le point en profondeur où naît le séisme : épicentre, foyer ou faille ? 2) L’échelle qui mesure l’énergie libérée : Mercalli, Richter ou Celsius ? 3) Le magma sorti en surface s’appelle ? 4) Le réservoir souterrain de magma ? 5) Une éruption calme avec coulées fluides est dite ?",
  "a": "1) Le foyer (hypocentre). 2) L’échelle de Richter (Mercalli mesure l’intensité des dégâts). 3) La lave. 4) La chambre magmatique. 5) Effusive."},
 {"k": "book", "src": "p. 83, ex. 1 et 2", "q": "Relier chaque terme à sa définition : foyer ; épicentre ; faille ; ondes sismiques ; cratère ; nuée ardente ; cendres volcaniques.",
  "a": "Foyer : point en profondeur où naît le séisme. Épicentre : point de la surface où les secousses sont les plus fortes, à la verticale du foyer. Faille : fracture où les roches glissent. Ondes sismiques : vibrations qui se propagent dans les roches. Cratère : ouverture au sommet du volcan. Nuée ardente : mélange de gaz brûlants et de débris qui dévale les pentes. Cendres : fines particules projetées. (La « bile » est un piège : c’est un liquide digestif.)"},
 {"k": "book", "src": "p. 83, ex. 3 et 4", "q": "Vrai ou faux : 1) Un séisme peut être causé par le déplacement des plaques. 2) L’épicentre est en profondeur. 3) Les ondes se propagent dans toutes les directions à partir du foyer. 4) L’échelle de Mercalli mesure l’énergie libérée. 5) Tous les volcans entrent en éruption de la même manière. 6) Les volcans explosifs peuvent produire des nuées ardentes.",
  "a": "1) Vrai. 2) Faux : il est en surface (c’est le foyer qui est en profondeur). 3) Vrai. 4) Faux : elle mesure l’intensité (effets) ; c’est Richter qui mesure la magnitude. 5) Faux : effusifs ou explosifs. 6) Vrai."},
 {"k": "book", "src": "p. 84, ex. 7 (2)", "q": "Corriger les affirmations inexactes : a) Le volcanisme basaltique sous-marin existe dans les dorsales et les arcs insulaires. b) Les tsunamis sont provoqués par des séismes sous-marins. c) Les limites des plaques coïncident avec celles des continents. d) Les fosses océaniques sont au milieu de l’océan. e) Une dorsale est couverte de volcans andésitiques. f) Des séismes se produisent en limite de plaques.",
  "a": "a) Inexacte : le volcanisme basaltique est celui des dorsales ; les arcs insulaires ont un volcanisme andésitique (explosif). b) Exacte. c) Inexacte : une plaque peut porter un continent et un océan. d) Inexacte : elles bordent les continents ou les arcs insulaires (zones de subduction). e) Inexacte : volcans basaltiques. f) Exacte."},
 {"k": "book", "src": "p. 85, ex. 9 (1)", "q": "Corriger : a) Les ondes P et S traversent toutes les couches du globe. b) Une onde sismique ralentit quand la densité du milieu augmente. c) Les matériaux du noyau se comportent tous comme des solides.",
  "a": "a) Les ondes S ne traversent pas le noyau externe liquide (seules les ondes P le traversent). b) Elle accélère en général quand la rigidité et la densité augmentent avec la profondeur. c) Le noyau externe est liquide ; seule la graine (noyau interne) est solide."},
 {"k": "extra", "src": "", "q": "Une station enregistre l’arrivée des ondes P à 10 h 00 min 00 s et des ondes S à 10 h 00 min 25 s. Avec vP = 6 km/s et vS = 3,5 km/s, calculer la distance au foyer.",
  "a": "d/3,5 − d/6 = 25 s ⇒ d(0,2857 − 0,1667) = 25 ⇒ d ≈ 210 km."},
 {"k": "int", "src": "", "q": "Une ville est située au pied d’un volcan explosif endormi, dans une région sismique.\n1) Quels risques ses habitants courent-ils ?\n2) Proposer quatre mesures de prévention.",
  "a": "1) Nuées ardentes, retombées de cendres, coulées de boue, effondrement des bâtiments lors des séismes, éventuels tsunamis si la ville est côtière.\n2) Surveiller le volcan (sismographes, mesure des gaz et des déformations), construire selon des normes parasismiques, établir des plans d’évacuation et faire des exercices, éviter de construire dans les vallées où descendent les coulées."},
]


def _key(t):
    ks = [k for k in SERIES if t in k]
    assert len(ks) == 1, t
    return ks[0]


def _G(t, src, page, rect, caption):
    """يضيف رسم الكتاب إلى تمرين السلسلة الذي مصدره src."""
    es = [e for e in SERIES[_key(t)] if e.get("src", "").startswith(src)]
    assert len(es) == 1, src
    es[0]["fig"] = {"page": page, "rect": list(rect), "caption": caption}


def _X(t, q, a):
    """تمرين إضافي (extra) بعد تمارين الكتاب، قبل الوضعية الإدماجية."""
    L = SERIES[_key(t)]
    i = next((j for j, e in enumerate(L) if e["k"] == "int"), len(L))
    L.insert(i, {"k": "extra", "src": "", "q": q, "a": a})


_T = "Substances dissoutes"
_X(_T, "1) Calculer la pression osmotique d’une solution de saccharose à 0,3 mol/L à 20 °C.\n"
       "2) Quelle concentration de NaCl (en mol/L puis en g/L) faut-il pour obtenir la même pression osmotique à la même température ? "
       "(Na = 23 ; Cl = 35,5 ; R = 0,082)",
   "1) Le saccharose ne se dissocie pas (i = 1) ; T = 20 + 273 = 293 K. P = 1 × 0,3 × 0,082 × 293 ≈ 7,21 atm.\n"
   "2) NaCl donne 2 ions (i = 2) : 2 × C = 0,3 → C = 0,15 mol/L. M(NaCl) = 23 + 35,5 = 58,5 g/mol ; 0,15 × 58,5 ≈ 8,78 g/L.")
_X(_T, "Des fragments d’épiderme d’oignon violet sont placés dans des solutions de saccharose. À 0,20 mol/L aucune cellule n’est plasmolysée ; "
       "à 0,25 mol/L, environ la moitié des cellules commencent à se plasmolyser (plasmolyse limite) ; à 0,35 mol/L toutes sont plasmolysées. "
       "La température est de 25 °C.\n"
       "1) Expliquer ces résultats.\n2) En déduire la pression osmotique du suc vacuolaire.",
   "1) À 0,20 mol/L le milieu est hypotonique : l’eau entre ou les cellules restent turgescentes. À 0,35 mol/L il est hypertonique : l’eau sort, "
   "la vacuole se rétracte, toutes les cellules se plasmolysent. À 0,25 mol/L le milieu est à peu près isotonique au suc vacuolaire : "
   "c’est la plasmolyse limite.\n"
   "2) À la plasmolyse limite, le suc vacuolaire a la même pression osmotique que la solution : P = 1 × 0,25 × 0,082 × (25 + 273) ≈ 6,11 atm.")
_X(_T, "On place des globules rouges dans quatre tubes : (1) NaCl à 4 g/L ; (2) NaCl à 9 g/L ; (3) NaCl à 15 g/L ; (4) urée à 18 g/L "
       "(l’urée traverse librement la membrane). Prévoir et expliquer l’aspect des hématies dans chaque tube.",
   "(1) Milieu hypotonique : l’eau entre par osmose, les hématies gonflent et éclatent (hémolyse).\n"
   "(2) Milieu à peu près isotonique : les hématies gardent leur forme.\n"
   "(3) Milieu hypertonique : l’eau sort, les hématies se ratatinent (crénelées).\n"
   "(4) L’urée diffuse dans les hématies jusqu’à l’égalité des concentrations ; elle n’intervient donc pas dans l’équilibre osmotique : "
   "tout se passe comme dans de l’eau pure, l’eau entre et les hématies éclatent (hémolyse).")
_X(_T, "Une algue d’eau de mer contient 500 fois plus d’ions K⁺ que l’eau de mer. On ajoute du cyanure (poison qui bloque la production d’ATP) : "
       "le K⁺ cesse de s’accumuler et sort peu à peu de l’algue. Par ailleurs, l’entrée du glucose dans une cellule augmente avec sa concentration "
       "extérieure puis atteint un maximum (saturation).\n"
       "1) Quel est le mode de passage du K⁺ ? Justifier.\n2) Quel est le mode de passage du glucose ? Justifier.",
   "1) Le K⁺ entre contre son gradient de concentration et ce passage cesse sans ATP : c’est un transport actif (pompe membranaire consommant "
   "de l’énergie). Sans pompe, le K⁺ ressort par diffusion selon son gradient.\n"
   "2) Le glucose entre dans le sens de son gradient, sans énergie, mais le flux atteint un maximum : le nombre de protéines transporteuses est limité. "
   "C’est une diffusion facilitée.")
_T = "La digestion"
_X(_T, "Un jeune consomme dans la journée 300 g de glucides, 80 g de protides et 70 g de lipides (1 g de glucides ou de protides = 4 kcal ; "
       "1 g de lipides = 9 kcal).\n"
       "1) Calculer l’énergie apportée par chaque catégorie et l’énergie totale.\n"
       "2) Calculer le pourcentage de chaque catégorie et comparer à la répartition conseillée (55 % glucides, 30 % lipides, 15 % protides).",
   "1) Glucides : 300 × 4 = 1 200 kcal ; protides : 80 × 4 = 320 kcal ; lipides : 70 × 9 = 630 kcal. Total = 2 150 kcal.\n"
   "2) Glucides : 1 200 ÷ 2 150 ≈ 55,8 % ; protides : 320 ÷ 2 150 ≈ 14,9 % ; lipides : 630 ÷ 2 150 ≈ 29,3 %. "
   "La répartition est très proche de celle conseillée : la ration est équilibrée sur le plan énergétique.")
_X(_T, "On mesure l’activité de la pepsine sur l’albumine à 37 °C selon le pH : pH 1 : 60 % ; pH 2 : 100 % ; pH 3 : 70 % ; pH 5 : 20 % ; pH 7 : 0 %.\n"
       "1) Quel est le pH optimal de la pepsine ?\n2) Où cette enzyme agit-elle dans le tube digestif ? Pourquoi cesse-t-elle d’agir dans le duodénum ?\n"
       "3) Quelles enzymes poursuivent ensuite la digestion des protides ?",
   "1) pH 2 (activité maximale).\n"
   "2) Dans l’estomac, dont le suc gastrique contient de l’acide chlorhydrique (milieu très acide). Dans le duodénum, le suc pancréatique et la bile "
   "rendent le milieu neutre à basique : la pepsine devient inactive.\n"
   "3) La trypsine du suc pancréatique et les peptidases du suc intestinal, qui transforment les polypeptides en acides aminés.")
_X(_T, "On prépare trois tubes à 37 °C contenant de l’huile et quelques gouttes d’un indicateur coloré de pH : tube A : + suc pancréatique ; "
       "tube B : + suc pancréatique + bile ; tube C : + bile seule. Après 30 min, le milieu devient acide dans A (lentement) et dans B (rapidement) ; "
       "il ne change pas dans C.\n"
       "1) Pourquoi le milieu devient-il acide ?\n2) Quel est le rôle de la bile ? Contient-elle une enzyme ?",
   "1) La lipase du suc pancréatique hydrolyse les lipides en acides gras et glycérol ; les acides gras acidifient le milieu.\n"
   "2) La bile seule ne digère pas les lipides (tube C) : elle ne contient pas d’enzyme. Elle émulsionne les graisses en fines gouttelettes, ce qui "
   "augmente la surface d’action de la lipase : la digestion est plus rapide (tube B).")
_X(_T, "Une heure après un repas riche en amidon, on dose le glucose : sang de l’artère qui irrigue l’intestin : 1 g/L ; sang de la veine porte "
       "(entre l’intestin et le foie) : 1,8 g/L ; sang des veines sus-hépatiques (sortant du foie) : 1,1 g/L.\n"
       "1) Expliquer l’augmentation du glucose entre l’artère et la veine porte.\n2) Expliquer la diminution à la sortie du foie.\n"
       "3) Que devient ce glucose entre les repas ?",
   "1) L’amidon a été digéré en glucose, absorbé au niveau des villosités de l’intestin grêle et passé dans le sang de la veine porte.\n"
   "2) Le foie retient l’excès de glucose et le stocke sous forme de glycogène.\n"
   "3) Entre les repas, le foie hydrolyse le glycogène et libère du glucose dans le sang : la glycémie reste voisine de 1 g/L.")
_T = "Séisme et volcanisme"
_X(_T, "Avec vP = 6 km/s et vS = 3,5 km/s, l’écart entre l’arrivée des ondes S et des ondes P est de 20 s à la station A et de 40 s à la station B.\n"
       "1) Montrer que la distance au foyer vaut d = Δt × vP × vS ÷ (vP − vS).\n2) Calculer les distances pour A et B.\n"
       "3) Combien de stations faut-il pour localiser l’épicentre ? Comment ?",
   "1) d = vP × tP = vS × tS et Δt = tS − tP = d/vS − d/vP = d (vP − vS)/(vP × vS), d’où d = Δt × vP × vS ÷ (vP − vS).\n"
   "2) vP × vS ÷ (vP − vS) = 21 ÷ 2,5 = 8,4 km/s. A : 20 × 8,4 = 168 km ; B : 40 × 8,4 = 336 km.\n"
   "3) Au moins trois stations : on trace autour de chacune un cercle de rayon égal à sa distance ; l’épicentre est le point commun aux trois cercles.")
_X(_T, "Le séisme X a une magnitude de 5 sur l’échelle de Richter et le séisme Y une magnitude de 7.\n"
       "1) Sachant que chaque degré correspond à une énergie environ 30 fois plus grande, combien de fois Y a-t-il libéré plus d’énergie que X ?\n"
       "2) Le séisme X a-t-il forcément causé moins de dégâts que Y ? Expliquer la différence entre magnitude et intensité.",
   "1) 2 degrés d’écart : 30 × 30 = 900 fois plus d’énergie environ.\n"
   "2) Pas forcément. La magnitude mesure l’énergie libérée au foyer (une seule valeur par séisme). L’intensité (échelle MSK) mesure les effets "
   "observés (dégâts, perception) en un lieu : elle dépend aussi de la profondeur du foyer, de la distance à l’épicentre, du sol et de la qualité "
   "des constructions. Un séisme de magnitude 5 peu profond sous une ville mal construite peut faire plus de dégâts qu’un séisme de 7 profond "
   "dans une région désertique.")
_X(_T, "Comparer deux volcans : volcan A : lave à 1 200 °C, pauvre en silice et en gaz, coulées de lave sur des kilomètres ; volcan B : lave à 800 °C, "
       "riche en silice et en gaz, explosions, nuées ardentes, dôme de lave.\n"
       "1) Quel est le type d’éruption de chacun ?\n2) Pourquoi B est-il plus dangereux ?\n"
       "3) Dans quel contexte de plaques trouve-t-on chacun de ces volcans ?",
   "1) A : éruption effusive (lave fluide, basaltique, type hawaïen). B : éruption explosive (lave visqueuse, andésitique, type péléen).\n"
   "2) La lave visqueuse retient les gaz qui s’accumulent et s’échappent brutalement : explosions, projections et nuées ardentes très rapides et "
   "brûlantes, difficiles à fuir.\n"
   "3) A : zones de divergence (dorsales) ou points chauds. B : zones de convergence (subduction), comme la ceinture de feu du Pacifique.")
_X(_T, "L’océan Atlantique s’ouvre à une vitesse moyenne d’environ 2 cm par an au niveau de la dorsale.\n"
       "1) Combien de temps a-t-il fallu pour créer un océan de 3 000 km de large à cette vitesse ?\n"
       "2) Où se forme la nouvelle lithosphère océanique ? Quel type de volcanisme y observe-t-on ?",
   "1) 3 000 km = 300 000 000 cm ; 300 000 000 ÷ 2 = 150 000 000 ans, soit 150 millions d’années.\n"
   "2) Au niveau de la dorsale (limite divergente), où le magma remonte et refroidit : volcanisme effusif de lave basaltique, souvent sous-marin.")
