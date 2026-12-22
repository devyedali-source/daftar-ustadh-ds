# Série d'exercices de fin de chapitre — Sciences naturelles 6D.
SERIES = {'Chapitre I : Cycles de développement et cycles chromosomiques': [{'k': 'book',
                                                                    'src': 'p. 56, ex. 3',
                                                                    'q': 'Un brin d’ADN a la séquence 3’ ACC GAC TAT ATA TAT CCG CAC TAC TTC GAC ACT 5’. 1) Séquence de l’autre brin. 2) Enzyme qui '
                                                                         'fabrique l’ARNm et où elle se fixe. 3) Séquence de l’ARNm si ce brin est transcrit.',
                                                                    'a': '1) 5’ TGG CTG ATA TAT ATA GGC GTG ATG AAG CTG TGA 3’ (A–T, C–G).\n'
                                                                         '2) L’ARN polymérase, qui se fixe au promoteur, au début du gène, et lit le brin transcrit dans le sens 3’ → 5’.\n'
                                                                         '3) 5’ UGG CUG AUA UAU AUA GGC GUG AUG AAG CUG UGA 3’ (même séquence que le brin non transcrit, avec U à la place de T). À '
                                                                         'partir du codon AUG : Met – Lys – Leu – stop (UGA).'},
                                                                   {'k': 'book',
                                                                    'src': 'p. 57, ex. 4 (1 à 5)',
                                                                    'q': '1) La méiose produit : 2 cellules haploïdes / 4 diploïdes / 4 haploïdes / 2 diploïdes ? 2) La transcription utilise : l’ARN '
                                                                         'polymérase sur le brin codant / l’ARN polymérase sur le brin non codant / l’ADN polymérase ? 3) La réplication de l’ADN a '
                                                                         'lieu grâce à : l’ARN polymérase / l’ADN polymérase durant l’interphase ? 4) L’épissage alternatif produit : un seul ARNm / '
                                                                         'de multiples ARNm / … ? 5) La mitose : source de diversité / donne 4 cellules / conserve le caryotype / produit les gamètes '
                                                                         '?',
                                                                    'a': '1) 4 cellules haploïdes à partir d’une cellule diploïde. 2) L’ARN polymérase qui lit le brin non codant (brin transcrit). 3) '
                                                                         'L’ADN polymérase, pendant la phase S de l’interphase. 4) De multiples ARNm à partir d’un même pré-ARNm. 5) Elle conserve '
                                                                         'toutes les caractéristiques du caryotype.'},
                                                                   {'k': 'book',
                                                                    'src': 'p. 57, ex. 4 (6 à 14)',
                                                                    'q': '6) Composition d’un chromosome métaphasique ? 8) Combien de nucléofilaments contient-il ? 9) L’ADN est-il le seul '
                                                                         'constituant du chromosome ? 10) Qu’est-ce qu’un gène ? 11) Caractéristiques de l’interphase ? 12) Évolution des chromosomes '
                                                                         'au cours du cycle ? 13) Résultat d’un cycle cellulaire ? 14) Nombre de chromosomes humains ?',
                                                                    'a': '6) Deux chromatides réunies par le centromère. 8) Deux. 9) Non : l’ADN est le support de l’information génétique et l’un des '
                                                                         'constituants (avec des protéines). 10) Une succession de nucléotides codant un polypeptide. 11) Trois étapes (G1, S, G2), '
                                                                         'avec synthèses moléculaires. 12) Ils se condensent avant la mitose et alternent entre une et deux chromatides. 13) Deux '
                                                                         'cellules dont les chromosomes ont un nucléofilament. 14) 23 paires (46).'},
                                                                   {'k': 'book',
                                                                    'src': 'p. 55-56, ex. 2',
                                                                    'q': 'On cultive des cellules somatiques et on mesure la quantité d’ADN par cellule ; à un temps t, on ajoute de la colchicine. '
                                                                         'Que représentent la phase où la quantité d’ADN double, et celle où elle est divisée par deux ? Quelle est l’action de la '
                                                                         'colchicine ?',
                                                                    'a': 'Le doublement correspond à la réplication (phase S) ; la division par deux à la mitose (anaphase-télophase). La colchicine '
                                                                         'empêche la formation du fuseau : les chromosomes ne se séparent pas, la quantité d’ADN reste doublée (et peut doubler encore '
                                                                         'au cycle suivant, polyploïdie).'},
                                                                   {'k': 'extra',
                                                                    'src': '',
                                                                    'q': 'Une cellule de 2n = 8 chromosomes entre en méiose. Combien de chromosomes et de chromatides en prophase I, à la fin de la '
                                                                         'méiose I et à la fin de la méiose II ? Combien de combinaisons différentes de gamètes le brassage interchromosomique '
                                                                         'permet-il ?',
                                                                    'a': 'Prophase I : 8 chromosomes, 16 chromatides. Fin de méiose I : n = 4 chromosomes à 2 chromatides. Fin de méiose II : 4 '
                                                                         'chromosomes à 1 chromatide. Combinaisons : 2ⁿ = 2⁴ = 16 (sans compter les crossing-over).'},
                                                                   {'k': 'extra',
                                                                    'src': '',
                                                                    'q': 'Expliquer comment la méiose et la fécondation assurent à la fois la stabilité du caryotype et la diversité des individus.',
                                                                    'a': 'La méiose divise par deux le nombre de chromosomes (gamètes à n) et la fécondation le rétablit (cellule-œuf à 2n) : le '
                                                                         'caryotype est stable. Le brassage inter- et intrachromosomique de la méiose et la rencontre au hasard des gamètes créent des '
                                                                         'combinaisons d’allèles nouvelles.'},
                                                                   {'k': 'int',
                                                                    'src': '',
                                                                    'q': 'Un enfant atteint de trisomie 21 possède 47 chromosomes.\n'
                                                                         '1) Quelle anomalie présente son caryotype ?\n'
                                                                         '2) Expliquer, à l’aide d’un schéma de la méiose, comment un gamète peut contenir deux chromosomes 21.',
                                                                    'a': '1) Trois chromosomes 21 au lieu de deux.\n'
                                                                         '2) Lors de l’anaphase I (non-disjonction des homologues) ou de l’anaphase II (non-séparation des chromatides), les deux '
                                                                         'chromosomes 21 partent vers le même pôle : un gamète reçoit deux chromosomes 21 ; fécondé par un gamète normal, il donne une '
                                                                         'cellule-œuf à 47 chromosomes.'}],
 'Chapitre II : Régulation de la glycémie et diabète': [{'k': 'book',
                                                         'src': 'p. 91, ex. 1 (1 à 6)',
                                                         'q': 'Choisir la (les) bonne(s) réponse(s) : 1) Le foie : seul effecteur / libère seulement du glucose / possède les enzymes d’hydrolyse du '
                                                              'glycogène / est sensible au glucagon ? 2) La glycémie : taux de glucose plasmatique / diminuée chez le diabétique / diminue après un '
                                                              'exercice / diminue après un repas ? 3) Une glycosurie est ? 4) La néoglucogenèse est ? 5) L’insuline : non protéique / hyperglycémiante '
                                                              '/ sécrétée après un repas riche en glucides / sécrétée par le pancréas exocrine ? 6) Valeur de référence de la glycémie ?',
                                                         'a': '1) C et D. 2) A et C. 3) La présence de glucose dans les urines. 4) La synthèse de glucose à partir de substrats non glucidiques. 5) C '
                                                              '(elle est sécrétée par les cellules β des îlots de Langerhans, pancréas endocrine). 6) Environ 0,9 g/L, variable régulée car le corps a '
                                                              'besoin de glucose en permanence.'},
                                                        {'k': 'book',
                                                         'src': 'p. 94, ex. 1 (7 à 12)',
                                                         'q': '7) Le foie stocke/déstocke-t-il le glucose ? 8) L’insuline est-elle hypo- ou hyperglycémiante ? 9) Le pancréas : rôle des îlots de '
                                                              'Langerhans ? 10) Effets du glucagon ? 11) Éléments nécessaires à la régulation ? 12) Effets d’une hyperglycémie chez un individu sain ?',
                                                         'a': '7) Oui : il stocke le glucose sous forme de glycogène (et de triglycérides) et le libère par glycogénolyse. 8) Hypoglycémiante. 9) '
                                                              'Partie exocrine digestive majoritaire et îlots de Langerhans qui captent les variations de glycémie et sécrètent insuline et glucagon. '
                                                              '10) Il favorise la glycogénolyse hépatique et s’oppose à l’insuline. 11) Des capteurs (cellules des îlots), des messagers hormonaux '
                                                              '(insuline, glucagon) et des effecteurs (foie, muscles, tissu adipeux). 12) Libération d’insuline par les cellules β, entrée du glucose '
                                                              'dans les cellules musculaires, hépatiques et adipeuses, stockage en glycogène et triglycérides.'},
                                                        {'k': 'extra',
                                                         'src': '',
                                                         'q': 'Chez un chien, l’ablation du pancréas provoque une hyperglycémie et une glycosurie ; la greffe d’un pancréas sous la peau (sans '
                                                              'connexion au tube digestif) les fait disparaître. Conclure.',
                                                         'a': 'Le pancréas est indispensable à la régulation de la glycémie ; il agit par voie sanguine (hormones), et non par son suc digestif : '
                                                              'c’est sa fonction endocrine (insuline) qui est en jeu.'},
                                                        {'k': 'extra',
                                                         'src': '',
                                                         'q': 'Pourquoi le glucose apparaît-il dans l’urine au-delà d’une glycémie d’environ 1,8 g/L ?',
                                                         'a': 'Le glucose filtré par le rein est normalement réabsorbé en totalité ; au-delà du seuil rénal (≈ 1,8 g/L) les transporteurs sont saturés '
                                                              ': le glucose non réabsorbé passe dans l’urine (glycosurie).'},
                                                        {'k': 'extra',
                                                         'src': '',
                                                         'q': 'Distinguer diabète de type 1 et diabète de type 2 (cause, âge d’apparition, traitement).',
                                                         'a': 'Type 1 : destruction auto-immune des cellules β, absence d’insuline, souvent chez le jeune ; traitement par injections d’insuline. Type '
                                                              '2 : résistance des cellules à l’insuline (souvent avec surpoids et sédentarité), chez l’adulte ; traitement par régime, activité '
                                                              'physique, médicaments, parfois insuline.'},
                                                        {'k': 'int',
                                                         'src': '',
                                                         'q': 'Un homme de 50 ans en surpoids a une glycémie à jeun de 1,4 g/L à deux reprises et se plaint d’une soif intense.\n'
                                                              '1) Quel diagnostic ? Justifier.\n'
                                                              '2) Pourquoi a-t-il soif ?\n'
                                                              '3) Proposer des conseils d’hygiène de vie.',
                                                         'a': '1) Un diabète (glycémie à jeun ≥ 1,26 g/L à deux reprises), probablement de type 2.\n'
                                                              '2) La glycosurie entraîne une perte d’eau importante dans l’urine (polyurie), d’où la soif.\n'
                                                              '3) Réduire les sucres rapides et les graisses, perdre du poids, pratiquer une activité physique régulière, suivre le traitement et '
                                                              'contrôler régulièrement sa glycémie.'}],
 'Chapitre III : Réponses immunitaires non spécifiques': [{'k': 'book',
                                                           'src': 'p. 129, ex. 1 (1 à 7)',
                                                           'q': '1) Combien de symptômes accompagnent une réaction inflammatoire ? 2) Les cellules de l’immunité sont ? 4) L’immunité innée repose sur '
                                                                'des mécanismes : héréditaires / non conservés / tardifs / spécifiques des bactéries ? 5) La phagocytose a lieu lors de l’immunité '
                                                                'innée, adaptative ou les deux ? 6) Le thymus contient ? 7) Un antigène est ?',
                                                           'a': '1) 4 : rougeur, chaleur, gonflement (œdème), douleur. 2) Les globules blancs (leucocytes). 4) Génétiquement héréditaires. 5) Lors des '
                                                                'deux. 6) Des lymphocytes T (LT CD4, CD8). 7) Une molécule étrangère qui provoque une réaction du système immunitaire.'},
                                                          {'k': 'book',
                                                           'src': 'p. 132, ex. 1 (8 à 13)',
                                                           'q': '8) Leucocytes sécréteurs d’anticorps ? 9) Un anticorps se lie à ? 10) Composition d’une molécule d’anticorps ? 11) Zones variables ? '
                                                                '12) Un LT8 se différencie en ? 13) L’immunité innée est assurée par ?',
                                                           'a': '8) Les plasmocytes. 9) À un antigène spécifique ; il neutralise les antigènes dans le milieu extracellulaire. 10) Deux chaînes '
                                                                'légères et deux chaînes lourdes (forme en Y). 11) Les chaînes H et L possèdent des zones variables (site de fixation de l’antigène) '
                                                                'et des zones constantes. 12) En lymphocyte T cytotoxique. 13) Les cellules phagocytaires, mobilisées très rapidement.'},
                                                          {'k': 'extra',
                                                           'src': '',
                                                           'q': 'Décrire les étapes de la phagocytose.',
                                                           'a': 'Adhésion du phagocyte au microbe, ingestion par émission de pseudopodes (vésicule de phagocytose), digestion par les enzymes des '
                                                                'lysosomes, rejet des déchets.'},
                                                          {'k': 'extra',
                                                           'src': '',
                                                           'q': 'Pourquoi une greffe de peau entre deux personnes non apparentées est-elle rejetée, alors qu’une autogreffe ne l’est pas ?',
                                                           'a': 'Les cellules portent des marqueurs du soi (CMH/HLA) propres à chaque individu ; ceux du donneur sont reconnus comme non-soi et '
                                                                'déclenchent une réaction immunitaire. L’autogreffe porte les mêmes marqueurs.'},
                                                          {'k': 'int',
                                                           'src': '',
                                                           'q': 'Un élève se blesse avec un clou rouillé. Quelques heures plus tard, la plaie est rouge, chaude, gonflée et douloureuse, puis du pus '
                                                                'apparaît.\n'
                                                                '1) Nommer et expliquer cette réaction.\n'
                                                                '2) Que contient le pus ?\n'
                                                                '3) Pourquoi le médecin vérifie-t-il qu’il est vacciné contre le tétanos ?',
                                                           'a': '1) Réaction inflammatoire : dilatation des vaisseaux (rougeur, chaleur), sortie de plasma (gonflement), excitation des terminaisons '
                                                                'nerveuses (douleur), afflux de phagocytes.\n'
                                                                '2) Des phagocytes morts, des microbes et des débris cellulaires.\n'
                                                                '3) La bactérie du tétanos peut entrer par une plaie souillée ; seule une immunité adaptative (vaccin, mémoire) protège efficacement '
                                                                'contre sa toxine.'}],
 'Chapitre IV : Les protides': [{'k': 'book',
                                 'src': 'p. 171, ex. 1 (1 à 8)',
                                 'q': '1) Les êtres vivants se caractérisent par ? 2) Proportion de carbone dans le vivant ? 3) Éléments chimiques principaux ? 4) Atome le plus abondant en masse '
                                      'dans une cellule ? 5) Molécules les plus abondantes ? 6) Une liaison peptidique unit ? 7) Deux sortes de substances constituant un organisme ? 8) Pourcentage '
                                      'd’eau du corps ?',
                                 'a': '1) Leur matière carbonée et leur richesse en eau. 2) Plus importante que dans le monde inerte. 3) C, H, O (et N). 4) L’oxygène. 5) L’eau. 6) Deux acides '
                                      'aminés. 7) Minérales et organiques. 8) Environ 60 à 65 %.'},
                                {'k': 'book',
                                 'src': 'p. 175, ex. 1 (10 à 14)',
                                 'q': '10) Le glucose est un ? 11) Le saccharose est un ? 12) La cellulose est un ? 13) Rôle des glucides ? 14) De quoi sont constitués les protides ?',
                                 'a': '10) Un ose (sucre simple). 11) Un dioside (glucose + fructose). 12) Un polyoside (sucre complexe). 13) Source d’énergie, rôle de structure (cellulose) et de '
                                      'réserve (amidon, glycogène). 14) D’acides aminés.'},
                                {'k': 'extra',
                                 'src': '',
                                 'q': 'Proposer des tests simples pour identifier dans un aliment : l’amidon, un sucre réducteur, les protéines et les lipides.',
                                 'a': 'Amidon : eau iodée (bleu-violet). Sucre réducteur : liqueur de Fehling à chaud (précipité rouge brique). Protéines : réaction du biuret (violet) ou '
                                      'xanthoprotéique (jaune). Lipides : tache translucide sur papier, ou Soudan III (rouge).'},
                                {'k': 'extra',
                                 'src': '',
                                 'q': 'Écrire la réaction de formation d’un dipeptide à partir de deux acides aminés R₁–CH(NH₂)–COOH et R₂–CH(NH₂)–COOH.',
                                 'a': 'R₁–CH(NH₂)–COOH + H₂N–CH(R₂)–COOH → R₁–CH(NH₂)–CO–NH–CH(R₂)–COOH + H₂O (liaison peptidique –CO–NH–).'},
                                {'k': 'int',
                                 'src': '',
                                 'q': 'Sur l’étiquette d’un biscuit on lit, pour 100 g : glucides 65 g (dont sucres 30 g), lipides 20 g, protéines 7 g, sel 0,5 g.\n'
                                      '1) Calculer l’énergie apportée par 100 g (4, 9 et 4 kcal/g).\n'
                                      '2) Ce biscuit est-il un aliment équilibré ? Justifier.',
                                 'a': '1) 65 × 4 + 20 × 9 + 7 × 4 = 260 + 180 + 28 = 468 kcal.\n'
                                      '2) Non : il est riche en sucres et en graisses et pauvre en protéines et en fibres ; c’est un aliment à consommer avec modération, en complément d’autres '
                                      'aliments.'}],
 'Chapitre V : Phénomènes thermiques de la contraction musculaire': [{'k': 'book',
                                                                      'src': 'p. 218',
                                                                      'q': 'Pasteur cultive de la levure dans du glucose avec de moins en moins de dioxygène : milieu riche en O₂ : traces d’éthanol, '
                                                                           'rendement 250 mg de levure/g de glucose ; milieu pauvre : peu d’éthanol, 40 ; sans O₂ : beaucoup d’éthanol, 5,7. Conclure.',
                                                                      'a': 'En présence d’O₂, la levure respire : dégradation complète du glucose, beaucoup d’énergie, forte multiplication. Sans O₂, '
                                                                           'elle fermente (glucose → éthanol + CO₂) : dégradation incomplète, peu d’énergie, faible croissance. La respiration est '
                                                                           'bien plus rentable (36-38 ATP contre 2 ATP par glucose).'},
                                                                     {'k': 'book',
                                                                      'src': 'p. 220',
                                                                      'q': 'On stimule un muscle : 1) non traité : le glycogène baisse (1,08 → 0,8 g/kg) et l’acide lactique augmente ; 2) glycolyse '
                                                                           'bloquée : la phosphocréatine baisse (15-17 → 3-4) ; 3) glycolyse et phosphocréatine bloquées : l’ATP s’annule. a) Source '
                                                                           'd’énergie dans chaque cas. b) Pourquoi l’ATP est-il la forme d’énergie directement utilisable ?',
                                                                      'a': 'a) 1) Glycolyse anaérobie (fermentation lactique) qui régénère l’ATP ; 2) phosphocréatine (PC + ADP → C + ATP) ; 3) seule '
                                                                           'la réserve d’ATP est consommée.\n'
                                                                           'b) Dans tous les cas la contraction consomme de l’ATP (son hydrolyse par la myosine fournit l’énergie) ; les autres voies '
                                                                           'ne servent qu’à le régénérer, sa quantité restant stable tant qu’elles fonctionnent.'},
                                                                     {'k': 'book',
                                                                      'src': 'p. 216',
                                                                      'q': 'a) Les fibres rapides ont un réticulum endoplasmique très développé. b) L’injection de Ca²⁺ dans l’hyaloplasme provoque la '
                                                                           'contraction. c) Le calcium radioactif est dans le réticulum des fibres relâchées, dans l’hyaloplasme des fibres '
                                                                           'contractées. Interpréter et préciser le rôle du calcium.',
                                                                      'a': 'Le réticulum stocke les ions Ca²⁺ ; lors de l’excitation il les libère dans l’hyaloplasme, ce qui déclenche la contraction '
                                                                           '; leur repompage (actif, avec ATP) provoque le relâchement. Plus le réticulum est développé, plus ces échanges sont '
                                                                           'rapides. Le Ca²⁺ démasque les sites de fixation de la myosine sur l’actine.'},
                                                                     {'k': 'book',
                                                                      'src': 'p. 218',
                                                                      'q': 'On cultive de la levure dans un liquide sucré, flacon A ouvert, flacon B fermé ; on compte les cellules. Quel flacon donne '
                                                                           'la plus forte multiplication ? Pourquoi ?',
                                                                      'a': 'Le flacon ouvert A (dioxygène disponible) : la levure respire et tire beaucoup plus d’énergie du glucose, elle se '
                                                                           'multiplie davantage. Dans B, l’O₂ s’épuise, la levure fermente et se multiplie peu.'},
                                                                     {'k': 'extra',
                                                                      'src': '',
                                                                      'q': 'Écrire les équations bilans de la respiration, de la fermentation alcoolique et de la fermentation lactique, avec le '
                                                                           'nombre d’ATP produits par molécule de glucose.',
                                                                      'a': 'Respiration : C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O (36 à 38 ATP). Fermentation alcoolique : C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂ (2 ATP). '
                                                                           'Fermentation lactique : C₆H₁₂O₆ → 2CH₃–CHOH–COOH (2 ATP).'},
                                                                     {'k': 'extra',
                                                                      'src': '',
                                                                      'q': 'Distinguer chaleur initiale et chaleur retardée lors de la contraction musculaire.',
                                                                      'a': 'La chaleur initiale est dégagée pendant la contraction (hydrolyse de l’ATP, réactions anaérobies rapides) ; la chaleur '
                                                                           'retardée apparaît après, pendant la récupération, et nécessite du dioxygène (respiration qui reconstitue les réserves).'},
                                                                     {'k': 'int',
                                                                      'src': '',
                                                                      'q': 'Un coureur de 100 m et un marathonien n’utilisent pas les mêmes voies de production d’ATP.\n'
                                                                           '1) Quelles voies dominent chez chacun ?\n'
                                                                           '2) Pourquoi le sprinteur est-il essoufflé après la course et pourquoi ses muscles peuvent-ils être douloureux ?',
                                                                      'a': '1) Sprint : réserves d’ATP, phosphocréatine et fermentation lactique (voies anaérobies rapides). Marathon : respiration '
                                                                           'aérobie (glucose et lipides).\n'
                                                                           '2) Il rembourse la « dette d’oxygène » (respiration qui élimine l’acide lactique et reconstitue les réserves) ; '
                                                                           'l’accumulation d’acide lactique contribue aux douleurs et à la fatigue.'}]}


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


