# Série d'exercices de fin de chapitre — Chimie 7C/7D.
# k = "book" : exercice du manuel (src = page et numéro) ; "extra" : exercice du même type ; "int" : situation d'intégration.
SERIES = {}

SERIES["Chimie – Chapitre I : Les alcools — oxydation et déshydratation"] = [
 {"k": "book", "src": "p. 35, ex. 2", "q": "Une substance contient en masse 60 % de C, 26,7 % de O et 13,3 % de H ; la densité de sa vapeur par rapport à l’air est 2,07. Elle décolore le permanganate acide en donnant un produit qui précipite avec la DNPH mais pas avec la liqueur de Fehling. Identifier la substance et le produit.",
  "a": "M = 29 × 2,07 ≈ 60 g/mol ; x = 0,60 × 60/12 = 3, y = 0,133 × 60 = 8, z = 0,267 × 60/16 = 1 : C₃H₈O. Le produit d’oxydation est une cétone (DNPH +, Fehling −) : l’alcool est secondaire, c’est le propan-2-ol CH₃–CHOH–CH₃, oxydé en propanone CH₃–CO–CH₃."},
 {"k": "book", "src": "p. 35, ex. 3", "q": "Deux alcools A₁ et A₂ de même formule brute se déshydratent en C₃H₆. 6 g du mélange sont oxydés par un oxydant en excès ; la masse totale des produits obtenus est 6,2 g. 1) Alcène, A₁ et A₂. 2) Produits d’oxydation. 3) Composition molaire du mélange.",
  "a": "1) Propène CH₂=CH–CH₃ ; A₁ = propan-1-ol, A₂ = propan-2-ol (C₃H₈O, M = 60 g/mol).\n2) Propan-1-ol → propanal → acide propanoïque (le BBT jaunit) ; propan-2-ol → propanone (DNPH +, Fehling −).\n3) n total = 0,1 mol ; 74x + 58(0,1 − x) = 6,2 ⇒ x = 0,025 mol : 25 % de propan-1-ol et 75 % de propan-2-ol."},
 {"k": "book", "src": "p. 36, ex. 4", "q": "Un alcool a pour masse molaire 74 g/mol. Son oxydation ménagée donne un produit qui réagit avec la 2,4-DNPH mais ne change pas l’aspect de la liqueur de Fehling. 1) Formule brute et alcools possibles. 2) Conclure sur la classe et le nom de l’alcool.",
  "a": "1) CₙH₂ₙ₊₂O : 14n + 18 = 74 ⇒ n = 4, C₄H₁₀O : butan-1-ol, butan-2-ol, 2-méthylpropan-1-ol, 2-méthylpropan-2-ol.\n2) DNPH positif (précipité jaune-orangé) : aldéhyde ou cétone ; Fehling négatif : c’est une cétone. L’alcool est secondaire : butan-2-ol (produit : butanone). On peut confirmer avec le réactif de Schiff (reste incolore)."},
 {"k": "book", "src": "p. 36, ex. 5", "q": "A : CH₃–CHOH–CH₂–CH₃. 1) Nom et classe. 2) Réaction avec l’acide éthanoïque : équation, caractéristiques, nom du produit. 3) Carbone asymétrique. 4) Produit d’oxydation ménagée.",
  "a": "1) Butan-2-ol, alcool secondaire.\n2) CH₃COOH + C₄H₉OH ⇌ CH₃COO–CH(CH₃)–C₂H₅ + H₂O : estérification lente, limitée, athermique ; éthanoate de 1-méthylpropyle.\n3) Le carbone 2 (lié à H, OH, CH₃ et C₂H₅) : deux énantiomères images l’un de l’autre dans un miroir.\n4) Butanone CH₃–CO–CH₂–CH₃."},
 {"k": "book", "src": "p. 37, ex. 8", "q": "Un alcool A réagit avec un excès de sodium ; le sel obtenu contient 23,96 % de sodium. 1) Équation (formules générales). 2) Formule brute de A. 3) A est optiquement actif : nom.",
  "a": "1) 2R–OH + 2Na → 2R–ONa + H₂.\n2) M(RONa) = 23/0,2396 ≈ 96 g/mol ⇒ M(R) = 96 − 39 = 57 : C₄H₉ ; A = C₄H₁₀O.\n3) Le seul alcool C₄H₁₀O chiral est le butan-2-ol."},
 {"k": "extra", "src": "", "q": "Écrire l’équation de la déshydratation intramoléculaire de l’éthanol (vers 170 °C, H₂SO₄) et celle de la déshydratation intermoléculaire (vers 140 °C).",
  "a": "CH₃–CH₂OH → CH₂=CH₂ + H₂O (éthylène) ; 2CH₃–CH₂OH → CH₃–CH₂–O–CH₂–CH₃ + H₂O (éthoxyéthane)."},
 {"k": "int", "src": "", "q": "Un contrôle d’alcoolémie : l’éthanol de l’haleine est oxydé par le dichromate (orange) en acide éthanoïque, et le dichromate devient Cr³⁺ (vert).\n1) Écrire les demi-équations et l’équation bilan (couples Cr₂O₇²⁻/Cr³⁺ et CH₃COOH/C₂H₅OH).\n2) Pourquoi la couleur du test indique-t-elle la présence d’alcool ?",
  "a": "1) Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O ; C₂H₅OH + H₂O → CH₃COOH + 4H⁺ + 4e⁻. Bilan : 2Cr₂O₇²⁻ + 3C₂H₅OH + 16H⁺ → 4Cr³⁺ + 3CH₃COOH + 11H₂O.\n2) Plus il y a d’éthanol, plus de dichromate orange est transformé en ions Cr³⁺ verts."},
]

SERIES["Chimie – Chapitre II : Estérification, hydrolyse et saponification"] = [
 {"k": "book", "src": "p. 51, ex. 1", "q": "On porte à 100 °C 7,2 g d’eau et 40,8 g d’ester CH₃–COO–CH(CH₃)–CH₃ (Correction : le manuel l’appelle « éthanoate de méthyle » ; c’est l’éthanoate de 1-méthyléthyle). 1) Quantités initiales. 2) Équation et produits. 3) À l’équilibre il reste 24,48 g d’ester : composition, constante K, rendement. 4) Effet d’un ajout d’eau.",
  "a": "1) M(ester) = 102 g/mol : 0,40 mol ; eau 0,40 mol.\n2) CH₃COOCH(CH₃)₂ + H₂O ⇌ CH₃COOH + (CH₃)₂CHOH : acide éthanoïque et propan-2-ol (hydrolyse). La température accélère la réaction mais ne déplace pas l’équilibre (réaction athermique).\n3) Ester restant 0,24 mol : 0,24 mol d’eau, 0,16 mol d’acide et 0,16 mol d’alcool. K = 0,16²/0,24² ≈ 0,44 ; rendement de l’hydrolyse 40 %.\n4) L’équilibre se déplace dans le sens de l’hydrolyse."},
 {"k": "book", "src": "p. 52, ex. 2", "q": "A et B (C, H, O ; chaînes saturées) ont la même masse molaire et des formules différentes. L’oxydation ménagée de A donne C (DNPH +, Fehling −). A et B donnent un ester D de masse molaire 130 g/mol. Identifier A, B, C, D et l’alcène A′ dont l’hydratation donne A.",
  "a": "C est une cétone donc A est un alcool secondaire ; B est un acide carboxylique. D : CₙH₂ₙO₂, 14n + 32 = 130 ⇒ n = 7. Même masse molaire : alcool C₄H₁₀O (74) et acide C₃H₆O₂ (74). A = butan-2-ol ; B = acide propanoïque ; C = butanone ; D = CH₃–CH₂–COO–CH(CH₃)–CH₂–CH₃ (propanoate de 1-méthylpropyle). A′ : but-1-ène ou but-2-ène."},
 {"k": "book", "src": "p. 52, ex. 3 (4)", "q": "1 mol de chlorure de propanoyle réagit avec 1 mol d’un alcool R–OH. 1) Équation. 2) La réaction est-elle limitée ? 3) On obtient 102 g d’ester : formules et noms de l’ester et de l’alcool.",
  "a": "1) CH₃CH₂COCl + R–OH → CH₃CH₂COOR + HCl.\n2) Non : avec un chlorure d’acyle la réaction est rapide et totale.\n3) M(ester) = 102 g/mol : C₅H₁₀O₂ ⇒ R = C₂H₅ : propanoate d’éthyle CH₃CH₂COOCH₂CH₃ ; l’alcool est l’éthanol."},
 {"k": "book", "src": "p. 182, ex. 1", "q": "On chauffe 2,3 g d’acide méthanoïque et 1,6 g de méthanol ; à l’équilibre il reste 0,76 g d’acide. 1) Équation et caractéristiques. 2) Rendement. 3) Synthèse avec l’anhydride méthanoïque : équation, masse maximale d’ester et masse d’anhydride nécessaire.",
  "a": "1) HCOOH + CH₃OH ⇌ HCOOCH₃ + H₂O : lente, limitée, athermique.\n2) 0,050 mol de chaque réactif ; acide restant 0,0165 mol ⇒ ester 0,0335 mol : rendement ≈ 67 %.\n3) (HCO)₂O + CH₃OH → HCOOCH₃ + HCOOH, rapide et totale. Ester maximal 0,050 mol = 3,0 g ; anhydride 0,050 mol × 74 = 3,7 g."},
 {"k": "extra", "src": "", "q": "On saponifie 8,8 g d’éthanoate d’éthyle par un excès de soude. Équation, nom des produits et masse d’éthanoate de sodium obtenue.",
  "a": "CH₃COOC₂H₅ + Na⁺ + HO⁻ → CH₃COO⁻ + Na⁺ + C₂H₅OH (totale). n = 8,8/88 = 0,10 mol ⇒ 0,10 mol d’éthanoate de sodium (82 g/mol) : 8,2 g."},
 {"k": "int", "src": "", "q": "Un savonnier traite 890 kg de trioléine (triester du glycérol et de l’acide oléique, M = 884 g/mol) par la soude.\n1) Écrire l’équation générale de la saponification d’un triglycéride.\n2) Quelle masse de savon (oléate de sodium, M = 304 g/mol) obtient-on au maximum ?",
  "a": "1) Triglycéride + 3(Na⁺ + HO⁻) → glycérol + 3(RCOO⁻ + Na⁺).\n2) n ≈ 890 000/884 ≈ 1007 mol ⇒ 3021 mol de savon ≈ 918 kg."},
]

