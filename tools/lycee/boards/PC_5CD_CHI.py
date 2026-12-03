# سبورة كاملة لكل درس من صفحات كتاب الكيمياء 5C/5D: الدرس كاملًا + رسوم في مكانها + تطبيقات بحلولها
BOARDS = {}

BOARDS["Chimie – Chapitre I : La mole et la quantité de matière"] = [
 {"h": "Situation de départ", "lines": ["Une goutte d’eau contient environ 10²¹ molécules. Comment le chimiste compte-t-il des entités aussi nombreuses ?"]},
 {"h": "I. Notion de mole", "lines": [
  "Les atomes, ions et molécules sont trop nombreux pour être comptés un par un : on les regroupe en « paquets ».",
  "Une mole est la quantité de matière d’un système contenant 6,02·10²³ entités identiques ; symbole : mol.",
  "Constante d’Avogadro : N_A = 6,02·10²³ mol⁻¹ ; nombre d’entités : N = n·N_A.",
  "Exemple : un échantillon de fer de 3,5 g contient 3,5/9,3·10⁻²³ ≈ 3,8·10²² atomes."]},
 {"h": "II. Masse molaire", "lines": [
  "Masse molaire atomique M : masse d’une mole d’atomes de l’élément (g·mol⁻¹) : H 1 ; C 12 ; N 14 ; O 16 ; Na 23 ; Cl 35,5 ; Fe 56.",
  "Masse molaire moléculaire : somme des masses molaires atomiques des atomes de la molécule.",
  "Exemple : urée CH₄N₂O : M = 12 + 4 + 28 + 16 = 60 g·mol⁻¹."],
  "fig": {"page": 11, "rect": [0.08, 0.27, 0.88, 0.53], "caption": "Masses molaires atomiques de quelques éléments"}},
 {"h": "III. Volume molaire (loi d’Avogadro-Ampère)", "lines": [
  "À même température et même pression, une mole de n’importe quel gaz occupe le même volume V_m.",
  "Conditions normales (0 °C ; 1,013·10⁵ Pa) : V_m = 22,4 L·mol⁻¹ ; conditions habituelles (20 °C) : V_m ≈ 24 L·mol⁻¹.",
  "Loi des gaz parfaits : P·V = n·R·T (P en Pa, V en m³, T en K, R = 8,31 S.I.)."]},
 {"h": "IV. Calcul de la quantité de matière", "lines": [
  "À partir d’une masse : n = m/M.",
  "À partir d’un volume de gaz : n = V/V_m.",
  "Pour un liquide : m = ρ·V ⇒ n = ρ·V/M."]},
 {"h": "V. Masse volumique et densité", "lines": [
  "Masse volumique : ρ = m/V (kg·m⁻³ ou g·mL⁻¹) ; eau : 1 000 kg·m⁻³ = 1 g·mL⁻¹.",
  "Densité d’un solide ou d’un liquide : d = ρ/ρ_eau (sans unité).",
  "Densité d’un gaz par rapport à l’air : d = ρ_gaz/ρ_air = M/29."],
  "fig": {"page": 15, "rect": [0.10, 0.36, 0.67, 0.53], "caption": "Densités de quelques liquides et solides"}},
 {"h": "À retenir", "lines": [
  "N = n·N_A ; n = m/M ; n = V/V_m ; PV = nRT.",
  "ρ = m/V ; d = ρ/ρ_eau ; gaz : d = M/29."]},
 {"h": "Application 1", "lines": [
  "Quelle quantité de matière correspond à 6,5 g de saccharose C₁₂H₂₂O₁₁ ? Quelle masse correspond à 33,3 mmol ?",
  "Solution : M = 12 × 12 + 22 + 11 × 16 = 342 g·mol⁻¹ ; n = 6,5/342 ≈ 1,9·10⁻² mol = 19 mmol ; m = 33,3·10⁻³ × 342 ≈ 11,4 g."]},
 {"h": "Application 2", "lines": [
  "Une bouteille de butane C₄H₁₀ contient 12 L de gaz (V_m = 24 L·mol⁻¹). Calculer n et la masse de gaz.",
  "Solution : n = 12/24 = 0,5 mol ; M = 58 g·mol⁻¹ ; m = 0,5 × 58 = 29 g."]},
 {"h": "Application 3", "lines": [
  "Un flacon contient 250 mL d’éthanol C₂H₆O (ρ = 0,780 g·mL⁻¹). Calculer la quantité d’éthanol et le nombre de molécules.",
  "Solution : m = 0,780 × 250 = 195 g ; M = 46 g·mol⁻¹ ; n = 195/46 ≈ 4,24 mol ; N = 4,24 × 6,02·10²³ ≈ 2,55·10²⁴ molécules."]},
]