_G("Cycles de développement", "p. 55-56, ex. 2", 56, (0.47, 0.32, 0.91, 0.43), "Quantité d’ADN par cellule en fonction du temps (colchicine ajoutée)")
for _e in SERIES[_key("Phénomènes thermiques")]:
    if "flacon A ouvert" in _e["q"]:
        _e["fig"] = {"page": 218, "rect": [0.51, 0.09, 0.91, 0.25], "caption": "Nombre de levures dans les flacons A (ouvert) et B (fermé)"}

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
_T = "Régulation de la glycémie"
_X(_T, "Un adulte a un volume sanguin de 5 L et une glycémie normale de 1 g/L.\n"
       "1) Quelle masse de glucose circule dans son sang ?\n"
       "2) Après un repas, 50 g de glucose passent dans le sang en une heure, mais la glycémie ne dépasse pas 1,4 g/L. Où est passé le glucose ?\n"
       "3) Quelle hormone intervient ? Par quelles cellules est-elle sécrétée ?",
   "1) 5 L × 1 g/L = 5 g de glucose.\n"
   "2) Si tout le glucose restait dans le sang, la glycémie dépasserait 10 g/L. Il a été prélevé par le foie et les muscles (stocké en glycogène : "
   "glycogénogenèse), par les tissus adipeux (transformé en lipides) et utilisé par les cellules.\n"
   "3) L’insuline, hormone hypoglycémiante, sécrétée par les cellules β des îlots de Langerhans du pancréas.")