SERIES["Chimie – Chapitre III : Les amides"] = [
 {"k": "book", "src": "p. 62, ex. 1", "q": "On veut préparer le propanamide (A) à partir du propan-1-ol (B). 1) Formules et familles. 2) Oxydation de B en C, réaction de C avec l’ammoniac (produit D), puis déshydratation de D. 3) Utilisation d’un dérivé E de C (obtenu par PCl₅ ou SOCl₂).",
  "a": "1) A : CH₃CH₂CONH₂ (amide) ; B : CH₃CH₂CH₂OH (alcool primaire).\n2) C : acide propanoïque CH₃CH₂COOH. C + NH₃ → CH₃CH₂COO⁻NH₄⁺ (D, propanoate d’ammonium) : réaction acide-base. Par chauffage : CH₃CH₂COONH₄ → CH₃CH₂CONH₂ + H₂O.\n3) E : chlorure de propanoyle CH₃CH₂COCl ; CH₃CH₂COCl + 2NH₃ → CH₃CH₂CONH₂ + NH₄Cl (rapide et totale)."},
 {"k": "book", "src": "p. 63, ex. 2 (4)", "q": "L’acide propanoïque B réagit sur une amine secondaire E pour donner F contenant 14,16 % d’oxygène. Fonction et formule de F.",
  "a": "F est un amide N,N-disubstitué de formule CₙH₂ₙ₊₁NO : M = 16/0,1416 ≈ 113 g/mol ⇒ 14n + 31 = 113 ⇒ n ≈ 6 (C₆H₁₃NO). Avec l’acide propanoïque (3 C), l’amine contient 3 C, par exemple la N-méthyléthanamine : F = CH₃CH₂CON(CH₃)C₂H₅ (N-éthyl-N-méthylpropanamide)."},
 {"k": "extra", "src": "", "q": "Nommer : a) CH₃CONH₂ ; b) CH₃CH₂CONHCH₃ ; c) HCON(CH₃)₂.",
  "a": "a) Éthanamide. b) N-méthylpropanamide. c) N,N-diméthylméthanamide."},
 {"k": "extra", "src": "", "q": "Écrire la réaction de l’anhydride éthanoïque avec la méthylamine. Quel est l’intérêt d’utiliser l’anhydride plutôt que l’acide ?",
  "a": "(CH₃CO)₂O + 2CH₃NH₂ → CH₃CONHCH₃ + CH₃COO⁻ + CH₃NH₃⁺. La réaction est rapide et totale, alors qu’avec l’acide on forme d’abord un sel qu’il faut chauffer longtemps."},
 {"k": "int", "src": "", "q": "Le paracétamol est un amide obtenu à partir du 4-aminophénol (M = 109 g/mol) et de l’anhydride éthanoïque.\n1) Quel groupe du 4-aminophénol réagit ?\n2) Avec 10,9 g de 4-aminophénol et un rendement de 80 %, quelle masse de paracétamol (M = 151 g/mol) obtient-on ?",
  "a": "1) Le groupe amino –NH₂, qui devient –NH–CO–CH₃.\n2) n = 0,100 mol ⇒ 0,080 mol de paracétamol ≈ 12,1 g."},
]

SERIES["Chimie – Chapitre IV : Évolution quantitative d’un système chimique"] = [
 {"k": "book", "src": "p. 103, ex. 1", "q": "Décomposition de l’eau oxygénée : 2H₂O₂ → 2H₂O + O₂ ; à t = 0 on a 0,06 mol de H₂O₂ dans 1 L. On mesure le volume V de dioxygène formé. 1) n(O₂) en fonction de V et Vm. 2) Quantité de H₂O₂ disparue et concentration c restante.",
  "a": "1) n(O₂) = V/Vm.\n2) n(H₂O₂) disparu = 2V/Vm ; c = 0,06 − 2V/Vm (mol/L, volume 1 L)."},
 {"k": "book", "src": "p. 104, ex. 4 (1, 2)", "q": "On mélange 50 mL de peroxodisulfate (5 × 10⁻² mol/L) et 50 mL d’iodure de potassium (16 × 10⁻² mol/L). Équation, tableau d’avancement, réactif limitant et concentration finale en diiode.",
  "a": "S₂O₈²⁻ + 2I⁻ → 2SO₄²⁻ + I₂. n(S₂O₈²⁻) = 2,5 × 10⁻³ mol ; n(I⁻) = 8,0 × 10⁻³ mol (xmax = 4 × 10⁻³). S₂O₈²⁻ est limitant : xmax = 2,5 × 10⁻³ mol ; [I₂]final = 2,5 × 10⁻³/0,100 = 2,5 × 10⁻² mol/L."},
 {"k": "extra", "src": "", "q": "Définir l’avancement volumique y. Pour la réaction précédente, exprimer [I⁻] en fonction de [I⁻]₀ et de y.",
  "a": "y = x/V (mol/L). [I⁻] = [I⁻]₀ − 2y."},
 {"k": "extra", "src": "", "q": "On dose le diiode formé par le thiosulfate : I₂ + 2S₂O₃²⁻ → 2I⁻ + S₄O₆²⁻. Un prélèvement de 10 mL nécessite 12 mL de thiosulfate à 0,02 mol/L. Concentration du diiode ?",
  "a": "n(I₂) = ½ × 0,02 × 0,012 = 1,2 × 10⁻⁴ mol ⇒ [I₂] = 1,2 × 10⁻² mol/L."},
 {"k": "int", "src": "", "q": "Un comprimé effervescent contient 1,7 g d’hydrogénocarbonate de sodium (M = 84 g/mol) qui réagit avec un excès d’acide : HCO₃⁻ + H⁺ → CO₂ + H₂O (Vm = 24 L/mol).\n1) Quel volume de gaz se dégage au maximum ?\n2) On mesure 300 mL au bout de 30 s : quel est l’avancement à cet instant ?",
  "a": "1) n = 1,7/84 ≈ 0,020 mol ⇒ V ≈ 0,49 L.\n2) x = 0,300/24 = 0,0125 mol (environ 62 % de l’avancement maximal)."},
]