BOARDS["Chimie – Chapitre I : La réaction chimique et l’avancement"] = [
 {"h": "Situation de départ", "lines": ["On met un ruban de magnésium dans de l’acide chlorhydrique : un gaz se dégage et le métal disparaît… parfois complètement, parfois non. Comment le prévoir ?"]},
 {"h": "I. Transformation et équation chimique", "lines": [
  "Réactifs : espèces consommées ; produits : espèces formées.",
  "L’équation chimique doit respecter la conservation des éléments et des charges : aA + bB → cC + dD (a, b, c, d : coefficients stœchiométriques)."]},
 {"h": "II. Avancement de la réaction", "lines": [
  "L’avancement x (mol) mesure le nombre de fois que la réaction s’est produite depuis l’état initial.",
  "n(A) = nᵢ(A) − a·x ; n(B) = nᵢ(B) − b·x ; n(C) = c·x ; n(D) = d·x.",
  "Donc x = (nᵢ(A) − n(A))/a = (nᵢ(B) − n(B))/b = n(C)/c = n(D)/d."]},
 {"h": "III. Tableau d’avancement", "lines": [
  "Il donne les quantités de matière à l’état initial (x = 0), en cours (x) et à l’état final (x_max)."],
  "fig": {"page": 19, "rect": [0.04, 0.05, 0.92, 0.25], "caption": "Tableau d’avancement d’une réaction aA + bB → cC + dD"}},
 {"h": "IV. Réactif limitant", "lines": [
  "Le réactif limitant est celui qui est entièrement consommé à la fin de la réaction.",
  "On calcule nᵢ(A)/a et nᵢ(B)/b : la plus petite valeur est x_max et désigne le réactif limitant.",
  "Mélange stœchiométrique : nᵢ(A)/a = nᵢ(B)/b : les deux réactifs sont épuisés en même temps."]},
 {"h": "V. Exemple : magnésium et acide chlorhydrique", "lines": [
  "Mg + 2H₃O⁺ → Mg²⁺ + H₂ + 2H₂O ; nᵢ(Mg) = 108·10⁻³/24 = 4,5 mmol ; nᵢ(H₃O⁺) = 0,5 × 10·10⁻³ = 5 mmol.",
  "4,5/1 > 5/2 = 2,5 ⇒ H₃O⁺ limitant, x_max = 2,5 mmol.",
  "État final : 2,5 mmol de H₂ ; 2,0 mmol de Mg restant ; 2,5 mmol de Mg²⁺ (accord avec le volume de H₂ mesuré : 60 mL)."],
  "fig": {"page": 22, "rect": [0.04, 0.13, 0.90, 0.34], "caption": "Tableau d’avancement de la réaction du magnésium"}},
 {"h": "À retenir", "lines": [
  "n(A) = nᵢ(A) − a x ; n(C) = c x.",
  "x_max = plus petite des valeurs nᵢ/coefficient ; elle désigne le réactif limitant."]},
 {"h": "Application 1", "lines": [
  "Équilibrer : C₂H₆O + O₂ → CO₂ + H₂O.",
  "Solution : C₂H₆O + 3 O₂ → 2 CO₂ + 3 H₂O."]},
 {"h": "Application 2", "lines": [
  "On brûle 5,43·10⁻² mol d’éthanol avec 8·10⁻² mol de O₂. Trouver le réactif limitant et l’état final.",
  "Solution : éthanol : 5,43·10⁻²/1 ; O₂ : 8·10⁻²/3 ≈ 2,67·10⁻² ⇒ O₂ limitant, x_max = 2,67·10⁻² mol. Il reste 2,77·10⁻² mol d’éthanol ; il se forme 5,33·10⁻² mol de CO₂ et 8·10⁻² mol de H₂O."]},
 {"h": "Application 3", "lines": [
  "On ajoute 0,127 g de cuivre à 20 mL de nitrate d’argent à 0,15 mol·L⁻¹ : Cu + 2Ag⁺ → Cu²⁺ + 2Ag. Trouver le réactif limitant et la masse d’argent formée (Cu = 63,5 ; Ag = 108).",
  "Solution : nᵢ(Cu) = 0,127/63,5 = 2·10⁻³ mol ; nᵢ(Ag⁺) = 3·10⁻³ mol ⇒ 3·10⁻³/2 = 1,5·10⁻³ < 2·10⁻³ : Ag⁺ limitant, x_max = 1,5·10⁻³ mol ; n(Ag) = 3·10⁻³ mol ⇒ m ≈ 0,324 g."]},
]