_X(_T, "Chez un sportif, on mesure pendant 2 heures d’effort : glycémie : 1 g/L → 0,9 g/L ; insuline : en baisse ; glucagon : en hausse ; "
       "glycogène du foie : en forte baisse.\n"
       "1) Pourquoi la glycémie a-t-elle tendance à baisser ?\n2) Expliquer les variations des hormones.\n"
       "3) Expliquer la baisse du glycogène hépatique.",
   "1) Les muscles en activité consomment beaucoup de glucose pour produire l’ATP.\n"
   "2) La légère baisse de glycémie est détectée par les cellules des îlots de Langerhans : les cellules β sécrètent moins d’insuline, les cellules α "
   "sécrètent plus de glucagon (hormone hyperglycémiante).\n"
   "3) Le glucagon stimule la glycogénolyse dans le foie : le glycogène est hydrolysé en glucose, libéré dans le sang. La glycémie reste ainsi "
   "proche de la normale.")
_X(_T, "On ligature les canaux pancréatiques d’un chien : les acini dégénèrent mais les îlots de Langerhans restent intacts. Le chien a des "
       "troubles digestifs mais sa glycémie reste normale. Chez un autre chien, on détruit seulement les cellules β avec de l’alloxane.\n"
       "1) Que montre la première expérience ?\n2) Prévoir les résultats de la seconde. Justifier.",
   "1) Le pancréas a deux fonctions indépendantes : exocrine (acini → suc pancréatique déversé dans l’intestin, d’où les troubles digestifs) "
   "et endocrine (îlots → hormones dans le sang, qui maintiennent la glycémie).\n"
   "2) Sans cellules β, plus d’insuline : hyperglycémie permanente, glycosurie au-delà de 1,8 g/L, soif, amaigrissement : c’est un diabète "
   "(comparable au diabète de type 1) ; il se corrige par des injections d’insuline.")
