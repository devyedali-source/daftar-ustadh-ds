# Série d'exercices de fin de chapitre — Sciences naturelles 6C.
# k = "book" : exercice du manuel (src = page et numéro) ; "extra" : exercice du même type ; "int" : situation d'intégration.
SERIES = {}

SERIES["Unité I : Cycles de développement et cycles chromosomiques"] = [
 {"k": "book", "src": "p. 73, ex. 3", "q": "Un brin d’ADN a la séquence 3’ ACC GAC TAT ATA TAT CCG CAC TAC TTC GAC ACT 5’. 1) Séquence de l’autre brin. 2) Enzyme qui fabrique l’ARNm et où elle se fixe. 3) Séquence de l’ARNm si ce brin est transcrit.",
  "a": "1) 5’ TGG CTG ATA TAT ATA GGC GTG ATG AAG CTG TGA 3’ (A–T, C–G).\n2) L’ARN polymérase, qui se fixe au promoteur, au début du gène, et lit le brin transcrit dans le sens 3’ → 5’.\n3) 5’ UGG CUG AUA UAU AUA GGC GUG AUG AAG CUG UGA 3’ (même séquence que le brin non transcrit, avec U à la place de T). À partir du codon AUG : Met – Lys – Leu – stop (UGA)."},
 {"k": "book", "src": "p. 74, ex. 4 (1 à 5)", "q": "1) La méiose produit : 2 cellules haploïdes / 4 diploïdes / 4 haploïdes / 2 diploïdes ? 2) La transcription utilise : l’ARN polymérase sur le brin codant / l’ARN polymérase sur le brin non codant / l’ADN polymérase ? 3) La réplication de l’ADN a lieu grâce à : l’ARN polymérase / l’ADN polymérase durant l’interphase ? 4) L’épissage alternatif produit : un seul ARNm / de multiples ARNm / … ? 5) La mitose : source de diversité / donne 4 cellules / conserve le caryotype / produit les gamètes ?",
  "a": "1) 4 cellules haploïdes à partir d’une cellule diploïde. 2) L’ARN polymérase qui lit le brin non codant (brin transcrit). 3) L’ADN polymérase, pendant la phase S de l’interphase. 4) De multiples ARNm à partir d’un même pré-ARNm. 5) Elle conserve toutes les caractéristiques du caryotype."},
 {"k": "book", "src": "p. 75, ex. 4 (6 à 14)", "q": "6) Composition d’un chromosome métaphasique ? 8) Combien de nucléofilaments contient-il ? 9) L’ADN est-il le seul constituant du chromosome ? 10) Qu’est-ce qu’un gène ? 11) Caractéristiques de l’interphase ? 12) Évolution des chromosomes au cours du cycle ? 13) Résultat d’un cycle cellulaire ? 14) Nombre de chromosomes humains ?",
  "a": "6) Deux chromatides réunies par le centromère. 8) Deux. 9) Non : l’ADN est le support de l’information génétique et l’un des constituants (avec des protéines). 10) Une succession de nucléotides codant un polypeptide. 11) Trois étapes (G1, S, G2), avec synthèses moléculaires. 12) Ils se condensent avant la mitose et alternent entre une et deux chromatides. 13) Deux cellules dont les chromosomes ont un nucléofilament. 14) 23 paires (46)."},
 {"k": "book", "src": "p. 72, ex. 2", "q": "On cultive des cellules somatiques et on mesure la quantité d’ADN par cellule ; à un temps t, on ajoute de la colchicine. Que représentent la phase où la quantité d’ADN double, et celle où elle est divisée par deux ? Quelle est l’action de la colchicine ?",
  "a": "Le doublement correspond à la réplication (phase S) ; la division par deux à la mitose (anaphase-télophase). La colchicine empêche la formation du fuseau : les chromosomes ne se séparent pas, la quantité d’ADN reste doublée (et peut doubler encore au cycle suivant, polyploïdie)."},
 {"k": "extra", "src": "", "q": "Une cellule de 2n = 8 chromosomes entre en méiose. Combien de chromosomes et de chromatides en prophase I, à la fin de la méiose I et à la fin de la méiose II ? Combien de combinaisons différentes de gamètes le brassage interchromosomique permet-il ?",
  "a": "Prophase I : 8 chromosomes, 16 chromatides. Fin de méiose I : n = 4 chromosomes à 2 chromatides. Fin de méiose II : 4 chromosomes à 1 chromatide. Combinaisons : 2ⁿ = 2⁴ = 16 (sans compter les crossing-over)."},
 {"k": "extra", "src": "", "q": "Expliquer comment la méiose et la fécondation assurent à la fois la stabilité du caryotype et la diversité des individus.",
  "a": "La méiose divise par deux le nombre de chromosomes (gamètes à n) et la fécondation le rétablit (cellule-œuf à 2n) : le caryotype est stable. Le brassage inter- et intrachromosomique de la méiose et la rencontre au hasard des gamètes créent des combinaisons d’allèles nouvelles."},
 {"k": "int", "src": "", "q": "Un enfant atteint de trisomie 21 possède 47 chromosomes.\n1) Quelle anomalie présente son caryotype ?\n2) Expliquer, à l’aide d’un schéma de la méiose, comment un gamète peut contenir deux chromosomes 21.",
  "a": "1) Trois chromosomes 21 au lieu de deux.\n2) Lors de l’anaphase I (non-disjonction des homologues) ou de l’anaphase II (non-séparation des chromatides), les deux chromosomes 21 partent vers le même pôle : un gamète reçoit deux chromosomes 21 ; fécondé par un gamète normal, il donne une cellule-œuf à 47 chromosomes."},
]