BOARDS["Chimie – Chapitre II : De l’atome à l’élément chimique"] = [
 {"h": "Situation de départ", "lines": ["Tout ce qui nous entoure est fait d’atomes. De quoi un atome est-il lui-même constitué ?"]},
 {"h": "I. Structure de l’atome", "lines": [
  "L’atome est électriquement neutre ; il comprend un noyau et des électrons qui gravitent autour.",
  "Noyau : nucléons = protons (charge e = 1,6·10⁻¹⁹ C ; m_p = 1,67·10⁻²⁷ kg) et neutrons (charge nulle ; m_n ≈ m_p).",
  "Électrons : charge −e ; m_e = 9,1·10⁻³¹ kg (environ 1 835 fois plus légers qu’un proton).",
  "Nombre de protons = nombre d’électrons (atome neutre)."],
  "fig": {"page": 32, "rect": [0.13, 0.15, 0.75, 0.305], "caption": "Noyau et nuage électronique de l’atome d’hydrogène"}},
 {"h": "II. Représentation symbolique d’un noyau", "lines": [
  "ᴬ_Z X : Z numéro atomique (nombre de protons) ; A nombre de masse (nombre de nucléons) ; N = A − Z neutrons.",
  "Exemple : ¹⁹₉F : 9 protons, 10 neutrons, 9 électrons."]},
 {"h": "III. Masse et dimensions de l’atome", "lines": [
  "m_atome ≈ A·m_nucléon (la masse des électrons est négligeable) ; ²³₁₁Na : m ≈ 23 × 1,67·10⁻²⁷ ≈ 3,84·10⁻²⁶ kg.",
  "Rayon du noyau ≈ 10⁻¹⁵ m ; rayon de l’atome ≈ 10⁻¹⁰ m : l’atome est 100 000 fois plus grand que son noyau : structure lacunaire."],
  "fig": {"page": 33, "rect": [0.12, 0.60, 0.88, 0.80], "caption": "Dimensions comparées du noyau et de l’atome"}},
 {"h": "IV. Élément chimique et isotopes", "lines": [
  "Élément chimique : ensemble des entités ayant le même nombre Z de protons (C, O, S, Fe, Cu, Cl, F…).",
  "Isotopes : atomes de même Z mais de nombres de masse A différents (⁶³Cu et ⁶⁵Cu ; ¹²C, ¹⁴C).",
  "Masse molaire d’un élément : moyenne pondérée de ses isotopes : Cu : M = (63 × 69,2 + 65 × 30,8)/100 ≈ 63,6 g·mol⁻¹."]},
 {"h": "V. Répartition des électrons", "lines": [
  "Couches K, L, M, N… (n = 1, 2, 3, 4…) ; une couche contient au plus 2n² électrons : K : 2 ; L : 8 ; M : 18.",
  "Pour Z ≤ 18 on remplit K, puis L, puis M (une couche ne commence que si la précédente est saturée).",
  "Formule électronique : C (Z = 6) : (K)²(L)⁴ ; S (Z = 16) : (K)²(L)⁸(M)⁶.",
  "Couche externe : électrons périphériques ou de valence."]},
 {"h": "VI. Représentation de Lewis et valence", "lines": [
  "On représente les électrons de la couche externe : électron célibataire par un point, doublet par un tiret.",
  "Valence : nombre d’électrons célibataires : H 1 ; C 4 ; N 3 ; O 2 ; Cl 1."],
  "fig": {"page": 37, "rect": [0.07, 0.38, 0.86, 0.62], "caption": "Représentation de Lewis des atomes"}},
 {"h": "À retenir", "lines": [
  "ᴬ_Z X : Z protons, A − Z neutrons, Z électrons.",
  "Isotopes : même Z, A différent.",
  "Couche n : au plus 2n² électrons ; valence = électrons célibataires."]},
 {"h": "Application 1", "lines": [
  "Donner la composition de ³⁵₁₇Cl et sa formule électronique.",
  "Solution : 17 protons, 18 neutrons, 17 électrons ; (K)²(L)⁸(M)⁷."]},
 {"h": "Application 2", "lines": [
  "Un noyau porte la charge 3,2·10⁻¹⁹ C et contient 2 neutrons. Trouver Z, A et la formule électronique.",
  "Solution : Z = 3,2·10⁻¹⁹/1,6·10⁻¹⁹ = 2 ; A = 2 + 2 = 4 : ⁴₂He ; (K)²."]},
 {"h": "Application 3", "lines": [
  "Calculer la masse approchée d’un atome de ²⁷₁₃Al et le nombre d’atomes dans 2,7 g d’aluminium.",
  "Solution : m ≈ 27 × 1,67·10⁻²⁷ ≈ 4,5·10⁻²⁶ kg ; N = 2,7·10⁻³/4,5·10⁻²⁶ ≈ 6·10²² atomes."]},
]