_X(_T, "Un test d’hyperglycémie provoquée (ingestion de 75 g de glucose à jeun) donne les glycémies suivantes (g/L) :\n"
       "sujet A : 0 h : 0,9 ; 1 h : 1,4 ; 2 h : 1,0 ; sujet B : 0 h : 1,5 ; 1 h : 2,6 ; 2 h : 2,3.\n"
       "1) Comparer les deux courbes.\n2) Lequel est diabétique ? Justifier.\n3) Trouvera-t-on du glucose dans l’urine de B ? Pourquoi ?",
   "1) A : glycémie à jeun normale, hausse modérée puis retour à la normale en 2 h. B : glycémie à jeun élevée, forte hausse et retour très lent.\n"
   "2) B est diabétique : glycémie à jeun supérieure à 1,26 g/L et supérieure à 2 g/L deux heures après la charge en glucose ; la régulation "
   "par l’insuline est insuffisante.\n"
   "3) Oui : sa glycémie dépasse le seuil rénal (environ 1,8 g/L), le rein ne réabsorbe plus tout le glucose filtré : glycosurie.")
_T = "Réponses immunitaires non spécifiques"
_X(_T, "Après une écharde dans le doigt, la région devient rouge, chaude, gonflée et douloureuse.\n"
       "1) Nommer ce phénomène et ses quatre signes.\n2) Expliquer l’origine de chacun.\n3) Quel est l’intérêt de cette réaction ?",
   "1) La réaction inflammatoire : rougeur, chaleur, gonflement (œdème) et douleur.\n"
   "2) Les mastocytes libèrent des médiateurs chimiques (histamine…) : vasodilatation → afflux de sang (rougeur, chaleur) ; perméabilité accrue "
   "des capillaires → sortie de plasma (gonflement) ; les médiateurs et l’œdème stimulent les terminaisons nerveuses (douleur).\n"
   "3) Elle attire les phagocytes (granulocytes, monocytes) qui traversent la paroi des capillaires (diapédèse) et détruisent les microbes.")