SERIES["Chimie – Chapitre V : Vitesses de réaction et temps de demi-réaction"] = [
 {"fig": {"page": 104, "rect": [0.635, 0.115, 0.9, 0.245], "caption": "Courbe [I₂] = f(t)"}, "k": "book", "src": "p. 104, ex. 3", "q": "Oxydation des ions iodure par S₂O₈²⁻ : on mélange 50 mL de S₂O₈²⁻ (C₁) et 50 mL de KI (0,1 mol/L). 1) [I⁻]₀ dans le mélange. 2) Montrer que la vitesse volumique s’écrit v = −½ d[I⁻]/dt. 3) Dosage par le thiosulfate : montrer que [I₂] = C·Véq/(2V₀).",
  "a": "1) [I⁻]₀ = 0,1 × 50/100 = 0,05 mol/L ; [S₂O₈²⁻]₀ = C₁/2.\n2) v = dy/dt et [I⁻] = [I⁻]₀ − 2y ⇒ v = −½ d[I⁻]/dt.\n3) À l’équivalence n(I₂) = ½ n(S₂O₃²⁻) = C·Véq/2 ⇒ [I₂] = C·Véq/(2V₀)."},
 {"k": "extra", "src": "", "q": "Définir le temps de demi-réaction t½. Une réaction a pour avancement final 2,5 × 10⁻³ mol ; à quelle valeur de x correspond t½ ?",
  "a": "t½ est la durée au bout de laquelle l’avancement atteint la moitié de sa valeur finale : x(t½) = 1,25 × 10⁻³ mol."},
 {"k": "extra", "src": "", "q": "Comment détermine-t-on graphiquement la vitesse volumique à un instant t à partir de la courbe y = f(t) ? Comment évolue-t-elle au cours du temps et pourquoi ?",
  "a": "C’est le coefficient directeur de la tangente à la courbe au point d’abscisse t. Elle diminue au cours du temps car la concentration des réactifs diminue."},
 {"k": "extra", "src": "", "q": "La concentration de diiode passe de 0 à 8 × 10⁻³ mol/L en 4 min puis à 1,2 × 10⁻² mol/L en 8 min. Calculer les vitesses moyennes sur [0 ; 4] et [4 ; 8] min. Conclusion ?",
  "a": "2 × 10⁻³ puis 1 × 10⁻³ mol·L⁻¹·min⁻¹ : la réaction ralentit."},
 {"k": "int", "src": "", "q": "Le lait se conserve 3 jours à 4 °C mais aigrit en 12 heures à 30 °C.\n1) Quel facteur cinétique intervient ?\n2) Pourquoi conserve-t-on les aliments au réfrigérateur ?",
  "a": "1) La température : la vitesse des réactions (ici les transformations dues aux bactéries) augmente avec la température.\n2) Le froid ralentit les réactions de dégradation."},
]

SERIES["Chimie – Chapitre VI : Facteurs cinétiques et catalyse"] = [
 {"fig": {"page": 103, "rect": [0.55, 0.33, 0.91, 0.565], "caption": "Évolution de n(H₂O₂) au cours du temps (courbes A, B, C)"}, "k": "book", "src": "p. 103, ex. 2", "q": "On mélange de l’eau oxygénée et des ions dichromate en milieu acide (réaction totale). 1) Demi-équations et équation bilan (Cr₂O₇²⁻/Cr³⁺ ; O₂/H₂O₂). 2) Définir un catalyseur. 3) Comment reconnaître, sur la courbe n(H₂O₂) = f(t), l’expérience réalisée avec catalyseur ?",
  "a": "1) Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O ; H₂O₂ → O₂ + 2H⁺ + 2e⁻. Bilan : Cr₂O₇²⁻ + 3H₂O₂ + 8H⁺ → 2Cr³⁺ + 3O₂ + 7H₂O.\n2) Une substance qui accélère une réaction sans être consommée et sans modifier l’état final.\n3) La courbe décroît plus vite mais atteint la même valeur finale."},
 {"k": "book", "src": "p. 104, ex. 4", "q": "Dans le mélange peroxodisulfate/iodure, on prélève 10 mL qu’on verse dans de l’eau glacée avant de doser le diiode. Pourquoi ? Quel rôle joue l’empois d’amidon ?",
  "a": "L’eau glacée refroidit et dilue : la réaction est pratiquement stoppée (trempe), ce qui permet de doser la quantité de diiode présente à la date du prélèvement. L’empois d’amidon colore en bleu nuit le diiode : sa disparition repère l’équivalence."},
 {"k": "extra", "src": "", "q": "Citer trois facteurs cinétiques et donner un exemple de chacun dans la vie courante.",
  "a": "Température (cuisson plus rapide en autocuiseur), concentration des réactifs (un détartrant concentré agit plus vite), catalyseur (pot catalytique, enzymes de la digestion). On peut aussi citer la surface de contact (sucre en poudre qui se dissout plus vite)."},
 {"k": "extra", "src": "", "q": "Distinguer catalyse homogène, hétérogène et enzymatique, avec un exemple pour chacune.",
  "a": "Homogène : catalyseur et réactifs dans la même phase (ions Fe²⁺ pour l’oxydation des iodures par S₂O₈²⁻). Hétérogène : phases différentes (platine du pot catalytique). Enzymatique : catalyseur biologique (catalase qui décompose l’eau oxygénée)."},
 {"k": "int", "src": "", "q": "L’eau oxygénée d’une pharmacie se décompose lentement : 2H₂O₂ → 2H₂O + O₂. Sur une plaie, elle mousse immédiatement.\n1) Quel est le rôle du sang dans cette observation ?\n2) Pourquoi conserve-t-on l’eau oxygénée dans un flacon opaque, au frais ?",
  "a": "1) Le sang contient une enzyme, la catalase, qui catalyse la décomposition : le dioxygène se dégage très vite.\n2) La lumière et la chaleur accélèrent la décomposition."},
]

SERIES["Chimie – Chapitre VII : Solutions acides et basiques — pH, acides et bases forts"] = [
 {"k": "book", "src": "p. 132, ex. 1", "q": "Une solution d’acide chlorhydrique a pH = 2,1. 1) Équation de dissolution de HCl. 2) Quantité d’ions H₃O⁺ dans 1 L. 3) Volume de gaz dissous (Vm = 24 L/mol).",
  "a": "1) HCl + H₂O → H₃O⁺ + Cl⁻ (totale).\n2) n = 10⁻²·¹ ≈ 7,9 × 10⁻³ mol.\n3) V ≈ 0,19 L."},
 {"k": "book", "src": "p. 132, ex. 2", "q": "Un flacon d’acide nitrique (densité 1,2) contient 76 % en masse de HNO₃. 1) Concentration C. 2) Volume à prélever pour 2 L de solution de pH 1,5.",
  "a": "1) 1 L pèse 1200 g dont 912 g de HNO₃ (63 g/mol) : C ≈ 14,5 mol/L.\n2) n = 2 × 10⁻¹·⁵ ≈ 6,3 × 10⁻² mol ⇒ V ≈ 4,4 mL."},
 {"k": "book", "src": "p. 132, ex. 3", "q": "On dissout 0,2 g de NaOH dans 200 cm³ d’eau. 1) pH. 2) Volume d’eau à ajouter à 20 mL pour obtenir pH = 11.",
  "a": "1) c = 0,005/0,2 = 0,025 mol/L ; pH = 14 + log 0,025 ≈ 12,4.\n2) Il faut diviser par 25 : volume final 500 mL, soit 480 mL d’eau."},
 {"k": "book", "src": "p. 133, ex. 5", "q": "Solution A d’acide chlorhydrique de pH 1,3. 1) Concentrations des espèces. 2) Volume de HCl gazeux (CNTP, 22,4 L/mol) pour 500 mL. 3) Volume de A et d’eau pour 1 L de solution B de pH 2.",
  "a": "1) [H₃O⁺] = [Cl⁻] ≈ 5,0 × 10⁻² mol/L ; [HO⁻] ≈ 2 × 10⁻¹³ mol/L.\n2) n = 2,5 × 10⁻² mol ⇒ V ≈ 0,56 L.\n3) n = 0,01 mol ⇒ VA = 0,2 L et 0,8 L d’eau."},
 {"k": "book", "src": "p. 133, ex. 6 (5, 6)", "q": "1) On mélange 20 mL d’acide chlorhydrique à 0,01 mol/L et 8 mL de soude à 5 × 10⁻³ mol/L : pH du mélange. 2) Quel volume de soude faut-il pour obtenir pH = 7 ?",
  "a": "1) n(H₃O⁺) = 2 × 10⁻⁴ mol ; n(HO⁻) = 4 × 10⁻⁵ mol ; il reste 1,6 × 10⁻⁴ mol dans 28 mL : [H₃O⁺] ≈ 5,7 × 10⁻³ mol/L, pH ≈ 2,2.\n2) Équivalence : Vb = 2 × 10⁻⁴/5 × 10⁻³ = 40 mL."},
 {"k": "extra", "src": "", "q": "Montrer que la dilution d’un facteur 10 d’un acide fort augmente le pH d’une unité (tant que pH < 6).",
  "a": "pH = −log c ; après dilution c′ = c/10 ⇒ pH′ = −log c + 1."},
 {"k": "int", "src": "", "q": "Un aquarium de 100 L doit avoir un pH de 7 ; l’eau est à pH 8. Le vendeur propose une solution d’acide chlorhydrique à 0,1 mol/L.\n1) Pourquoi ne peut-on pas simplement calculer le volume d’acide comme pour une solution sans tampon ?\n2) Quelle précaution prendre ?",
  "a": "1) L’eau naturelle contient des espèces (hydrogénocarbonates) qui consomment l’acide (effet tampon) : le calcul simple sous-estime la quantité nécessaire.\n2) Ajouter l’acide progressivement en contrôlant le pH, sans dépasser la valeur voulue (danger pour les poissons)."},
]