BOARDS["Chimie – Chapitre II : La classification périodique des éléments"] = [
 {"h": "Situation de départ", "lines": ["Le sodium et le potassium réagissent tous deux violemment avec l’eau. Pourquoi ces éléments se ressemblent-ils ?"]},
 {"h": "I. Historique", "lines": [
  "Mendeleïev (1869) a classé les éléments selon leurs propriétés chimiques.",
  "Aujourd’hui la classification repose sur la structure électronique des atomes."]},
 {"h": "II. Principe de la classification", "lines": [
  "Éléments rangés par numéro atomique Z croissant.",
  "Une ligne (période) correspond au remplissage d’une couche électronique : 1ʳᵉ période : couche K ; 2ᵉ : couche L ; 3ᵉ : couche M.",
  "Une colonne (groupe) rassemble les éléments ayant le même nombre d’électrons sur la couche externe.",
  "Le numéro de la période indique le nombre de couches ; le numéro de la colonne, le nombre d’électrons de valence."],
  "fig": {"page": 38, "rect": [0.07, 0.31, 0.95, 0.48], "caption": "Classification simplifiée des 20 premiers éléments"}},
 {"h": "III. Propriétés des familles", "lines": [
  "Les éléments d’une même colonne ont des propriétés chimiques voisines.",
  "Colonne 1 (sauf H) : alcalins (Li, Na, K) : un électron périphérique.",
  "Colonne 2 : alcalino-terreux (Be, Mg, Ca).",
  "Colonne 7 : halogènes (F, Cl, Br, I) : 7 électrons externes.",
  "Colonne 8 : gaz rares (He, Ne, Ar) : couche externe saturée (duet ou octet) : chimiquement inertes."]},
 {"h": "À retenir", "lines": [
  "Période = nombre de couches ; colonne = électrons de valence.",
  "Même colonne ⇒ propriétés voisines (alcalins, halogènes, gaz rares)."]},
 {"h": "Application 1", "lines": [
  "Le chlore est à la 3ᵉ ligne et la 7ᵉ colonne ; il possède 20 neutrons. Donner sa formule électronique, Z, A et son symbole complet.",
  "Solution : (K)²(L)⁸(M)⁷ ; Z = 17 ; A = 17 + 20 = 37 : ³⁷₁₇Cl."]},
 {"h": "Application 2", "lines": [
  "Situer dans le tableau l’élément de formule électronique (K)²(L)⁸(M)².",
  "Solution : 3 couches ⇒ 3ᵉ période ; 2 électrons externes ⇒ 2ᵉ colonne : Z = 12, c’est le magnésium (alcalino-terreux)."]},
 {"h": "Application 3", "lines": [
  "Pourquoi le néon (Z = 10) ne réagit-il pratiquement pas, alors que le fluor (Z = 9) est très réactif ?",
  "Solution : néon (K)²(L)⁸ : couche externe saturée (octet) ⇒ inerte ; fluor (K)²(L)⁷ : il lui manque un électron, il tend à le capter pour donner F⁻."]},
]