_X(_T, "On place des bactéries avec des macrophages : a) à 37 °C, les bactéries sont englobées et digérées ; b) à 4 °C, elles se fixent sur la "
       "membrane mais ne sont pas englobées ; c) avec un produit qui bloque les lysosomes, elles sont englobées mais pas digérées.\n"
       "Identifier les étapes de la phagocytose mises en évidence et le rôle des lysosomes.",
   "Étapes : 1) adhésion (fixation de la bactérie sur la membrane, possible même à 4 °C) ; 2) ingestion (formation d’un phagosome par "
   "déformation de la membrane, qui demande de l’énergie, bloquée à 4 °C) ; 3) digestion (fusion des lysosomes avec le phagosome : leurs "
   "enzymes digèrent la bactérie, d’où l’absence de digestion en c) ; 4) rejet des déchets par exocytose.")
_X(_T, "Citer les barrières naturelles qui empêchent les microbes de pénétrer dans l’organisme et préciser comment chacune agit : peau, "
       "muqueuses respiratoires, larmes et salive, estomac.",
   "Peau : couche cornée imperméable, renouvelée, sueur acide et sébum. Muqueuses respiratoires : mucus qui piège les particules, cils qui "
   "les remontent vers le pharynx. Larmes et salive : lavage et lysozyme (enzyme qui détruit la paroi des bactéries). Estomac : acidité "
   "du suc gastrique (HCl) qui tue la plupart des microbes avalés. Ce sont des défenses non spécifiques.")