SERIES["Unité II : Phénomènes thermiques de la contraction musculaire"] = [
 {"k": "book", "src": "p. 108, ex. 6", "q": "Pasteur cultive de la levure dans du glucose avec de moins en moins de dioxygène : milieu riche en O₂ : traces d’éthanol, rendement 250 mg de levure/g de glucose ; milieu pauvre : peu d’éthanol, 40 ; sans O₂ : beaucoup d’éthanol, 5,7. Conclure.",
  "a": "En présence d’O₂, la levure respire : dégradation complète du glucose, beaucoup d’énergie, forte multiplication. Sans O₂, elle fermente (glucose → éthanol + CO₂) : dégradation incomplète, peu d’énergie, faible croissance. La respiration est bien plus rentable (36-38 ATP contre 2 ATP par glucose)."},
 {"k": "book", "src": "p. 109, ex. 7", "q": "On stimule un muscle : 1) non traité : le glycogène baisse (1,08 → 0,8 g/kg) et l’acide lactique augmente ; 2) glycolyse bloquée : la phosphocréatine baisse (15-17 → 3-4) ; 3) glycolyse et phosphocréatine bloquées : l’ATP s’annule. a) Source d’énergie dans chaque cas. b) Pourquoi l’ATP est-il la forme d’énergie directement utilisable ?",
  "a": "a) 1) Glycolyse anaérobie (fermentation lactique) qui régénère l’ATP ; 2) phosphocréatine (PC + ADP → C + ATP) ; 3) seule la réserve d’ATP est consommée.\nb) Dans tous les cas la contraction consomme de l’ATP (son hydrolyse par la myosine fournit l’énergie) ; les autres voies ne servent qu’à le régénérer, sa quantité restant stable tant qu’elles fonctionnent."},
 {"k": "book", "src": "p. 107, ex. 3", "q": "a) Les fibres rapides ont un réticulum endoplasmique très développé. b) L’injection de Ca²⁺ dans l’hyaloplasme provoque la contraction. c) Le calcium radioactif est dans le réticulum des fibres relâchées, dans l’hyaloplasme des fibres contractées. Interpréter et préciser le rôle du calcium.",
  "a": "Le réticulum stocke les ions Ca²⁺ ; lors de l’excitation il les libère dans l’hyaloplasme, ce qui déclenche la contraction ; leur repompage (actif, avec ATP) provoque le relâchement. Plus le réticulum est développé, plus ces échanges sont rapides. Le Ca²⁺ démasque les sites de fixation de la myosine sur l’actine."},
 {"k": "book", "src": "p. 108, ex. 5", "q": "On cultive de la levure dans un liquide sucré, flacon A ouvert, flacon B fermé ; on compte les cellules. Quel flacon donne la plus forte multiplication ? Pourquoi ?",
  "a": "Le flacon ouvert A (dioxygène disponible) : la levure respire et tire beaucoup plus d’énergie du glucose, elle se multiplie davantage. Dans B, l’O₂ s’épuise, la levure fermente et se multiplie peu."},
 {"k": "extra", "src": "", "q": "Écrire les équations bilans de la respiration, de la fermentation alcoolique et de la fermentation lactique, avec le nombre d’ATP produits par molécule de glucose.",
  "a": "Respiration : C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O (36 à 38 ATP). Fermentation alcoolique : C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂ (2 ATP). Fermentation lactique : C₆H₁₂O₆ → 2CH₃–CHOH–COOH (2 ATP)."},
 {"k": "extra", "src": "", "q": "Distinguer chaleur initiale et chaleur retardée lors de la contraction musculaire.",
  "a": "La chaleur initiale est dégagée pendant la contraction (hydrolyse de l’ATP, réactions anaérobies rapides) ; la chaleur retardée apparaît après, pendant la récupération, et nécessite du dioxygène (respiration qui reconstitue les réserves)."},
 {"k": "int", "src": "", "q": "Un coureur de 100 m et un marathonien n’utilisent pas les mêmes voies de production d’ATP.\n1) Quelles voies dominent chez chacun ?\n2) Pourquoi le sprinteur est-il essoufflé après la course et pourquoi ses muscles peuvent-ils être douloureux ?",
  "a": "1) Sprint : réserves d’ATP, phosphocréatine et fermentation lactique (voies anaérobies rapides). Marathon : respiration aérobie (glucose et lipides).\n2) Il rembourse la « dette d’oxygène » (respiration qui élimine l’acide lactique et reconstitue les réserves) ; l’accumulation d’acide lactique contribue aux douleurs et à la fatigue."},
]