BOARDS["Chimie – Chapitre III : Molécules et ions"] = [
 {"h": "Situation de départ", "lines": ["Les atomes de gaz rares restent seuls, alors que deux atomes de chlore s’unissent pour former Cl₂. Pourquoi les atomes se lient-ils ?"]},
 {"h": "I. Règles du duet et de l’octet", "lines": [
  "Les gaz rares sont stables : leur couche externe est saturée.",
  "Règle du duet : les éléments de Z ≤ 4 évoluent pour avoir la structure de l’hélium (K)².",
  "Règle de l’octet : les autres évoluent pour avoir 8 électrons sur la couche externe.",
  "Pour cela, un atome peut s’associer à d’autres (molécule) ou gagner/perdre des électrons (ion)."]},
 {"h": "II. Liaison covalente et molécule", "lines": [
  "Molécule : assemblage électriquement neutre d’atomes liés (H₂O, CO₂, C₁₂H₂₂O₁₁).",
  "Liaison covalente : mise en commun d’un doublet d’électrons entre deux atomes, chacun apportant un électron.",
  "Nombre de liaisons d’un atome = nombre d’électrons qui lui manquent pour la règle du duet ou de l’octet : H 1 ; O 2 ; N 3 ; C 4 ; Cl 1.",
  "Liaison simple, double (O=C=O) ou triple (N≡N, H−C≡C−H).",
  "Liaison symétrique entre atomes identiques (Cl−Cl) ; dissymétrique entre atomes différents (H−Cl, polarisée)."],
  "fig": {"page": 50, "rect": [0.03, 0.07, 0.98, 0.42], "caption": "Partage d’électrons dans les molécules Cl₂ et CO₂"}},
 {"h": "III. Représentation de Lewis d’une molécule", "lines": [
  "1) Compter les électrons de valence de tous les atomes : N. 2) Nombre de doublets : n = N/2.",
  "3) Placer les doublets liants entre atomes, puis les doublets non liants pour respecter duet/octet.",
  "Exemple HCl : N = 1 + 7 = 8 ⇒ 4 doublets : 1 liant H−Cl et 3 non liants sur Cl.",
  "Formule développée (toutes les liaisons) ; semi-développée (sans les liaisons C−H) : C₂H₆O : CH₃−CH₂−OH ou CH₃−O−CH₃ (isomères)."]},
 {"h": "IV. Les ions", "lines": [
  "Ion monoatomique : atome qui a gagné ou perdu des électrons pour obtenir la structure du gaz rare le plus proche.",
  "Na (K)²(L)⁸(M)¹ perd 1 e⁻ ⇒ Na⁺ ; Al perd 3 e⁻ ⇒ Al³⁺ ; Cl gagne 1 e⁻ ⇒ Cl⁻ ; O gagne 2 e⁻ ⇒ O²⁻.",
  "Ions polyatomiques : NH₄⁺, H₃O⁺, NO₃⁻, SO₄²⁻, OH⁻.",
  "Liaison ionique : attraction électrostatique entre ions de signes contraires (Na⁺Cl⁻ dans le sel)."]},
 {"h": "À retenir", "lines": [
  "Duet (Z ≤ 4) ; octet (les autres).",
  "Covalence : mise en commun de doublets ; Lewis : doublets liants et non liants.",
  "Ions : gain ou perte d’électrons ; liaison ionique entre ions opposés."]},
 {"h": "Application 1", "lines": [
  "Donner la représentation de Lewis de H₂O et de NH₃.",
  "Solution : H₂O : N = 8, 4 doublets : H−O−H avec 2 doublets non liants sur O ; NH₃ : N = 8, 4 doublets : 3 liaisons N−H et 1 doublet non liant sur N."]},
 {"h": "Application 2", "lines": [
  "Quels ions donnent Mg (Z = 12), F (Z = 9) et S (Z = 16) ? Écrire la formule du fluorure de magnésium.",
  "Solution : Mg²⁺ ; F⁻ ; S²⁻ ; fluorure de magnésium : MgF₂ (neutralité : 1 Mg²⁺ pour 2 F⁻)."]},
 {"h": "Application 3", "lines": [
  "Écrire la formule développée de l’acétylène C₂H₂ et du dioxyde de carbone. Quelles liaisons y trouve-t-on ?",
  "Solution : H−C≡C−H : liaisons simples C−H et triple C≡C ; O=C=O : deux liaisons doubles."]},
]