_X(_T, "On compte les leucocytes d’une personne saine : 7 000/mm³ dont 65 % de granulocytes neutrophiles. Lors d’une angine bactérienne : "
       "15 000/mm³ dont 80 % de neutrophiles.\n"
       "1) Calculer le nombre de neutrophiles par mm³ dans les deux cas.\n2) Interpréter.",
   "1) Sain : 7 000 × 0,65 = 4 550/mm³. Angine : 15 000 × 0,80 = 12 000/mm³.\n"
   "2) Le nombre de neutrophiles est multiplié par environ 2,6 : la moelle osseuse en produit davantage pour lutter contre l’infection ; "
   "ce sont des phagocytes qui interviennent rapidement dans la réponse non spécifique (réaction inflammatoire).")
_T = "Les protides"
_X(_T, "On hydrolyse complètement un tripeptide : on obtient de la glycine (Gly), de l’alanine (Ala) et de la valine (Val).\n"
       "1) Combien de liaisons peptidiques le tripeptide contient-il ? Combien de molécules d’eau faut-il pour l’hydrolyser ?\n"
       "2) Combien de tripeptides différents peut-on former avec ces trois acides aminés (chacun une seule fois) ? Les écrire.\n"
       "3) Comment mettre en évidence la présence de liaisons peptidiques ?",
   "1) 2 liaisons peptidiques ; 2 molécules d’eau.\n"
   "2) 3 × 2 × 1 = 6 : Gly-Ala-Val, Gly-Val-Ala, Ala-Gly-Val, Ala-Val-Gly, Val-Gly-Ala, Val-Ala-Gly.\n"
   "3) Par la réaction du biuret : en milieu basique (soude), le sulfate de cuivre donne une coloration violette en présence de liaisons "
   "peptidiques (au moins deux).")