SERIES["Chimie – Chapitre VIII : Couples acide/base, Ka et pKa"] = [
 {"k": "book", "src": "p. 153, ex. 2", "q": "Calculer Ka et pKa d’un monoacide faible AH à 0,10 mol/L dont la solution a un pH de 3,6.",
  "a": "[H₃O⁺] = [A⁻] ≈ 2,5 × 10⁻⁴ mol/L ; [AH] ≈ 0,10 mol/L ; Ka = [H₃O⁺]²/[AH] ≈ 6,3 × 10⁻⁷ ; pKa ≈ 6,2."},
 {"k": "book", "src": "p. 153, ex. 3", "q": "Une solution d’ammoniac a pH = 11,2 ; pKa(NH₄⁺/NH₃) = 9,2. Espèces présentes et concentration initiale en ammoniac.",
  "a": "[HO⁻] = 10⁻²·⁸ ≈ 1,6 × 10⁻³ mol/L = [NH₄⁺] ; [H₃O⁺] ≈ 6,3 × 10⁻¹² mol/L. [NH₃] = [NH₄⁺] × 10^(pH − pKa) = 1,6 × 10⁻³ × 100 ≈ 0,16 mol/L ; c₀ ≈ 0,16 mol/L."},
 {"k": "book", "src": "p. 153, ex. 4", "q": "Acide formique à 10⁻² mol/L : pH = 2,9 ; après dilution par 10 : pH = 3,4. 1) Acide fort ? 2) Coefficients d’ionisation α₁ et α₂. Conclusion.",
  "a": "1) Non : un acide fort aurait pH = 2 puis 3.\n2) α₁ = 10⁻²·⁹/10⁻² ≈ 0,13 ; α₂ = 10⁻³·⁴/10⁻³ ≈ 0,40. La dilution augmente l’ionisation d’un acide faible."},
 {"k": "book", "src": "p. 154, ex. 7", "q": "Acide méthanoïque à 0,1 mol/L : pH = 2,4. 1) Concentrations, Ka, pKa, α. 2) Un mélange de 50 mL de cet acide et 50 mL de méthanoate de sodium à 0,2 mol/L a pH = 4,1 : retrouver le pKa.",
  "a": "1) [H₃O⁺] = [HCOO⁻] ≈ 4,0 × 10⁻³ mol/L ; [HCOOH] ≈ 0,096 mol/L ; Ka ≈ 1,65 × 10⁻⁴ ; pKa ≈ 3,8 ; α ≈ 4 %.\n2) [HCOOH] ≈ 0,05 et [HCOO⁻] ≈ 0,1 mol/L ; pKa = pH − log([HCOO⁻]/[HCOOH]) = 4,1 − 0,3 = 3,8."},
 {"k": "book", "src": "p. 154, ex. 8", "q": "Deux acides A₁H et A₂H ont pH = 3 ; après dilution par 10 : pH = 3,5 et pH = 4. 1) Lequel est fort ? Concentration. 2) 20 cm³ de l’acide faible sont dosés par 11,5 cm³ de soude à 0,1 mol/L : concentration.",
  "a": "1) A₂H (le pH augmente d’une unité) : c = 10⁻³ mol/L.\n2) c = 0,1 × 11,5/20 ≈ 5,75 × 10⁻² mol/L."},
 {"k": "book", "src": "p. 154, ex. 6", "q": "On dissout 2,46 g d’éthanoate de sodium dans 0,3 L ; pH = 8,9. Concentration ; base forte ou faible ? Équation avec l’eau.",
  "a": "c = 2,46/82/0,3 = 0,10 mol/L. Une base forte donnerait pH = 13 : c’est une base faible. CH₃COO⁻ + H₂O ⇌ CH₃COOH + HO⁻ (couples CH₃COOH/CH₃COO⁻ et H₂O/HO⁻)."},
 {"k": "int", "src": "", "q": "Le vinaigre contient de l’acide éthanoïque (pKa = 4,8). Son pH est 2,4.\n1) Quelle espèce prédomine dans le vinaigre : CH₃COOH ou CH₃COO⁻ ?\n2) Dans l’intestin (pH 8), quelle est l’espèce prédominante ?",
  "a": "1) pH < pKa : CH₃COOH prédomine ([CH₃COO⁻]/[CH₃COOH] = 10⁻²·⁴).\n2) pH > pKa : l’ion éthanoate prédomine (rapport 10³·²)."},
]

SERIES["Chimie – Chapitre IX : Dosages acido-basiques et solutions tampons"] = [
 {"k": "book", "src": "p. 183, ex. 2", "q": "On mélange 0,50 mol d’acide éthanoïque et 0,50 mol de propan-1-ol (ρ = 0,80 g/mL). Le contenu d’un erlenmeyer est dilué à 100 mL ; 5 mL sont titrés par la soude à 1 mol/L : Véq = 14,2 mL. 1) Volume d’alcool. 2) Constante de la réaction de titrage (pKa = 4,8). 3) Acide restant et ester formé.",
  "a": "1) V = 0,50 × 60/0,80 = 37,5 mL.\n2) K = Ka/Ke = 10⁹·² : réaction totale.\n3) 5 mL contiennent 1,42 × 10⁻² mol d’acide ⇒ 0,284 mol dans l’erlenmeyer ; ester formé 0,216 mol."},
 {"fig": {"page": 183, "rect": [0.55, 0.655, 0.91, 0.915], "caption": "Quantité d’acide éthanoïque restant au cours du temps"}, "k": "book", "src": "p. 184, ex. 3", "q": "On mélange 36 g de propan-1-ol et 36 g d’acide éthanoïque (K = 4). 1) Quantités initiales. 2) Composition à l’équilibre. 3) Quantité X de propan-1-ol à ajouter pour obtenir 0,56 mol d’ester.",
  "a": "1) 0,60 mol de chaque.\n2) Mélange équimolaire avec K = 4 : 2/3 d’estérification : 0,40 mol d’ester et d’eau, 0,20 mol d’acide et d’alcool.\n3) 0,56²/(0,04 × (0,04 + X)) = 4 ⇒ X ≈ 1,92 mol."},
 {"k": "extra", "src": "", "q": "On dose 20 mL d’acide éthanoïque par la soude à 0,10 mol/L ; Véq = 16 mL. 1) Concentration de l’acide. 2) pH à la demi-équivalence. 3) Le pH à l’équivalence est-il égal, inférieur ou supérieur à 7 ? Indicateur adapté ?",
  "a": "1) c = 0,10 × 16/20 = 0,080 mol/L.\n2) pH = pKa = 4,8.\n3) Supérieur à 7 (il reste des ions éthanoate, basiques) : la phénolphtaléine convient."},
 {"k": "extra", "src": "", "q": "Qu’est-ce qu’une solution tampon ? Comment préparer 100 mL d’une solution tampon de pH 4,8 avec de l’acide éthanoïque et de l’éthanoate de sodium à 0,1 mol/L ?",
  "a": "Une solution dont le pH varie peu par ajout modéré d’acide, de base ou par dilution. Il faut [CH₃COOH] = [CH₃COO⁻] : on mélange 50 mL de chaque solution."},
 {"k": "int", "src": "", "q": "Pour contrôler un vinaigre « 6° » (6 g d’acide éthanoïque pour 100 g, ρ ≈ 1), on dilue 10 fois le vinaigre puis on dose 10 mL de la solution diluée par la soude à 0,10 mol/L ; Véq = 10 mL.\n1) Concentration de la solution diluée puis du vinaigre.\n2) Le vinaigre est-il conforme à l’étiquette ?",
  "a": "1) c = 0,10 × 10/10 = 0,10 mol/L ; vinaigre : 1,0 mol/L, soit 60 g/L.\n2) 60 g/L correspond à 6 g pour 100 mL (≈ 100 g) : il est conforme."},
]