BOARDS["Chimie – Chapitre IV : Les ions en solution"] = [
 {"h": "Situation de départ", "lines": ["L’eau distillée ne conduit presque pas le courant, mais l’eau salée le conduit bien. Que contient l’eau salée ?"]},
 {"h": "I. Solutions aqueuses ioniques", "lines": [
  "Expérience : avec de l’eau distillée, la lampe ne s’allume pas ; après ajout de chlorure de sodium, elle brille : la solution contient des ions.",
  "Solution ionique : contient des cations et des anions dispersés dans l’eau ; elle est électriquement neutre.",
  "Dissolution : NaCl(s) → Na⁺(aq) + Cl⁻(aq) ; CuSO₄(s) → Cu²⁺(aq) + SO₄²⁻(aq)."],
  "fig": {"page": 64, "rect": [0.10, 0.48, 0.64, 0.62], "caption": "Test de conduction d’une solution"}},
 {"h": "II. Concentrations", "lines": [
  "Concentration massique : C_m = m/V (g·L⁻¹).",
  "Concentration molaire : C = n/V (mol·L⁻¹) ; [X] : concentration effective d’un ion.",
  "Relation : C_m = C·M.",
  "Exemple : CaCl₂ → Ca²⁺ + 2Cl⁻ : [Ca²⁺] = C ; [Cl⁻] = 2C."]},
 {"h": "III. Solubilité et électrolytes", "lines": [
  "Solubilité : concentration massique maximale de soluté dissous ; au-delà la solution est saturée (NaCl : 360 g·L⁻¹ à 20 °C).",
  "Électrolyte : corps qui, dissous dans l’eau, conduit le courant ; fort s’il s’ionise totalement, faible si l’ionisation est partielle."]},
 {"h": "IV. Tests d’identification des ions", "lines": [
  "Cu²⁺ + soude : précipité bleu Cu(OH)₂ ; Fe²⁺ : précipité vert Fe(OH)₂ ; Fe³⁺ : précipité rouille Fe(OH)₃.",
  "Zn²⁺ + soude : précipité blanc Zn(OH)₂.",
  "Cl⁻ + nitrate d’argent : précipité blanc AgCl qui noircit à la lumière.",
  "Ca²⁺ + oxalate d’ammonium : précipité blanc CaC₂O₄.",
  "SO₄²⁻ + chlorure de baryum : précipité blanc BaSO₄."],
  "fig": {"page": 67, "rect": [0.13, 0.67, 0.53, 0.80], "caption": "Précipité bleu d’hydroxyde de cuivre"}},
 {"h": "V. Électrolyse de la solution de chlorure de sodium", "lines": [
  "Tube en U, électrodes de graphite, indigo côté anode et phénolphtaléine côté cathode.",
  "Anode (+) : l’indigo se décolore, odeur d’eau de Javel : 2Cl⁻ → Cl₂ + 2e⁻ (oxydation).",
  "Cathode (−) : dégagement de H₂, la phénolphtaléine rosit : 2H₂O + 2e⁻ → H₂ + 2OH⁻ (réduction).",
  "Bilan : 2Cl⁻ + 2H₂O → Cl₂ + H₂ + 2OH⁻.",
  "Les anions vont vers l’anode, les cations vers la cathode."],
  "fig": {"page": 70, "rect": [0.61, 0.53, 0.86, 0.86], "caption": "Électrolyse d’une solution de chlorure de sodium"}},
 {"h": "À retenir", "lines": [
  "C = n/V ; C_m = m/V = C·M.",
  "Tests : soude (Cu²⁺ bleu, Fe²⁺ vert, Fe³⁺ rouille), AgNO₃ (Cl⁻), BaCl₂ (SO₄²⁻).",
  "Électrolyse : oxydation à l’anode, réduction à la cathode."]},
 {"h": "Application 1", "lines": [
  "On dissout 1,11 g de CaCl₂ (M = 111 g·mol⁻¹) dans 100 mL d’eau. Calculer C, [Ca²⁺] et [Cl⁻].",
  "Solution : n = 0,01 mol ; C = 0,01/0,1 = 0,1 mol·L⁻¹ ; [Ca²⁺] = 0,1 mol·L⁻¹ ; [Cl⁻] = 0,2 mol·L⁻¹."]},
 {"h": "Application 2", "lines": [
  "Un sachet contient 27 g de glucose C₆H₁₂O₆ (M = 180 g·mol⁻¹) dissous dans 250 mL. Calculer C_m et C.",
  "Solution : C_m = 27/0,25 = 108 g·L⁻¹ ; C = 108/180 = 0,6 mol·L⁻¹."]},
 {"h": "Application 3", "lines": [
  "On ajoute de la soude à une solution de chlorure de fer III. Qu’observe-t-on ? Écrire l’équation de précipitation.",
  "Solution : un précipité rouille d’hydroxyde de fer III : Fe³⁺ + 3OH⁻ → Fe(OH)₃."]},
]