SERIES["Unité III : Déformations de la croûte — les failles"] = [
 {"k": "book", "src": "p. 130, ex. 2 (A et B)", "q": "A) Corriger : 1) Les mouvements des plaques entraînent des séismes à leurs frontières. 2) Les plaques bougent de quelques km/an. 3) Une centaine de plaques recouvrent la Terre. B) Au niveau d’une fosse océanique ; d’une dorsale ; d’une chaîne de collision : que se passe-t-il ?",
  "a": "A) 1) Exacte. 2) Faux : quelques cm/an. 3) Faux : une douzaine de grandes plaques.\nB) Fosse : une plaque plonge sous une autre. Dorsale : deux plaques s’éloignent. Chaîne de collision : les séismes sont fréquents (le volcanisme y est faible)."},
 {"k": "book", "src": "p. 131, ex. 2 (C)", "q": "Vrai ou faux ? 1) Les zones de convergence engendrent du volcanisme basaltique. 2) Les fosses océaniques se situent au milieu de l’océan. 3) Une dorsale est couverte de volcans andésitiques. 4) Les plaques se rapprochent au niveau des dorsales. 5) Des séismes se produisent en limite de plaque.",
  "a": "1) Faux : un volcanisme andésitique explosif. 2) Faux : en bordure (zones de subduction). 3) Faux : basaltiques. 4) Faux : elles s’éloignent (divergence). 5) Vrai."},
 {"k": "book", "src": "p. 132, ex. 4", "q": "Corriger : 1) Une fosse de subduction est toujours bordée par un arc insulaire. 2) La lithosphère océanique plonge toujours sous un continent. 3) Le magma andésitique doit sa viscosité à sa pauvreté en silice. 4) Les séismes de subduction sont dus à l’étirement de la lithosphère.",
  "a": "1) Elle peut aussi border un continent (cordillère des Andes). 2) Elle peut plonger sous une autre lithosphère océanique. 3) Il est visqueux car riche en silice. 4) Ils sont dus à la compression et au frottement de la plaque plongeante."},
 {"k": "extra", "src": "", "q": "Distinguer faille normale, faille inverse et faille décrochante ; indiquer le type de contrainte associé à chacune.",
  "a": "Faille normale : le compartiment supérieur descend, extension (dorsales, rifts). Faille inverse : il monte, compression (chaînes de collision). Décrochement : déplacement horizontal (failles transformantes)."},
 {"k": "extra", "src": "", "q": "Un pli dont les couches les plus anciennes sont au cœur est-il un anticlinal ou un synclinal ? Quelle contrainte l’a formé ?",
  "a": "Un anticlinal ; il résulte d’une compression (raccourcissement) de roches au comportement souple."},
 {"k": "int", "src": "", "q": "Entre l’Amérique du Sud et l’Afrique, l’Atlantique s’élargit d’environ 3 cm par an.\n1) Quel phénomène se produit au milieu de l’Atlantique ?\n2) Les roches situées à 1500 km de la dorsale ont quel âge environ ?\n3) Que se passe-t-il sur la côte pacifique de l’Amérique du Sud ?",
  "a": "1) Divergence au niveau de la dorsale médio-atlantique : création de lithosphère océanique.\n2) Chaque plaque s’éloigne de 1,5 cm/an : 1500 km/1,5 cm/an = 1,5 × 10⁸ cm/1,5 = 10⁸ ans, soit environ 100 millions d’années.\n3) Subduction de la plaque Nazca sous l’Amérique : fosse, séismes, volcans andésitiques des Andes."},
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


_G("Cycles de développement", "p. 72, ex. 2", 72, (0.09, 0.32, 0.90, 0.50), "Quantité d’ADN par cellule en fonction du temps (colchicine ajoutée)")
_G("Phénomènes thermiques", "p. 108, ex. 5", 108, (0.565, 0.41, 0.91, 0.615), "Nombre de levures dans les flacons A (ouvert) et B (fermé)")
_T = "Cycles de développement"
_X(_T, "Le brin transcrit d’un fragment de gène a la séquence : 3’ TAC GGA TTC ACA CGA ATT 5’.\n"
       "1) Écrire la séquence de l’ARNm correspondant.\n2) À l’aide du code génétique, écrire la séquence des acides aminés.\n"
       "3) Une mutation remplace le 2e nucléotide du 4e triplet (C) par un T. Quelle est la conséquence ?",
   "1) ARNm (complémentaire du brin transcrit, U à la place de T) : 5’ AUG CCU AAG UGU GCU UAA 3’.\n"
   "2) AUG : Met ; CCU : Pro ; AAG : Lys ; UGU : Cys ; GCU : Ala ; UAA : codon stop. Peptide : Met – Pro – Lys – Cys – Ala.\n"
   "3) Le triplet ACA devient ATA ; le codon UGU devient UAU (Tyr) : la cystéine est remplacée par la tyrosine (mutation faux-sens). "
   "La protéine a un acide aminé différent, ce qui peut modifier sa forme et son activité.")
_X(_T, "Chez une espèce, 2n = 8.\n"
       "1) Combien de types de gamètes différents un individu peut-il produire par le seul brassage interchromosomique ?\n"
       "2) Même question chez l’homme (2n = 46).\n"
       "3) Pourquoi le nombre réel de gamètes différents est-il encore plus grand ?",
   "1) n = 4 paires : 2⁴ = 16 types de gamètes.\n"
   "2) n = 23 : 2²³ = 8 388 608 types de gamètes (plus de 8 millions).\n"
   "3) Le brassage intrachromosomique (crossing-over en prophase I) échange des segments entre chromatides homologues : il crée de nouvelles "
   "combinaisons d’allèles sur un même chromosome. Puis la fécondation associe au hasard deux gamètes.")
_X(_T, "Dans une cellule dont 2n = 6, la quantité d’ADN est Q = 6 pg en G1.\n"
       "Préciser la quantité d’ADN et le nombre de chromosomes (et de chromatides par chromosome) : a) en G2 ; b) en métaphase de mitose ; "
       "c) dans chaque cellule fille de mitose ; d) en métaphase I de méiose ; e) à la fin de la division I ; f) dans chaque gamète.",
   "a) G2 : 12 pg ; 6 chromosomes à 2 chromatides.\nb) Métaphase de mitose : 12 pg ; 6 chromosomes à 2 chromatides.\n"
   "c) Cellule fille de mitose : 6 pg ; 6 chromosomes à 1 chromatide.\nd) Métaphase I : 12 pg ; 6 chromosomes à 2 chromatides (3 paires de bivalents).\n"
   "e) Fin de division I : 6 pg ; 3 chromosomes à 2 chromatides (cellule haploïde).\nf) Gamète : 3 pg ; 3 chromosomes à 1 chromatide.")
_X(_T, "Chez une algue, la méiose a lieu juste après la formation du zygote ; toutes les autres cellules sont haploïdes. Chez les mammifères, la méiose "
       "a lieu lors de la formation des gamètes.\n"
       "1) Nommer le type de cycle de chacun.\n2) Représenter chaque cycle par un schéma simple (phase haploïde et phase diploïde).\n"
       "3) Quel est le cycle de la fougère ? Justifier.",
   "1) Algue : cycle haplophasique (le zygote est la seule cellule diploïde). Mammifères : cycle diplophasique (seuls les gamètes sont haploïdes).\n"
   "2) Haplophasique : individu (n) → gamètes (n) → fécondation → zygote (2n) → méiose → spores (n) → individu (n). "
   "Diplophasique : individu (2n) → méiose → gamètes (n) → fécondation → zygote (2n) → individu (2n).\n"
   "3) Haplo-diplophasique : la plante feuillée (sporophyte, 2n) produit des spores par méiose ; la spore donne un prothalle (gamétophyte, n) qui "
   "produit les gamètes ; le zygote redonne un sporophyte. Les deux phases sont développées.")
_T = "Phénomènes thermiques"
_X(_T, "1) Combien de molécules d’ATP sont produites par la dégradation d’une molécule de glucose : a) par respiration ; b) par fermentation ?\n"
       "2) Calculer combien de fois plus de glucose une levure doit consommer en anaérobiose pour produire la même quantité d’ATP.\n"
       "3) Pourquoi le rendement de la fermentation est-il faible ?",
   "1) a) 38 ATP (2 par la glycolyse + 2 par le cycle de Krebs + 34 par la chaîne respiratoire). b) 2 ATP (glycolyse seulement).\n"
   "2) 38 ÷ 2 = 19 fois plus de glucose.\n"
   "3) La dégradation est incomplète : il reste beaucoup d’énergie dans les produits (éthanol ou acide lactique), alors que la respiration oxyde "
   "complètement le glucose en CO₂ et H₂O.")
_X(_T, "On mesure dans un muscle de grenouille isolé la quantité d’ATP et de phosphocréatine avant et après une série de contractions : "
       "1) muscle normal : ATP inchangé, phosphocréatine diminuée ; 2) muscle traité par un poison qui bloque l’enzyme utilisant la "
       "phosphocréatine : ATP diminué, phosphocréatine inchangée.\n"
       "Interpréter ces résultats.",
   "1) Pendant la contraction, l’ATP est hydrolysé, mais il est aussitôt régénéré à partir de la phosphocréatine : "
   "phosphocréatine + ADP → créatine + ATP. Le taux d’ATP reste donc constant, la phosphocréatine baisse.\n"
   "2) Si cette régénération est bloquée, l’ATP consommé n’est plus remplacé : son taux diminue. L’ATP est donc la source directe d’énergie de "
   "la contraction, la phosphocréatine une réserve qui régénère rapidement l’ATP.")
_X(_T, "Une fibre musculaire est perméabilisée et placée dans des milieux différents : a) ATP sans Ca²⁺ : relâchée ; b) ATP + Ca²⁺ : contraction ; "
       "c) Ca²⁺ sans ATP : contracture permanente (rigidité).\n"
       "1) Quel est le rôle du Ca²⁺ ?\n2) Quels sont les deux rôles de l’ATP ?\n3) D’où vient le Ca²⁺ dans une fibre au repos et en activité ?",
   "1) Le Ca²⁺ se fixe sur la troponine ; la tropomyosine se déplace et démasque les sites de fixation de l’actine : les têtes de myosine "
   "peuvent s’y fixer (déclenchement de la contraction).\n"
   "2) L’hydrolyse de l’ATP fournit l’énergie du pivotement des têtes de myosine (glissement des filaments) ; la fixation d’un nouvel ATP "
   "détache la tête de myosine de l’actine : sans ATP, les ponts restent fixés (rigidité, comme la rigidité cadavérique).\n"
   "3) Au repos, le Ca²⁺ est stocké dans le réticulum sarcoplasmique ; l’arrivée du potentiel d’action par les tubules T le libère dans le hyaloplasme.")
_X(_T, "Un muscle fournit un travail mécanique de 30 J et dégage en même temps 70 J de chaleur.\n"
       "1) Calculer l’énergie totale dépensée et le rendement du muscle.\n"
       "2) Pourquoi a-t-on chaud pendant l’effort ?\n3) Quelle chaleur apparaît après la fin de la contraction et à quoi correspond-elle ?",
   "1) Énergie dépensée = 30 + 70 = 100 J ; rendement = 30 ÷ 100 = 30 %.\n"
   "2) La plus grande partie de l’énergie (70 %) est perdue sous forme de chaleur : la température du corps s’élève, et la transpiration permet "
   "d’éliminer cette chaleur.\n"
   "3) La chaleur retardée, plus durable : elle correspond aux réactions de régénération de l’ATP et de la phosphocréatine (respiration, "
   "fermentation) après la contraction ; la chaleur initiale accompagne la contraction et le relâchement.")
_T = "les failles"
_X(_T, "Une faille a un rejet vertical de 120 m. Elle s’est formée en 400 000 ans.\n"
       "1) Calculer la vitesse moyenne du déplacement en mm par an.\n"
       "2) Le compartiment soulevé est celui situé au-dessus du plan de faille (toit). De quel type de faille s’agit-il ? Quelle contrainte l’a formée ?",
   "1) 120 m = 120 000 mm ; 120 000 ÷ 400 000 = 0,3 mm par an.\n"
   "2) Le toit monte par rapport au mur : c’est une faille inverse, formée par une contrainte de compression (raccourcissement de la croûte), "
   "comme dans les zones de convergence.")
_X(_T, "On observe sur une coupe géologique une succession de couches A (la plus ancienne) à D (la plus récente) déformées en une série d’ondulations. "
       "Au cœur du bombement on trouve A, au cœur du creux on trouve D.\n"
       "1) Nommer le bombement et le creux.\n2) Quelle contrainte a formé ces plis ? Dans quel contexte de plaques ?\n"
       "3) Comment distinguer un pli droit d’un pli déjeté ?",
   "1) Bombement à cœur de couches anciennes : anticlinal ; creux à cœur de couches récentes : synclinal.\n"
   "2) Une compression horizontale ; on les rencontre dans les chaînes de montagnes formées par subduction ou collision (convergence).\n"
   "3) Dans un pli droit, le plan axial est vertical et les deux flancs sont symétriques ; dans un pli déjeté, le plan axial est incliné et les "
   "flancs ont des pendages différents.")
_X(_T, "La lithosphère océanique de l’océan Pacifique plonge sous l’Amérique du Sud. On relève des foyers de séismes à 30 km, 150 km et 400 km "
       "de profondeur, de plus en plus loin de la fosse vers l’est.\n"
       "1) Comment s’appelle cette répartition des foyers ?\n2) Que montre-t-elle ?\n3) Quels types de volcanisme et de relief observe-t-on au-dessus ?",
   "1) Le plan de Wadati-Benioff (plan incliné de foyers sismiques).\n"
   "2) Qu’une plaque lithosphérique rigide plonge obliquement dans le manteau : c’est la subduction de la plaque Nazca sous la plaque "
   "sud-américaine.\n"
   "3) Un volcanisme explosif (andésitique) et une chaîne de montagnes (cordillère des Andes) le long de la fosse océanique.")
_X(_T, "Au niveau d’une dorsale, on mesure l’âge des basaltes : à 0 km de l’axe : 0 an ; à 50 km : 2,5 millions d’années ; à 100 km : 5 millions "
       "d’années (de chaque côté de la dorsale).\n"
       "1) Calculer la vitesse d’expansion de chaque côté en cm/an, puis la vitesse totale d’écartement.\n"
       "2) Pourquoi les roches les plus jeunes sont-elles au niveau de l’axe ?",
   "1) 100 km = 10 000 000 cm en 5 000 000 ans : 2 cm/an de chaque côté ; écartement total = 4 cm/an.\n"
   "2) Le magma remonte et se solidifie au niveau de l’axe de la dorsale : il forme une nouvelle lithosphère océanique qui s’écarte ensuite "
   "de part et d’autre (divergence) ; plus on s’éloigne de l’axe, plus le plancher est ancien.")