# Exercices supplémentaires (k = "extra") : 4 par série, insérés après les exercices du manuel
# (avant la situation d’intégration). Calculs vérifiés numériquement.
EXTRA = {
"Chimie – Chapitre I : Les alcools — oxydation et déshydratation": [
 ("On brûle complètement 2,3 g d’éthanol (V_m = 24 L/mol).\n1) Écrire l’équation de la combustion.\n2) Volume de dioxygène consommé et volume de CO₂ formé.\n3) Masse d’eau formée.",
  "1) C₂H₅OH + 3 O₂ → 2 CO₂ + 3 H₂O.\n2) n(éthanol) = 2,3/46 = 0,05 mol ⇒ n(O₂) = 0,15 mol : V = 3,6 L ; n(CO₂) = 0,1 mol : V = 2,4 L.\n3) n(H₂O) = 0,15 mol ⇒ m = 2,7 g."),
 ("On oxyde 3,7 g de butan-2-ol par une solution acidifiée de dichromate de potassium à 0,5 mol/L.\n1) Classe de l’alcool. Nom et formule du produit obtenu ; comment le caractériser ?\n2) Écrire l’équation-bilan (couples Cr₂O₇²⁻/Cr³⁺ et cétone/alcool).\n3) Volume minimal de solution de dichromate nécessaire et masse de produit obtenue.",
  "1) Alcool secondaire ⇒ cétone : butanone CH₃–CO–CH₂–CH₃ ; précipité jaune orangé avec la DNPH, pas de réaction avec la liqueur de Fehling ni le réactif de Schiff.\n2) Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ → 2 Cr³⁺ + 7 H₂O ; (CH₃–CHOH–C₂H₅ → CH₃–CO–C₂H₅ + 2 H⁺ + 2 e⁻) × 3 ;\nbilan : 3 CH₃–CHOH–C₂H₅ + Cr₂O₇²⁻ + 8 H⁺ → 3 CH₃–CO–C₂H₅ + 2 Cr³⁺ + 7 H₂O.\n3) n(alcool) = 3,7/74 = 0,05 mol ⇒ n(Cr₂O₇²⁻) = 0,05/3 ≈ 1,67 × 10⁻² mol ⇒ V = 1,67 × 10⁻²/0,5 ≈ 33,3 mL ; m(butanone) = 0,05 × 72 = 3,6 g."),
 ("On réalise l’expérience de la lampe sans flamme avec du méthanol à la place de l’éthanol.\n1) Écrire les équations d’oxydation ménagée du méthanol en aldéhyde, puis en acide ; nommer les produits.\n2) Pourquoi le fil de cuivre reste-t-il incandescent ?\n3) Comment mettre en évidence chacun des produits ?",
  "1) CH₃OH + ½ O₂ → H–CHO (méthanal) + H₂O ; H–CHO + ½ O₂ → H–COOH (acide méthanoïque).\n2) Les réactions sont exothermiques : la chaleur dégagée maintient le cuivre incandescent (le cuivre joue le rôle de catalyseur).\n3) Méthanal : précipité jaune avec la DNPH, coloration rose avec le réactif de Schiff ; acide méthanoïque : le papier pH humide indique un milieu acide."),
 ("On fait réagir 4,6 g d’éthanol pur avec un excès de sodium (V_m = 24 L/mol).\n1) Écrire l’équation de la réaction. Pourquoi l’alcool doit-il être pur ?\n2) Volume de dihydrogène dégagé et masse d’éthanolate de sodium formé.\n3) Écrire l’équation de la déshydratation intramoléculaire de l’éthanol ; nommer le produit.",
  "1) C₂H₅OH + Na → (C₂H₅O⁻ + Na⁺) + ½ H₂. L’eau réagit violemment avec le sodium.\n2) n(éthanol) = 0,1 mol ⇒ n(H₂) = 0,05 mol : V = 1,2 L ; n(C₂H₅ONa) = 0,1 mol, M = 68 g/mol ⇒ m = 6,8 g.\n3) CH₃–CH₂–OH → CH₂=CH₂ + H₂O (éthylène ou éthène)."),
],
"Chimie – Chapitre II : Estérification, hydrolyse et saponification": [
 ("On mélange 1 mol d’acide éthanoïque et 2 mol d’éthanol (K = 4).\n1) Écrire l’équation de la réaction ; dresser le tableau d’avancement.\n2) Calculer l’avancement à l’équilibre et le rendement.\n3) Comparer avec le rendement d’un mélange équimolaire. Conclure.",
  "1) CH₃COOH + C₂H₅OH ⇄ CH₃COOC₂H₅ + H₂O ; à l’équilibre : acide 1 − x ; alcool 2 − x ; ester x ; eau x.\n2) x²/((1 − x)(2 − x)) = 4 ⇒ 3x² − 12x + 8 = 0 ⇒ x ≈ 0,845 mol (l’autre racine, 3,15, est impossible) ; r = 0,845/1 ≈ 84,5 %.\n3) Mélange équimolaire : 67 %. L’excès d’un réactif déplace l’équilibre dans le sens de l’estérification et augmente le rendement."),
 ("Dans un récipient, on mélange à la même température n(acide) = 1 mol, n(alcool) = 1 mol, n(ester) = 1 mol et n(eau) = 3 mol (K = 4).\n1) Calculer le quotient de réaction Q. Dans quel sens le système évolue-t-il ?\n2) Même question pour un mélange de 1 mol d’acide, 1 mol d’alcool, 2 mol d’ester et 2 mol d’eau.",
  "1) Q = (1 × 3)/(1 × 1) = 3 < K : le système évolue dans le sens direct (estérification).\n2) Q = (2 × 2)/(1 × 1) = 4 = K : le système est déjà en équilibre, sa composition ne change pas."),
 ("On saponifie 10,2 g d’éthanoate de propyle par une solution de soude à 0,5 mol/L.\n1) Écrire l’équation de la réaction et nommer les produits. Caractéristiques de la réaction ?\n2) Volume minimal de soude nécessaire.\n3) Masses des produits obtenus (réaction totale).",
  "1) CH₃–COO–C₃H₇ + (Na⁺ + OH⁻) → (CH₃COO⁻ + Na⁺) + C₃H₇OH : éthanoate de sodium et propan-1-ol ; réaction totale, lente, exothermique.\n2) n(ester) = 10,2/102 = 0,1 mol ⇒ V = 0,1/0,5 = 0,2 L = 200 mL.\n3) Propan-1-ol : 0,1 × 60 = 6,0 g ; éthanoate de sodium : 0,1 × 82 = 8,2 g."),
 ("L’hydrolyse d’un ester E de formule C₄H₈O₂ donne un acide A et un alcool B. L’oxydation ménagée de B donne la propanone.\n1) Identifier B, puis A.\n2) Formule semi-développée et nom de E.\n3) Proposer une méthode pour obtenir E avec un rendement de 100 %.",
  "1) B donne une cétone à 3 carbones : B est le propan-2-ol CH₃–CHOH–CH₃. E contient 4 C, donc A a 1 C : A est l’acide méthanoïque H–COOH.\n2) E : H–COO–CH(CH₃)–CH₃ : méthanoate de 1-méthyléthyle.\n3) Faire réagir le propan-2-ol avec un dérivé de l’acide méthanoïque (chlorure de méthanoyle ou anhydride méthanoïque) : réaction totale."),
],
"Chimie – Chapitre III : Les amides": [
 ("On fait réagir 7,85 g de chlorure d’éthanoyle avec un excès de méthylamine.\n1) Écrire l’équation de la réaction (2 moles d’amine pour 1 mole de chlorure d’acyle) et nommer l’amide obtenu.\n2) Masse d’amide obtenue (réaction totale) et quantité de méthylamine consommée.",
  "1) CH₃–COCl + 2 CH₃–NH₂ → CH₃–CO–NH–CH₃ + (CH₃–NH₃⁺ + Cl⁻) : N-méthyléthanamide.\n2) n(CH₃COCl) = 7,85/78,5 = 0,1 mol ⇒ n(amide) = 0,1 mol ; M = 73 g/mol ⇒ m = 7,3 g ; méthylamine consommée : 0,2 mol."),
 ("Un amide saturé de formule CₙH₂ₙ₊₁ON contient 19,18 % d’azote en masse.\n1) Déterminer sa formule brute.\n2) Écrire et nommer les isomères amides correspondants.",
  "1) M = 14/0,1918 ≈ 73 g/mol = 14n + 31 ⇒ n = 3 : C₃H₇ON.\n2) CH₃–CH₂–CO–NH₂ : propanamide ; CH₃–CO–NH–CH₃ : N-méthyléthanamide ; H–CO–NH–C₂H₅ : N-éthylméthanamide ; H–CO–N(CH₃)₂ : N,N-diméthylméthanamide."),
 ("On prépare le propanamide à partir de 7,4 g d’acide propanoïque et d’un excès d’ammoniac.\n1) Écrire les deux étapes de la synthèse (formation du sel, puis chauffage).\n2) Masse de propanamide obtenue si le rendement est de 80 %.",
  "1) CH₃–CH₂–COOH + NH₃ → CH₃–CH₂–COO⁻ + NH₄⁺ (propanoate d’ammonium) ; par chauffage : CH₃–CH₂–COO⁻ + NH₄⁺ → CH₃–CH₂–CO–NH₂ + H₂O.\n2) n(acide) = 7,4/74 = 0,1 mol ⇒ n(amide) = 0,8 × 0,1 = 0,08 mol ; m = 0,08 × 73 ≈ 5,84 g."),
 ("1) Nommer : a) H–CO–NH₂ ; b) CH₃–CO–N(C₂H₅)₂ ; c) CH₃–CH₂–CH₂–CO–NH–CH₃.\n2) Préciser la classe de chacun de ces amides.\n3) Écrire l’équation de la réaction de l’anhydride propanoïque avec l’éthylamine.",
  "1) a) méthanamide ; b) N,N-diéthyléthanamide ; c) N-méthylbutanamide.\n2) Les trois sont des amides primaires : un seul groupe acyle R–CO– est lié à l’azote (les groupes alkyles de N ne comptent pas).\n3) (C₂H₅–CO)₂O + C₂H₅–NH₂ → C₂H₅–CO–NH–C₂H₅ (N-éthylpropanamide) + C₂H₅–COOH."),
],
"Chimie – Chapitre IV : Évolution quantitative d’un système chimique": [
 ("On introduit 1,3 g de zinc dans 100 mL d’acide chlorhydrique à 0,3 mol/L : Zn + 2 H₃O⁺ → Zn²⁺ + H₂ + 2 H₂O (Zn = 65 g/mol ; V_m = 24 L/mol).\n1) Dresser le tableau d’avancement.\n2) Réactif limitant et avancement maximal.\n3) Masse de zinc restant et volume de dihydrogène dégagé.",
  "1) n₀(Zn) = 0,02 mol ; n₀(H₃O⁺) = 0,03 mol ; en cours : Zn 0,02 − x ; H₃O⁺ 0,03 − 2x ; Zn²⁺ x ; H₂ x.\n2) 0,02 − x = 0 ⇒ x = 0,02 ; 0,03 − 2x = 0 ⇒ x = 0,015 : H₃O⁺ est limitant, x_max = 0,015 mol.\n3) Zn restant : 0,005 mol, soit 0,325 g ; V(H₂) = 0,015 × 24 = 0,36 L."),
 ("On fait brûler 0,1 mol de propane dans 0,4 mol de dioxygène : C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O.\n1) Réactif limitant et avancement maximal.\n2) Composition du système à l’état final.",
  "1) x = 0,1 (propane) ou x = 0,4/5 = 0,08 (O₂) : O₂ limitant, x_max = 0,08 mol.\n2) Propane : 0,1 − 0,08 = 0,02 mol ; O₂ : 0 ; CO₂ : 0,24 mol ; H₂O : 0,32 mol."),
 ("On mélange 0,2 mol d’acide éthanoïque et 0,3 mol d’éthanol (K = 4).\n1) Avancement maximal.\n2) Montrer que l’avancement final x_f vérifie 3x_f² − 2x_f + 0,24 = 0 ; calculer x_f.\n3) Taux d’avancement final. La réaction est-elle totale ?",
  "1) x_max = 0,2 mol (acide limitant).\n2) x_f²/((0,2 − x_f)(0,3 − x_f)) = 4 ⇒ x_f² = 4(0,06 − 0,5x_f + x_f²) ⇒ 3x_f² − 2x_f + 0,24 = 0 ⇒ x_f ≈ 0,157 mol (l’autre racine, 0,51, dépasse x_max).\n3) τ_f = 0,157/0,2 ≈ 0,78 < 1 : réaction limitée."),
 ("Dans un bécher on mélange un volume total de 50 mL contenant 2 × 10⁻³ mol d’ions Fe²⁺ et 5 × 10⁻⁴ mol d’ions MnO₄⁻ en milieu acide : MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O.\n1) Réactif limitant et avancement maximal.\n2) Avancement volumique maximal et concentration finale des ions MnO₄⁻. Quelle est la couleur finale de la solution ?",
  "1) x = 5 × 10⁻⁴ (MnO₄⁻) ou x = 2 × 10⁻³/5 = 4 × 10⁻⁴ (Fe²⁺) : Fe²⁺ limitant, x_max = 4 × 10⁻⁴ mol.\n2) y_max = 4 × 10⁻⁴/0,050 = 8 × 10⁻³ mol/L ; [MnO₄⁻] = (5 × 10⁻⁴ − 4 × 10⁻⁴)/0,050 = 2 × 10⁻³ mol/L : il reste du permanganate, la solution est violette (rose)."),
],
"Chimie – Chapitre V : Vitesses de réaction et temps de demi-réaction": [
 ("On suit l’avancement x d’une réaction totale :\nt (min) : 0 ; 5 ; 10 ; 20 ; 30 ; 40 ; 60\nx (mmol) : 0 ; 2,0 ; 3,2 ; 4,4 ; 4,8 ; 5,0 ; 5,0\n1) Vitesses moyennes de la réaction entre 0 et 10 min, puis entre 10 et 20 min. Conclure.\n2) Avancement final et temps de demi-réaction.",
  "1) V_m(0 ; 10) = 3,2/10 = 0,32 mmol/min ; V_m(10 ; 20) = (4,4 − 3,2)/10 = 0,12 mmol/min : la vitesse diminue au cours du temps (les réactifs s’épuisent).\n2) x_f = 5,0 mmol ; t₁/₂ correspond à x = 2,5 mmol : entre 5 et 10 min ; par interpolation linéaire t₁/₂ ≈ 5 + 0,5/1,2 × 5 ≈ 7 min (lecture graphique)."),
 ("Pour la synthèse N₂ + 3 H₂ → 2 NH₃, l’ammoniac se forme, à un instant donné, avec une vitesse de 0,04 mol/min.\nCalculer à cet instant la vitesse de la réaction et les vitesses de disparition de N₂ et de H₂.",
  "V = V(NH₃)/2 = 0,02 mol/min ; V(N₂) = 1 × V = 0,02 mol/min ; V(H₂) = 3 × V = 0,06 mol/min."),
 ("Dans 0,5 L de solution, la concentration de l’eau oxygénée passe de 0,10 mol/L à 0,06 mol/L en 10 min : 2 H₂O₂ → 2 H₂O + O₂.\n1) Vitesse volumique moyenne de disparition de H₂O₂.\n2) Vitesse volumique moyenne de la réaction.\n3) Quantité de dioxygène formée pendant ces 10 min.",
  "1) V_v(H₂O₂) = −Δ[H₂O₂]/Δt = 0,04/10 = 4 × 10⁻³ mol·L⁻¹·min⁻¹.\n2) V_v = V_v(H₂O₂)/2 = 2 × 10⁻³ mol·L⁻¹·min⁻¹.\n3) n(H₂O₂) disparue = 0,04 × 0,5 = 0,02 mol ⇒ x = 0,01 mol = n(O₂)."),
 ("On fait réagir un ruban de magnésium avec un excès d’acide chlorhydrique : Mg + 2 H₃O⁺ → Mg²⁺ + H₂ + 2 H₂O. On mesure le volume de H₂ dégagé (V_m = 24 L/mol) :\nt (s) : 0 ; 20 ; 40 ; 60 ; 80 ; 100 ; 120\nV (mL) : 0 ; 30 ; 50 ; 62 ; 68 ; 72 ; 72\n1) Relation entre l’avancement x et V. Avancement final.\n2) Vitesse moyenne de la réaction entre 0 et 40 s.\n3) Temps de demi-réaction.",
  "1) x = n(H₂) = V/V_m ; x_f = 0,072/24 = 3 × 10⁻³ mol.\n2) V_m = Δx/Δt = (0,050/24)/40 ≈ 5,2 × 10⁻⁵ mol/s.\n3) x = x_f/2 ⇔ V = 36 mL : entre 20 et 40 s ; par interpolation linéaire t₁/₂ ≈ 20 + (6/20) × 20 ≈ 26 s."),
],
"Chimie – Chapitre VI : Facteurs cinétiques et catalyse": [
 ("On réalise la même réaction (mêmes quantités initiales) à 20 °C puis à 40 °C ; on trouve t₁/₂ = 12 min et t₁/₂ = 3 min.\n1) Attribuer chaque valeur à une température. Justifier.\n2) Les avancements finaux sont-ils différents ?\n3) Comment arrêter pratiquement la réaction à un instant donné pour la doser ?",
  "1) t₁/₂ = 3 min à 40 °C : la vitesse augmente avec la température (agitation et chocs efficaces plus nombreux) ; t₁/₂ = 12 min à 20 °C.\n2) Non : la température change la vitesse, pas l’état final (mêmes quantités initiales).\n3) Par trempe : on verse le prélèvement dans de l’eau glacée (refroidissement brutal et dilution)."),
 ("On étudie la réaction S₂O₈²⁻ + 2 I⁻ → 2 SO₄²⁻ + I₂ avec la même concentration initiale en S₂O₈²⁻. On mesure la vitesse volumique initiale pour différentes concentrations initiales [I⁻]₀ :\n[I⁻]₀ (mol/L) : 0,1 ; 0,2 ; 0,4\nv₀ (mol·L⁻¹·min⁻¹) : 1,2 × 10⁻⁵ ; 2,4 × 10⁻⁵ ; 4,8 × 10⁻⁵\n1) Quel facteur cinétique étudie-t-on ? Conclure.\n2) Interpréter à l’échelle microscopique.",
  "1) La concentration d’un réactif : quand [I⁻]₀ double, v₀ double ; la vitesse initiale est proportionnelle à [I⁻]₀ (elle augmente avec la concentration).\n2) Plus les réactifs sont concentrés, plus les chocs entre ions sont nombreux, donc plus la réaction est rapide."),
 ("La décomposition de l’eau oxygénée 2 H₂O₂ → 2 H₂O + O₂ est très lente. On l’accélère en ajoutant : a) des ions Fe³⁺ ; b) un fil de platine ; c) un morceau de navet (enzyme : catalase).\n1) Préciser le type de catalyse dans chaque cas.\n2) On utilise 10 mL d’eau oxygénée à 0,9 mol/L. Quel volume de dioxygène (V_m = 24 L/mol) obtient-on en fin de réaction ? Dépend-il du catalyseur ?",
  "1) a) Catalyse homogène (catalyseur et réactif dans la même phase) ; b) hétérogène (catalyseur solide) ; c) enzymatique.\n2) n(H₂O₂) = 0,01 × 0,9 = 9 × 10⁻³ mol ⇒ n(O₂) = 4,5 × 10⁻³ mol ⇒ V = 108 mL. Le volume final ne dépend pas du catalyseur : celui-ci ne modifie que la vitesse."),
 ("Pour suivre la réaction S₂O₈²⁻ + 2 I⁻ → 2 SO₄²⁻ + I₂, on prélève 10 mL du mélange, on les verse dans de l’eau glacée et on dose le diiode par une solution de thiosulfate à 0,01 mol/L (I₂ + 2 S₂O₃²⁻ → 2 I⁻ + S₄O₆²⁻) ; l’équivalence est obtenue pour 8 mL.\n1) Rôle de l’eau glacée.\n2) Concentration du diiode dans le prélèvement.",
  "1) Trempe : le refroidissement et la dilution bloquent pratiquement la réaction pendant le dosage.\n2) À l’équivalence n(I₂) = n(S₂O₃²⁻)/2 ⇒ [I₂] = 0,01 × 8/(2 × 10) = 4 × 10⁻³ mol/L."),
],
"Chimie – Chapitre VII : Solutions acides et basiques — pH, acides et bases forts": [
 ("1) Calculer le pH d’une solution d’acide chlorhydrique à 2,5 × 10⁻³ mol/L.\n2) On dilue cette solution 100 fois : nouveau pH.\n3) Concentration des ions OH⁻ dans la solution initiale.",
  "1) Acide fort : pH = −log(2,5 × 10⁻³) ≈ 2,6.\n2) C′ = 2,5 × 10⁻⁵ mol/L ⇒ pH ≈ 4,6 (le pH augmente de 2 unités).\n3) [OH⁻] = 10⁻¹⁴/2,5 × 10⁻³ = 4 × 10⁻¹² mol/L."),
 ("On mélange 30 mL de soude à 0,02 mol/L et 20 mL d’acide chlorhydrique à 0,01 mol/L.\n1) Écrire l’équation de la réaction.\n2) Le mélange est-il acide, basique ou neutre ? Calculer son pH.",
  "1) H₃O⁺ + OH⁻ → 2 H₂O.\n2) n(OH⁻) = 6 × 10⁻⁴ mol > n(H₃O⁺) = 2 × 10⁻⁴ mol : mélange basique ; [OH⁻] = 4 × 10⁻⁴/0,050 = 8 × 10⁻³ mol/L ⇒ pH = 14 + log(8 × 10⁻³) ≈ 11,9."),
 ("On veut préparer 500 mL d’une solution de soude de pH = 12.\n1) Concentration de la solution.\n2) Masse de soude (NaOH, M = 40 g/mol) à dissoudre.\n3) Écrire l’équation de dissolution et l’électroneutralité de la solution.",
  "1) [OH⁻] = 10^(pH − 14) = 10⁻² mol/L = C.\n2) n = 10⁻² × 0,5 = 5 × 10⁻³ mol ⇒ m = 0,2 g.\n3) NaOH → Na⁺ + OH⁻ ; [Na⁺] + [H₃O⁺] = [OH⁻]."),
 ("Une solution contient du chlorure de sodium à 0,01 mol/L et de l’acide chlorhydrique à 0,02 mol/L.\n1) Inventaire des espèces chimiques présentes et calcul de leurs concentrations.\n2) Vérifier l’électroneutralité.\n3) pH de la solution.",
  "1) H₃O⁺ : 0,02 mol/L ; Cl⁻ : 0,01 + 0,02 = 0,03 mol/L ; Na⁺ : 0,01 mol/L ; OH⁻ : 10⁻¹⁴/0,02 = 5 × 10⁻¹³ mol/L (négligeable) ; H₂O.\n2) [H₃O⁺] + [Na⁺] = 0,03 = [Cl⁻] + [OH⁻] (≈ 0,03).\n3) pH = −log 0,02 ≈ 1,7."),
],
"Chimie – Chapitre VIII : Couples acide/base, Ka et pKa": [
 ("On prépare une solution d’acide propanoïque à 0,05 mol/L (pKa = 4,9).\n1) Écrire l’équation de sa réaction avec l’eau.\n2) Montrer que [H₃O⁺] vérifie [H₃O⁺]²/(C − [H₃O⁺]) = Ka ; calculer le pH.\n3) Coefficient d’ionisation α.",
  "1) C₂H₅COOH + H₂O ⇄ C₂H₅COO⁻ + H₃O⁺.\n2) [C₂H₅COO⁻] = [H₃O⁺] (eau négligée) et [C₂H₅COOH] = C − [H₃O⁺] ⇒ Ka = [H₃O⁺]²/(C − [H₃O⁺]) avec Ka = 10⁻⁴·⁹ ≈ 1,26 × 10⁻⁵ ⇒ [H₃O⁺] ≈ 7,9 × 10⁻⁴ mol/L ⇒ pH ≈ 3,1.\n3) α = 7,9 × 10⁻⁴/0,05 ≈ 1,6 % : acide faible."),
 ("Une solution de méthylamine CH₃NH₂ a une concentration de 0,1 mol/L (pKa(CH₃NH₃⁺/CH₃NH₂) = 10,6). Son pH vaut 11,8.\n1) Écrire l’équation de la réaction de la méthylamine avec l’eau.\n2) Calculer [OH⁻], [CH₃NH₃⁺] et [CH₃NH₂]. La méthylamine est-elle une base forte ?\n3) Vérifier la valeur du pKa.",
  "1) CH₃NH₂ + H₂O ⇄ CH₃NH₃⁺ + OH⁻.\n2) [OH⁻] = 10^(11,8 − 14) ≈ 6,3 × 10⁻³ mol/L = [CH₃NH₃⁺] ; [CH₃NH₂] ≈ 0,1 − 0,0063 ≈ 9,4 × 10⁻² mol/L. [OH⁻] < C : base faible (α ≈ 6 %).\n3) pKa = pH − log([CH₃NH₂]/[CH₃NH₃⁺]) = 11,8 − log(0,094/0,0063) ≈ 11,8 − 1,17 ≈ 10,6."),
 ("L’acide benzoïque C₆H₅COOH a un pKa de 4,2.\n1) Tracer le diagramme de prédominance du couple C₆H₅COOH/C₆H₅COO⁻.\n2) Quelle espèce prédomine à pH = 2 ; à pH = 4,2 ; à pH = 7 ?\n3) Calculer le rapport [C₆H₅COO⁻]/[C₆H₅COOH] à pH = 2 et à pH = 7, puis le pourcentage de l’espèce prédominante.",
  "1) pH < 4,2 : C₆H₅COOH prédomine ; pH > 4,2 : C₆H₅COO⁻ prédomine.\n2) pH = 2 : C₆H₅COOH ; pH = 4,2 : les deux formes en même concentration ; pH = 7 : C₆H₅COO⁻.\n3) pH = 2 : rapport = 10^(2 − 4,2) ≈ 6,3 × 10⁻³ ⇒ C₆H₅COOH ≈ 99,4 % ; pH = 7 : rapport = 10^(2,8) ≈ 631 ⇒ C₆H₅COO⁻ ≈ 99,8 %."),
 ("On mélange une solution d’acide méthanoïque (HCOOH/HCOO⁻ : pKa₁ = 3,8) et une solution d’ammoniac (NH₄⁺/NH₃ : pKa₂ = 9,2).\n1) Écrire l’équation de la réaction acido-basique qui se produit.\n2) Calculer sa constante K = 10^(pKa₂ − pKa₁). La réaction est-elle pratiquement totale ?\n3) Classer les deux acides et les deux bases par force croissante.",
  "1) HCOOH + NH₃ → HCOO⁻ + NH₄⁺.\n2) K = 10^(9,2 − 3,8) = 10^5,4 ≈ 2,5 × 10⁵ > 10⁴ : réaction pratiquement totale.\n3) Acides : NH₄⁺ < HCOOH ; bases : HCOO⁻ < NH₃."),
],
"Chimie – Chapitre IX : Dosages acido-basiques et solutions tampons": [
 ("On dose 20 mL d’une solution d’ammoniac par l’acide chlorhydrique à 0,1 mol/L ; l’équivalence est obtenue pour 15 mL (pKa(NH₄⁺/NH₃) = 9,2).\n1) Écrire l’équation de la réaction de dosage.\n2) Concentration de l’ammoniac.\n3) pH à la demi-équivalence ; le pH à l’équivalence est-il inférieur ou supérieur à 7 ? Indicateur coloré adapté.",
  "1) NH₃ + H₃O⁺ → NH₄⁺ + H₂O.\n2) C_b = 0,1 × 15/20 = 0,075 mol/L.\n3) À V = 7,5 mL : pH = pKa = 9,2 ; à l’équivalence la solution contient NH₄⁺ (acide faible) : pH_E < 7 ; indicateur : rouge de méthyle (4,2 – 6,3)."),
 ("On ajoute progressivement de la soude à 0,1 mol/L à 20 mL d’acide chlorhydrique à 0,1 mol/L.\nCalculer le pH du mélange après addition de : a) 10 mL ; b) 20 mL ; c) 25 mL de soude.",
  "a) n(H₃O⁺) restant = 2 × 10⁻³ − 10⁻³ = 10⁻³ mol dans 30 mL ⇒ [H₃O⁺] ≈ 3,3 × 10⁻² mol/L ⇒ pH ≈ 1,5.\nb) Équivalence (n_a = n_b) : solution neutre, pH = 7.\nc) n(OH⁻) en excès = 2,5 × 10⁻³ − 2 × 10⁻³ = 5 × 10⁻⁴ mol dans 45 mL ⇒ [OH⁻] ≈ 1,1 × 10⁻² mol/L ⇒ pH ≈ 12,0."),
 ("On dose 20 mL d’une solution d’un acide AH par la soude à 0,1 mol/L ; l’équivalence est obtenue pour 10 mL. Le pH initial de la solution d’acide est 3,0.\n1) Concentration de l’acide. Montrer qu’il est faible.\n2) Calculer son Ka et son pKa à partir du pH initial.\n3) Quelle valeur de pH doit-on lire à la demi-équivalence ? Quel indicateur choisir ?",
  "1) C_a = 0,1 × 10/20 = 0,05 mol/L ; [H₃O⁺] = 10⁻³ < 0,05 : acide faible.\n2) Ka = (10⁻³)²/(0,05 − 10⁻³) ≈ 2,0 × 10⁻⁵ ⇒ pKa ≈ 4,7.\n3) À V = 5 mL : pH = pKa ≈ 4,7 ; pH_E > 7 : phénolphtaléine."),
 ("On veut préparer 100 mL d’une solution tampon de pH = 9,2 en mélangeant un volume V₁ de chlorure d’ammonium à 0,1 mol/L et un volume V₂ de soude à 0,1 mol/L (pKa(NH₄⁺/NH₃) = 9,2).\n1) Écrire l’équation de la réaction entre NH₄⁺ et OH⁻.\n2) Quelle condition doivent vérifier [NH₄⁺] et [NH₃] ? En déduire V₁ et V₂.\n3) Propriétés de la solution obtenue.",
  "1) NH₄⁺ + OH⁻ → NH₃ + H₂O.\n2) pH = pKa ⇔ [NH₃] = [NH₄⁺] : n(OH⁻) = n₀(NH₄⁺)/2 ⇒ V₂ = V₁/2 ; V₁ + V₂ = 100 mL ⇒ V₁ ≈ 66,7 mL et V₂ ≈ 33,3 mL.\n3) Son pH varie peu par dilution ou par addition modérée d’un acide ou d’une base."),
],
}


def _apply_extra(series, extra):
    for t, items in extra.items():
        lst = series[t]
        i = next((j for j, e in enumerate(lst) if e["k"] == "int"), len(lst))
        series[t] = lst[:i] + [dict(k="extra", src="", q=q, a=a) for q, a in items] + lst[i:]


_apply_extra(SERIES, EXTRA)