BOARDS["Chimie – Chapitre V : L’eau, le pH et les solutions acides"] = [
 {"h": "Situation de départ", "lines": ["Le jus de citron et le vinaigre ont un goût acide. Comment mesurer l’acidité d’une solution ?"]},
 {"h": "I. L’eau pure", "lines": [
  "L’eau pure conduit très faiblement le courant : elle contient quelques ions.",
  "Autoprotolyse : 2H₂O ⇄ H₃O⁺ + OH⁻ (équilibre).",
  "Produit ionique : Ke = [H₃O⁺]·[OH⁻] = 10⁻¹⁴ à 25 °C ; dans l’eau pure [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹."],
  "fig": {"page": 81, "rect": [0.54, 0.50, 0.92, 0.70], "caption": "L’eau distillée conduit très faiblement le courant"}},
 {"h": "II. Le pH", "lines": [
  "pH = −log[H₃O⁺] ⇔ [H₃O⁺] = 10⁻ᵖᴴ (pour pH < 7 en solution acide).",
  "Mesure : papier indicateur de pH ou pH-mètre (plus précis).",
  "À 25 °C : acide pH < 7 ; neutre pH = 7 ; basique pH > 7."],
  "fig": {"page": 83, "rect": [0.06, 0.10, 0.75, 0.28], "caption": "Mesure du pH avec un pH-mètre"}},
 {"h": "III. L’acide chlorhydrique", "lines": [
  "Dissolution du chlorure d’hydrogène : HCl + H₂O → H₃O⁺ + Cl⁻ (réaction totale).",
  "Préparation à partir d’un volume de gaz : n = V/V_m ⇒ C = n/V_solution.",
  "Acide (Brønsted) : espèce capable de céder un ou plusieurs protons H⁺."]},
 {"h": "IV. Dilution", "lines": [
  "Diluer : ajouter du solvant sans changer la quantité de soluté.",
  "Conservation de la matière : C_m·V_m = C_f·V_f ⇒ V_m = C_f·V_f/C_m.",
  "Mode opératoire : prélever V_m à la pipette jaugée, le verser dans une fiole jaugée, compléter avec de l’eau distillée jusqu’au trait de jauge, agiter."],
  "fig": {"page": 84, "rect": [0.29, 0.40, 0.90, 0.60], "caption": "Préparation d’une solution par dilution"}},
 {"h": "À retenir", "lines": [
  "Ke = [H₃O⁺][OH⁻] = 10⁻¹⁴ ; pH = −log[H₃O⁺].",
  "HCl + H₂O → H₃O⁺ + Cl⁻ (totale).",
  "Dilution : C_m V_m = C_f V_f."]},
 {"h": "Application 1", "lines": [
  "On dissout 0,24 L de HCl gazeux (V_m = 24 L·mol⁻¹) dans 1 L d’eau. Calculer C et le pH.",
  "Solution : n = 0,24/24 = 10⁻² mol ; C = 10⁻² mol·L⁻¹ ; [H₃O⁺] = 10⁻² ⇒ pH = 2."]},
 {"h": "Application 2", "lines": [
  "Une solution a pH = 3. Calculer [H₃O⁺] et [OH⁻].",
  "Solution : [H₃O⁺] = 10⁻³ mol·L⁻¹ ; [OH⁻] = 10⁻¹⁴/10⁻³ = 10⁻¹¹ mol·L⁻¹."]},
 {"h": "Application 3", "lines": [
  "Quel volume d’une solution d’acide à 1 mol·L⁻¹ faut-il prélever pour préparer 2 L à 10⁻² mol·L⁻¹ ?",
  "Solution : V_m = C_f V_f/C_m = 10⁻² × 2/1 = 2·10⁻² L = 20 mL."]},
]