_X(_T, "On réalise des tests sur quatre solutions : A : eau iodée → bleu-noir ; B : liqueur de Fehling à chaud → précipité rouge brique ; "
       "C : biuret → violet ; D : rouge Soudan → gouttelettes rouges, tache translucide sur papier.\n"
       "Identifier la catégorie de substance mise en évidence dans chaque solution et donner un exemple.",
   "A : amidon (polyoside) ; ex. : farine. B : sucre réducteur (ose ou diholoside réducteur) ; ex. : glucose, maltose. C : protéines "
   "(liaisons peptidiques) ; ex. : blanc d’œuf. D : lipides ; ex. : huile.")
_X(_T, "On fait agir de l’amylase sur de l’amidon à 37 °C, puis on teste toutes les 5 minutes : 0 min : eau iodée bleu-noir, Fehling négatif ; "
       "15 min : eau iodée brun-rouge, Fehling positif ; 30 min : eau iodée jaune (pas de coloration), Fehling positif.\n"
       "Interpréter ces résultats.",
   "L’amidon (polyoside, coloré en bleu-noir par l’eau iodée) est progressivement hydrolysé par l’amylase en molécules plus petites "
   "(dextrines, colorées en brun-rouge) puis en maltose, sucre réducteur (Fehling positif). À 30 min, il ne reste plus d’amidon : "
   "l’hydrolyse est complète.")
_X(_T, "Une matière vivante sèche de 100 g est incinérée : il reste 5 g de cendres. Un organisme frais contient 72 % d’eau.\n"
       "1) Que représentent les cendres ? Quels tests permettent d’y identifier des ions ?\n"
       "2) Pour 250 g de matière fraîche, calculer la masse d’eau et la masse de matière sèche.\n"
       "3) Que devient la matière organique lors de l’incinération ?",
   "1) Les cendres sont les sels minéraux. Tests : nitrate d’argent → précipité blanc noircissant à la lumière (ions chlorure) ; oxalate "
   "d’ammonium → précipité blanc (ions calcium) ; chlorure de baryum → précipité blanc (ions sulfate).\n"
   "2) Eau : 250 × 0,72 = 180 g ; matière sèche : 250 − 180 = 70 g.\n"
   "3) Elle brûle : son carbone et son hydrogène sont oxydés en CO₂ et en eau qui partent sous forme de gaz.")