BOARDS["Chimie – Chapitre V : Solutions basiques, indicateurs et neutralisation"] = [
 {"h": "Situation de départ", "lines": ["Pour soulager une brûlure d’estomac (trop d’acide), on prend un médicament basique. Que se passe-t-il entre l’acide et la base ?"]},
 {"h": "I. La soude (hydroxyde de sodium)", "lines": [
  "Solide blanc très soluble : NaOH(s) → Na⁺(aq) + OH⁻(aq).",
  "[OH⁻] = [Na⁺] = C ; [H₃O⁺] = Ke/C ⇒ pH = 14 + log C (pH > 7).",
  "Base : espèce capable de capter un ou plusieurs protons H⁺.",
  "Préparation : peser m = C·V·M de NaOH, dissoudre dans une fiole jaugée et compléter."],
  "fig": {"page": 87, "rect": [0.37, 0.32, 0.98, 0.585], "caption": "Préparation d’une solution d’hydroxyde de sodium par dissolution (étapes 1 à 5)"}},
 {"h": "II. Domaines de pH", "lines": [
  "Le pH varie usuellement de 0 à 14 ; à 25 °C : pH < 7 acide ; pH = 7 neutre ; pH > 7 basique."],
  "fig": {"page": 88, "rect": [0.25, 0.53, 0.77, 0.69], "caption": "Échelle de pH : domaines acide et basique"}},
 {"h": "III. Indicateurs colorés", "lines": [
  "Substances dont la couleur dépend du pH ; chacun a une zone de virage.",
  "Hélianthine : rouge / jaune (3,1 – 4,4).",
  "Bleu de bromothymol (BBT) : jaune (pH < 6), vert (6 – 7,6), bleu (pH > 7,6).",
  "Phénolphtaléine : incolore / rose (8 – 10)."]},
 {"h": "IV. Neutralisation de HCl par NaOH", "lines": [
  "Réaction : H₃O⁺ + OH⁻ → 2H₂O (rapide, totale, exothermique) ; Na⁺ et Cl⁻ sont spectateurs.",
  "nₐ > n_b : solution finale acide ; nₐ = n_b : neutre (pH = 7), c’est l’équivalence ; nₐ < n_b : basique.",
  "À l’équivalence : Cₐ·Vₐ = C_b·V_b ; dosage : on verse la base à la burette avec du BBT jusqu’au virage vert."]},
 {"h": "À retenir", "lines": [
  "Soude : pH = 14 + log C.",
  "Indicateurs : hélianthine, BBT, phénolphtaléine.",
  "H₃O⁺ + OH⁻ → 2H₂O ; équivalence : Cₐ Vₐ = C_b V_b."]},
 {"h": "Application 1", "lines": [
  "Une solution de soude a pH = 11 à 25 °C. Calculer sa concentration.",
  "Solution : [H₃O⁺] = 10⁻¹¹ ⇒ [OH⁻] = 10⁻¹⁴/10⁻¹¹ = 10⁻³ mol·L⁻¹ = C_b."]},
 {"h": "Application 2", "lines": [
  "Quelle masse de NaOH (M = 40 g·mol⁻¹) faut-il pour préparer 200 mL de solution à 0,1 mol·L⁻¹ ?",
  "Solution : m = C·V·M = 0,1 × 0,2 × 40 = 0,8 g."]},
 {"h": "Application 3", "lines": [
  "On dose 20 mL de HCl par la soude à 0,04 mol·L⁻¹ ; le BBT vire au vert pour 50 mL versés. Calculer Cₐ.",
  "Solution : Cₐ = C_b·V_b/Vₐ = 0,04 × 50/20 = 0,1 mol·L⁻¹."]},
]
