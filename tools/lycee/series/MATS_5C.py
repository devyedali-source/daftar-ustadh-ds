# Série d'exercices de fin de chapitre — Mathématiques 5C.
# k = "book" : exercice du manuel (src = page et numéro) ; "extra" : exercice du même type ; "int" : situation d'intégration.
SERIES = {}

SERIES["Chapitre 1 : Calcul dans ℝ"] = [
 {"k": "book", "src": "p. 14, ex. 8", "q": "a) Décomposer 84 et 630 en produits de facteurs premiers.\nb) En déduire PGCD(84 ; 630).\nc) En déduire la forme irréductible de 84/630.",
  "a": "a) 84 = 2² × 3 × 7 ; 630 = 2 × 3² × 5 × 7.\nb) PGCD = 2 × 3 × 7 = 42.\nc) 84/630 = (84 ÷ 42)/(630 ÷ 42) = 2/15."},
 {"k": "book", "src": "p. 14, ex. 9", "q": "1) Décomposer 1624 en produit de facteurs premiers.\n2) Écrire sous forme irréductible A = 1624/70.\n3) a) Trouver PPCM(1624 ; 70). b) En déduire la valeur exacte de B = −3/1624 + 4/70.\n4) Écrire √1624 sous la forme a√b.",
  "a": "1) 1624 = 2³ × 7 × 29.\n2) 70 = 2 × 5 × 7, PGCD = 14 : A = 116/5.\n3) a) PPCM = 2³ × 5 × 7 × 29 = 8120. b) B = (−3 × 5 + 4 × 116)/8120 = 449/8120 (449 est premier : fraction irréductible).\n4) √1624 = √(4 × 406) = 2√406."},
 {"k": "book", "src": "p. 14, ex. 16", "q": "1) Montrer que x² − 2x − 3 = (x + 1)(x − 3) et x² − 6x + 5 = (x − 1)(x − 5).\n2) Trouver trois entiers consécutifs qui sont les mesures des côtés d’un triangle rectangle.",
  "a": "1) En développant : (x + 1)(x − 3) = x² − 3x + x − 3 = x² − 2x − 3 ; (x − 1)(x − 5) = x² − 6x + 5.\n2) Côtés n, n + 1, n + 2 (hypoténuse n + 2) : n² + (n + 1)² = (n + 2)² ⇔ n² − 2n − 3 = 0 ⇔ (n + 1)(n − 3) = 0 ⇔ n = 3. Les côtés sont 3, 4 et 5."},
 {"k": "book", "src": "p. 14, ex. 17", "q": "Trouver deux réels dont la somme est 22 et la différence de leurs carrés est 88.",
  "a": "x + y = 22 et x² − y² = (x − y)(x + y) = 88 ⇒ x − y = 4. Donc x = 13 et y = 9."},
 {"k": "book", "src": "p. 15, ex. 20", "q": "A = (3x² + 5x + 2)/(x² − 4) pour x ≠ ±2 (forme 1).\n1) Montrer que A = 3 + (5x + 14)/(x² − 4) (forme 2).\n2) En choisissant la bonne écriture, résoudre A = 2/(x² − 4).",
  "a": "1) 3 + (5x + 14)/(x² − 4) = (3x² − 12 + 5x + 14)/(x² − 4) = (3x² + 5x + 2)/(x² − 4).\n2) Forme 1 : 3x² + 5x + 2 = 2 ⇔ x(3x + 5) = 0 ⇔ x = 0 ou x = −5/3 (valeurs autorisées). S = {−5/3 ; 0}."},
 {"k": "book", "src": "p. 15, ex. 30", "q": "Le nombre d’or est φ = (1 + √5)/2.\na) Comparer φ − 1 et 1/φ.\nb) Montrer que φ est solution de x² = x + 1, puis calculer φ².\nc) Montrer que pour tout entier n, φⁿ⁺² = φⁿ⁺¹ + φⁿ.\nd) Calculer φ³ et φ⁴.",
  "a": "a) φ − 1 = (√5 − 1)/2 et 1/φ = 2/(1 + √5) = 2(√5 − 1)/4 = (√5 − 1)/2 : ils sont égaux.\nb) φ² = (6 + 2√5)/4 = (3 + √5)/2 = φ + 1.\nc) On multiplie φ² = φ + 1 par φⁿ.\nd) φ³ = φ² + φ = 2φ + 1 = 2 + √5 ; φ⁴ = φ³ + φ² = 3φ + 2 = (7 + 3√5)/2."},
 {"k": "book", "src": "p. 15, ex. 38", "q": "Écrire sous forme d’intervalles ou de réunion d’intervalles l’ensemble des réels x tels que : a) x ≤ 3 et x > −1 ; b) x ≥ 2 ou x < 1 ; c) x ≤ 1/2 et x > −1 ; d) x ∈ ℝ ∖ {−√2 ; √2}.",
  "a": "a) ]−1 ; 3]. b) ]−∞ ; 1[ ∪ [2 ; +∞[. c) ]−1 ; 1/2]. d) ]−∞ ; −√2[ ∪ ]−√2 ; √2[ ∪ ]√2 ; +∞[."},
 {"k": "int", "src": "", "q": "Un imprimeur fabrique une affiche « rectangle d’or » : le rapport longueur/largeur vaut φ = (1 + √5)/2.\n1) La largeur est 60 cm. Donner la valeur exacte de la longueur L, puis une valeur approchée sachant que 2,236 < √5 < 2,237.\n2) On découpe dans l’affiche un carré de côté 60 cm. Montrer que le rectangle restant est encore un rectangle d’or.",
  "a": "1) L = 60φ = 30(1 + √5) ; 30 × 3,236 < L < 30 × 3,237, soit 97,08 < L < 97,11 cm.\n2) Le rectangle restant mesure 60 cm sur L − 60 = 60(φ − 1) = 60/φ. Son rapport est 60 ÷ (60/φ) = φ : c’est un rectangle d’or."},
]

SERIES["Chapitre 2 : Polynômes"] = [
 {"k": "book", "src": "p. 24, ex. 1", "q": "Déterminer les réels a, b, c tels que K(x) = (−4x² + 3x − 12)/((x + 1)(x − 2)) = a + b/(x + 1) + c/(x − 2).",
  "a": "(x + 1)(x − 2) = x² − x − 2 et −4x² + 3x − 12 = −4(x² − x − 2) − x − 20 : a = −4.\n(−x − 20)/((x + 1)(x − 2)) = b/(x + 1) + c/(x − 2) avec −x − 20 = b(x − 2) + c(x + 1) : x = −1 ⇒ −19 = −3b ⇒ b = 19/3 ; x = 2 ⇒ −22 = 3c ⇒ c = −22/3.\nVérification en x = 0 : K(0) = 6 et −4 + 19/3 + 11/3 = 6."},
 {"k": "book", "src": "p. 24, ex. 2", "q": "On donne 5,23 < x < 5,24, y = (7x + 3)/(9 − x) et z = (2x² − 3x + 8)/(x − 3).\nÉcrire y = a + b/(9 − x) et z = ax + b + c/(x − 3), puis encadrer y et z.",
  "a": "7x + 3 = −7(9 − x) + 66 : y = −7 + 66/(9 − x). 3,76 < 9 − x < 3,77 ⇒ 17,50 < 66/(9 − x) < 17,56 ⇒ 10,50 < y < 10,56.\n2x² − 3x + 8 = (x − 3)(2x + 3) + 17 : z = 2x + 3 + 17/(x − 3). 13,46 < 2x + 3 < 13,48 et 2,23 < x − 3 < 2,24 ⇒ 7,58 < 17/(x − 3) < 7,63 ⇒ 21,04 < z < 21,11."},
 {"k": "book", "src": "p. 24, ex. 4", "q": "f(x) = x³ − 3x + 2. 1) Montrer que f(1) = 0 puis factoriser f(x). 2) Résoudre f(x) ≤ 0.",
  "a": "1) f(1) = 1 − 3 + 2 = 0 ; f(x) = (x − 1)(x² + x − 2) = (x − 1)²(x + 2).\n2) (x − 1)² ≥ 0 : f(x) ≤ 0 ⇔ x + 2 ≤ 0 ou x = 1. S = ]−∞ ; −2] ∪ {1}."},
 {"k": "book", "src": "p. 24, ex. 5", "q": "P(x) = x³ − x² − 3x + 3. 1) Calculer P(1). 2) Factoriser P(x). 3) Résoudre P(x) = 0 puis P(x) ≤ 0.",
  "a": "1) P(1) = 1 − 1 − 3 + 3 = 0.\n2) P(x) = x²(x − 1) − 3(x − 1) = (x − 1)(x² − 3) = (x − 1)(x − √3)(x + √3).\n3) S = {−√3 ; 1 ; √3}. Tableau de signes : P(x) ≤ 0 ⇔ x ∈ ]−∞ ; −√3] ∪ [1 ; √3]."},
 {"k": "book", "src": "p. 24, ex. 6", "q": "Reprendre les questions précédentes avec P(x) = x³ + 8x − 9.",
  "a": "P(1) = 0 ; P(x) = (x − 1)(x² + x + 9). Pour x² + x + 9, Δ = 1 − 36 < 0 : il est toujours positif. P(x) = 0 ⇔ x = 1 ; P(x) ≤ 0 ⇔ x ≤ 1."},
 {"k": "book", "src": "p. 24, ex. 9", "q": "f(x) = x⁴ + 4. En écrivant f(x) = x⁴ + 4x² + 4 − 4x², mettre f(x) sous forme d’un produit de deux polynômes du second degré.",
  "a": "f(x) = (x² + 2)² − (2x)² = (x² − 2x + 2)(x² + 2x + 2)."},
 {"k": "extra", "src": "", "q": "Déterminer le polynôme P du second degré tel que P(0) = 3, P(1) = 2 et P(−1) = 8.",
  "a": "P(x) = ax² + bx + c : c = 3 ; a + b + 3 = 2 et a − b + 3 = 8 ⇒ a + b = −1 et a − b = 5 ⇒ a = 2, b = −3. P(x) = 2x² − 3x + 3."},
 {"k": "int", "src": "", "q": "Un menuisier fabrique une caisse cubique. S’il augmente chaque arête de 2 cm, le volume augmente de 152 cm³.\n1) Montrer que l’arête x vérifie 6x² + 12x − 144 = 0.\n2) Trouver x.",
  "a": "1) (x + 2)³ − x³ = 6x² + 12x + 8 = 152 ⇔ 6x² + 12x − 144 = 0.\n2) x² + 2x − 24 = 0 ⇔ (x − 4)(x + 6) = 0 ; x > 0 donc x = 4 cm."},
]

SERIES["Chapitre 2 (suite) : Courbes algébriques du second degré"] = [
 {"k": "book", "src": "p. 24, ex. 12 (1 et 7)", "q": "Identifier la conique et donner ses caractéristiques : 1) 4x² + 9y² − 36 = 0 ; 7) x² + y² − 2x + 4y + 1 = 0.",
  "a": "1) x²/9 + y²/4 = 1 : ellipse de centre O, demi-axes 3 et 2, sommets (±3 ; 0) et (0 ; ±2).\n7) (x − 1)² + (y + 2)² = 4 : cercle de centre (1 ; −2) et de rayon 2."},
 {"k": "book", "src": "p. 24, ex. 12 (5)", "q": "Identifier : 9x² + 4y² − 36x + 8y + 4 = 0.",
  "a": "9(x − 2)² − 36 + 4(y + 1)² − 4 + 4 = 0 ⇔ 9(x − 2)² + 4(y + 1)² = 36 ⇔ (x − 2)²/4 + (y + 1)²/9 = 1 : ellipse de centre (2 ; −1), demi-axes 2 (horizontal) et 3 (vertical) ; sommets (0 ; −1), (4 ; −1), (2 ; 2), (2 ; −4)."},
 {"k": "book", "src": "p. 24, ex. 12 (9, 12, 13)", "q": "Identifier : 9) 4y² − 24y + x + 36 = 0 ; 12) x² + 6x + y = 0 ; 13) 2x² − y − 4 = 0.",
  "a": "9) 4(y − 3)² + x = 0 ⇔ x = −4(y − 3)² : parabole de sommet (0 ; 3), d’axe y = 3, tournée vers les x négatifs.\n12) y = −(x + 3)² + 9 : parabole de sommet (−3 ; 9), d’axe x = −3, tournée vers le bas.\n13) y = 2x² − 4 : parabole de sommet (0 ; −4), d’axe (Oy), tournée vers le haut."},
 {"k": "book", "src": "p. 24, ex. 12 (4)", "q": "Identifier : 9x² − y² + 18 = 0.",
  "a": "y² − 9x² = 18 ⇔ y²/18 − x²/2 = 1 : hyperbole de centre O, sommets (0 ; 3√2) et (0 ; −3√2), asymptotes y = 3x et y = −3x."},
 {"k": "book", "src": "p. 24, ex. 12 (2, 3, 18)", "q": "Identifier (coniques dégénérées) : 2) x² + y² + 4y + 5 = 0 ; 3) x² − y² − 4y − 4 = 0 ; 18) x² + y² + 4x + 9 = 0.",
  "a": "2) x² + (y + 2)² = −1 : ensemble vide.\n3) x² − (y + 2)² = 0 ⇔ (x − y − 2)(x + y + 2) = 0 : réunion des deux droites y = x − 2 et y = −x − 2.\n18) (x + 2)² + y² = −5 : ensemble vide."},
 {"k": "book", "src": "p. 24, ex. 12 (16, 17)", "q": "Identifier : 16) x² + y² + 4x − 6y − 17 = 0 ; 17) x² + y² + 4x + 6y − 13 = 0.",
  "a": "16) (x + 2)² + (y − 3)² = 30 : cercle de centre (−2 ; 3), rayon √30.\n17) (x + 2)² + (y + 3)² = 26 : cercle de centre (−2 ; −3), rayon √26."},
 {"k": "extra", "src": "", "q": "Donner l’équation développée du cercle de centre Ω(1 ; 2) passant par A(4 ; 6).",
  "a": "r = ΩA = √(9 + 16) = 5 : (x − 1)² + (y − 2)² = 25 ⇔ x² + y² − 2x − 4y − 20 = 0."},
 {"k": "int", "src": "", "q": "L’entrée d’un hangar a la forme d’une arche parabolique de 20 m de large au sol et de 10 m de haut. On prend l’origine au milieu du sol.\n1) Montrer que l’arche a pour équation y = −x²/10 + 10.\n2) Un camion de 4 m de large et 9 m de haut peut-il passer en restant au milieu ?",
  "a": "1) y = ax² + 10 avec y = 0 pour x = 10 : 100a + 10 = 0 ⇒ a = −1/10.\n2) Aux bords du camion (x = ±2) : y = −0,4 + 10 = 9,6 m > 9 m. Le camion passe."},
]

SERIES["Chapitre 3 : Calcul vectoriel"] = [
 {"k": "book", "src": "p. 32, ex. 2", "q": "ABC est un triangle ; P et Q sont définis par 3PA⃗ − 2BC⃗ = 4BP⃗ et 2QA⃗ + (1/3)BC⃗ − 4BQ⃗ = 0⃗. Déterminer les coordonnées de P et Q dans le repère (B ; BA⃗ ; BC⃗).",
  "a": "PA⃗ = BA⃗ − BP⃗ : 3BA⃗ − 3BP⃗ − 2BC⃗ = 4BP⃗ ⇒ BP⃗ = (3/7)BA⃗ − (2/7)BC⃗ : P(3/7 ; −2/7).\nQA⃗ = BA⃗ − BQ⃗ : 2BA⃗ − 2BQ⃗ + (1/3)BC⃗ − 4BQ⃗ = 0⃗ ⇒ BQ⃗ = (1/3)BA⃗ + (1/18)BC⃗ : Q(1/3 ; 1/18)."},
 {"k": "book", "src": "p. 32, ex. 4", "q": "ABCD est un quadrilatère ; I, J, K, L, M, N sont les milieux respectifs de [AB], [BC], [CD], [DA], [AC], [BD].\n1) Démontrer que [IK], [JL] et [MN] ont le même milieu G.\n2) Démontrer que GA⃗ + GB⃗ + GC⃗ + GD⃗ = 0⃗.",
  "a": "1) Pour une origine O : OI⃗ = (OA⃗ + OB⃗)/2 et OK⃗ = (OC⃗ + OD⃗)/2, donc le milieu de [IK] vérifie OG⃗ = (OA⃗ + OB⃗ + OC⃗ + OD⃗)/4. On obtient la même expression pour [JL] et pour [MN] : les trois segments ont le même milieu G.\n2) En prenant O = G : GA⃗ + GB⃗ + GC⃗ + GD⃗ = 4GG⃗ = 0⃗."},
 {"k": "book", "src": "p. 32, ex. 7", "q": "ABCD est un parallélogramme, I le milieu de [BC] et E le point d’intersection de (AI) et (CD). Montrer que C est le milieu de [DE].",
  "a": "La symétrie de centre I échange B et C ; elle transforme la droite (AB) en la parallèle à (AB) passant par C, c’est-à-dire (CD), et laisse (AI) invariante. Donc l’image de A est E : CE⃗ = −BA⃗ = AB⃗ = DC⃗. Ainsi C est le milieu de [DE]."},
 {"k": "book", "src": "p. 32, ex. 8", "q": "u⃗ et v⃗ sont deux vecteurs et w⃗ = 2u⃗ − 3v⃗.\n1) Montrer que ‖w⃗‖ ≤ 2‖u⃗‖ + 3‖v⃗‖.\n2) On suppose u⃗ et v⃗ colinéaires. Montrer que u⃗, v⃗ et w⃗ sont colinéaires.",
  "a": "1) Inégalité triangulaire : ‖2u⃗ + (−3v⃗)‖ ≤ ‖2u⃗‖ + ‖−3v⃗‖ = 2‖u⃗‖ + 3‖v⃗‖.\n2) Si u⃗ ≠ 0⃗, v⃗ = ku⃗ et w⃗ = (2 − 3k)u⃗ : les trois sont colinéaires. Si u⃗ = 0⃗, w⃗ = −3v⃗."},
 {"k": "book", "src": "p. 32, ex. 9 (2°)", "q": "ABC est un triangle ; E, F, D sont définis par AE⃗ = 2AB⃗, AF⃗ = 3AC⃗ et AD⃗ = AE⃗ + AF⃗. K est le point d’intersection de (BC) et (AD). Montrer que AD⃗ = 5AK⃗.",
  "a": "AD⃗ = 2AB⃗ + 3AC⃗. K ∈ (AD) : AK⃗ = tAD⃗ = 2tAB⃗ + 3tAC⃗. K ∈ (BC) ⇔ la somme des coefficients vaut 1 : 5t = 1, t = 1/5. Donc AD⃗ = 5AK⃗."},
 {"k": "book", "src": "p. 32, ex. 13", "q": "Dans une base orthonormée, u⃗(3 ; −5). Donner la norme de u⃗ et les coordonnées de son vecteur unitaire associé.",
  "a": "‖u⃗‖ = √(9 + 25) = √34. Vecteur unitaire : (3/√34 ; −5/√34) = (3√34/34 ; −5√34/34)."},
 {"k": "book", "src": "p. 32, ex. 14 (partie I)", "q": "ABCD est un rectangle (AB = 7, BC = 4). E, F, G, H sont tels que AE⃗ = (1/7)AB⃗ ; BF⃗ = (1/4)BC⃗ ; GD⃗ = (6/7)CD⃗ ; DH⃗ = (1/3)HA⃗.\nDans le repère (A ; AB⃗ ; AD⃗), donner les coordonnées de E, F, G, H, puis celles de EF⃗ et HG⃗. Conclure.",
  "a": "A(0 ; 0), B(1 ; 0), C(1 ; 1), D(0 ; 1). E(1/7 ; 0) ; F(1 ; 1/4) ; GD⃗ = (6/7)CD⃗ = (−6/7 ; 0) donc G(6/7 ; 1) ; H(0 ; h) avec h − 1 = −h/3 ⇒ h = 3/4, H(0 ; 3/4).\nEF⃗(6/7 ; 1/4) et HG⃗(6/7 ; 1/4) : EF⃗ = HG⃗, donc EFGH est un parallélogramme."},
 {"k": "int", "src": "", "q": "Un bateau quitte le port O. Dans un repère orthonormé (unité : 1 km), il parcourt le vecteur a⃗(3 ; 4) puis le vecteur b⃗(5 ; −2).\n1) Quelle est sa position finale P ?\n2) À quelle distance du port se trouve-t-il ?\n3) Quel vecteur doit-il suivre pour rentrer directement ?",
  "a": "1) OP⃗ = a⃗ + b⃗ = (8 ; 2) : P(8 ; 2).\n2) OP = √(64 + 4) = 2√17 ≈ 8,25 km.\n3) PO⃗ = −OP⃗ = (−8 ; −2)."},
]

SERIES["Chapitre 4 : Géométrie analytique"] = [
 {"k": "book", "src": "p. 43, ex. 6", "q": "Repère orthonormé (O ; OI⃗ ; OJ⃗).\n1) Déterminer l’ensemble E d’équation : a) x − a = 0 ; b) y − a = 0 ; c) y² − x² = 0 ; d) x² + y² − 2x + 4y + 1 = 0.\n2) a) Équation réduite de (IJ). b) D : y = x. Montrer que D est la médiatrice de [IJ].",
  "a": "1) a) droite parallèle à (Oy) ; b) droite parallèle à (Ox) ; c) (y − x)(y + x) = 0 : les deux droites y = x et y = −x ; d) (x − 1)² + (y + 2)² = 4 : cercle de centre (1 ; −2), rayon 2.\n2) a) I(1 ; 0), J(0 ; 1) : y = −x + 1. b) Le milieu (1/2 ; 1/2) de [IJ] est sur D et le vecteur directeur (1 ; 1) de D est orthogonal à IJ⃗(−1 ; 1) : D est la médiatrice."},
 {"k": "book", "src": "p. 43, ex. 7", "q": "Donner une représentation paramétrique de la droite D(A ; u⃗) avec A(−5 ; 7) et u⃗(2 ; −4).",
  "a": "x = −5 + 2t et y = 7 − 4t, t ∈ ℝ."},
 {"k": "book", "src": "p. 43, ex. 8", "q": "(D) : −4x − 7y + 3 = 0 ; (D′) : 12x + 21y − 5 = 0 ; (D″) : 7x − 4y + 1 = 0.\n1) Donner des vecteurs normaux n⃗, n⃗′, n⃗″. 2) Montrer que (D) // (D′) et (D) ⊥ (D″).",
  "a": "1) n⃗(−4 ; −7), n⃗′(12 ; 21), n⃗″(7 ; −4).\n2) n⃗′ = −3n⃗ : normaux colinéaires, (D) // (D′). n⃗ · n⃗″ = −28 + 28 = 0 : (D) ⊥ (D″)."},
 {"k": "book", "src": "p. 43, ex. 9", "q": "u⃗ = 2i⃗ et v⃗ = i⃗ + j⃗.\n1) Coordonnées de u⃗ et v⃗, det(u⃗ ; v⃗) ; (u⃗ ; v⃗) est-elle une base ?\n2) Repère orthonormé : Γ est l’ensemble des points tels que x² + y² − 2x − 3 = 0. Déterminer Γ et son équation dans (Ω ; i⃗ ; j⃗) où Ω(1 ; 0).",
  "a": "1) u⃗(2 ; 0), v⃗(1 ; 1) ; det = 2 × 1 − 0 × 1 = 2 ≠ 0 : c’est une base.\n2) (x − 1)² + y² = 4 : cercle de centre Ω(1 ; 0), rayon 2 ; dans (Ω ; i⃗ ; j⃗) : X² + Y² = 4."},
 {"k": "book", "src": "p. 43, ex. 10", "q": "u⃗(6 ; −5), v⃗(4 ; 3), A(−3 ; 7), B(−8 ; −2).\n1) Montrer que (u⃗ ; v⃗) est une base. 2) Coordonnées de i⃗ et j⃗ dans (u⃗ ; v⃗). 3) Coordonnées de A dans (B ; u⃗ ; v⃗) et de B dans (A ; u⃗ ; v⃗).",
  "a": "1) det = 18 + 20 = 38 ≠ 0.\n2) 3u⃗ + 5v⃗ = 38i⃗ ⇒ i⃗ = (3/38)u⃗ + (5/38)v⃗ ; −4u⃗ + 6v⃗ = 38j⃗ ⇒ j⃗ = (−2/19)u⃗ + (3/19)v⃗.\n3) BA⃗(5 ; 9) = au⃗ + bv⃗ : 6a + 4b = 5 et −5a + 3b = 9 ⇒ a = −21/38, b = 79/38 : A(−21/38 ; 79/38) dans (B ; u⃗ ; v⃗). Et AB⃗ = −BA⃗ : B(21/38 ; −79/38) dans (A ; u⃗ ; v⃗)."},
 {"k": "book", "src": "p. 43, ex. 12", "q": "ABC est un triangle ; AI⃗ = (2/5)AB⃗, BJ⃗ = (2/5)BC⃗, CK⃗ = (2/5)CA⃗.\na) Montrer que AI⃗ + BJ⃗ + CK⃗ = 0⃗. b) En déduire que ABC et IJK ont le même centre de gravité.",
  "a": "a) AI⃗ + BJ⃗ + CK⃗ = (2/5)(AB⃗ + BC⃗ + CA⃗) = (2/5)AA⃗ = 0⃗.\nb) Si G est le centre de gravité de ABC : GI⃗ + GJ⃗ + GK⃗ = (GA⃗ + GB⃗ + GC⃗) + (AI⃗ + BJ⃗ + CK⃗) = 0⃗ : G est aussi le centre de gravité de IJK."},
 {"k": "extra", "src": "", "q": "A(1 ; 1), B(3 ; 4), C(7 ; 10). Les points A, B, C sont-ils alignés ?",
  "a": "AB⃗(2 ; 3), AC⃗(6 ; 9) ; det = 2 × 9 − 3 × 6 = 0 : oui, ils sont alignés (AC⃗ = 3AB⃗)."},
 {"k": "int", "src": "", "q": "Repère orthonormé (unité 1 km). Deux villages sont en A(0 ; 0) et B(4 ; 2). Une route a pour équation x + 2y − 8 = 0. On veut construire sur cette route une station de pompage à égale distance des deux villages.\n1) Donner une équation de la médiatrice de [AB].\n2) Déterminer la position de la station et vérifier les distances.",
  "a": "1) Milieu (2 ; 1), AB⃗(4 ; 2) normal : 4(x − 2) + 2(y − 1) = 0 ⇔ 2x + y − 5 = 0.\n2) x + 2y = 8 et 2x + y = 5 ⇒ x = 2/3, y = 11/3. Distances au carré : (2/3)² + (11/3)² = 125/9 et (−10/3)² + (5/3)² = 125/9 ; chacune vaut 5√5/3 ≈ 3,73 km."},
]

SERIES["Chapitre 5 : Équations et systèmes"] = [
 {"k": "book", "src": "p. 55, ex. 8", "q": "(E) : x⁴ − 5x³ + 8x² − 5x + 1 = 0.\n1) Montrer que (E) ⇔ X = x + 1/x et X² − 5X + 6 = 0.\n2) Résoudre (E) dans ℝ.",
  "a": "1) 0 n’est pas solution ; on divise par x² : (x² + 1/x²) − 5(x + 1/x) + 8 = 0. Avec X = x + 1/x, x² + 1/x² = X² − 2, d’où X² − 5X + 6 = 0.\n2) X = 2 ou X = 3. x + 1/x = 2 ⇔ (x − 1)² = 0 ⇔ x = 1 ; x + 1/x = 3 ⇔ x² − 3x + 1 = 0 ⇔ x = (3 ± √5)/2. S = {1 ; (3 − √5)/2 ; (3 + √5)/2}."},
 {"k": "book", "src": "p. 55, ex. 9", "q": "Résoudre dans ℝ² : 1) 3x + 2y = 2 et 4x − 5y = 6 ; 2) 3x − 6y = 1 et 4x − 8y = 3 ; 3) 2x − 6y = 8 et 3x − 9y = 12.",
  "a": "1) Δ = −15 − 8 = −23 ; x = (−10 − 12)/(−23) = 22/23 ; y = (18 − 8)/(−23) = −10/23.\n2) Δ = 0 ; le système équivaut à x − 2y = 1/3 et x − 2y = 3/4 : incompatible, S = ∅.\n3) Les deux équations équivalent à x − 3y = 4 : infinité de solutions S = {(4 + 3y ; y), y ∈ ℝ}."},
 {"k": "book", "src": "p. 55, ex. 12", "q": "Résoudre dans ℝ³ : 1) x + y + z = 1 ; 3x + 2y + 4z = 5 ; −2x − 5y + 2z = 6.\n2) x + y + z = 12 ; 3x − 2y + 3z = 12 ; 5x − y + z = 12.",
  "a": "1) z = 1 − x − y ; la 2e donne −x − 2y = 1, la 3e −4x − 7y = 4. Donc x = −1 − 2y et 4 + 8y − 7y = 4 ⇒ y = 0, x = −1, z = 2. S = {(−1 ; 0 ; 2)}.\n2) z = 12 − x − y ; la 2e donne −5y = −24 ⇒ y = 24/5 ; la 3e donne 4x − 2y = 0 ⇒ x = 12/5 ; z = 24/5. S = {(12/5 ; 24/5 ; 24/5)}."},
 {"k": "book", "src": "p. 55, ex. 13 et 14", "q": "(d₁) : x + y − 2 = 0 ; (d₂) : 3x − y − 1 = 0 ; (d₃) : 2x − 3y + 2 = 0.\n1) Ces droites sont-elles concourantes ?\n2) Quelle valeur donner à m pour que (d₁), (d₂) et (d₃′) : 2x − 3y + m = 0 soient concourantes ?",
  "a": "1) (d₁) ∩ (d₂) : 4x = 3 ⇒ x = 3/4, y = 5/4. Dans (d₃) : 3/2 − 15/4 + 2 = −1/4 ≠ 0 : non concourantes.\n2) Il faut 2(3/4) − 3(5/4) + m = 0 ⇔ m = 9/4."},
 {"k": "book", "src": "p. 55, ex. 6", "q": "Soit m un réel et (Eₘ) : mx² − x + 1 = 0. Déterminer suivant m l’ensemble des solutions.",
  "a": "m = 0 : −x + 1 = 0, S = {1}.\nm ≠ 0 : Δ = 1 − 4m. Si m < 1/4 : deux solutions (1 ± √(1 − 4m))/(2m). Si m = 1/4 : une solution double x = 2. Si m > 1/4 : S = ∅."},
 {"k": "book", "src": "p. 56, ex. 24", "q": "2x² + 3x − 5 = 0 admet-elle deux solutions ? Sans les calculer, donner leur somme S et leur produit P, puis 1/(x′x″), x′² + x″² et 1/x′ + 1/x″.",
  "a": "Δ = 9 + 40 = 49 > 0 : deux solutions. S = −3/2, P = −5/2.\n1/(x′x″) = −2/5 ; x′² + x″² = S² − 2P = 9/4 + 5 = 29/4 ; 1/x′ + 1/x″ = S/P = 3/5.\n(Les solutions sont 1 et −5/2.)"},
 {"k": "book", "src": "p. 56, ex. 26", "q": "Sachant que x³ + y³ = (x + y)(x² − xy + y²), déterminer les couples (x ; y) tels que x³ + y³ = 98 et x + y = 2.",
  "a": "2(x² − xy + y²) = 98 ⇒ (x + y)² − 3xy = 49 ⇒ 4 − 3xy = 49 ⇒ xy = −15. x et y sont racines de X² − 2X − 15 = 0 : 5 et −3. S = {(5 ; −3) ; (−3 ; 5)}."},
 {"k": "book", "src": "p. 56, ex. 30", "q": "E : 2x² − ax − 3a − 6 = 0. Déterminer a pour que E admette 2 comme solution et donner la deuxième solution.",
  "a": "8 − 2a − 3a − 6 = 0 ⇔ a = 2/5. Produit des racines : (−3a − 6)/2 = −18/5, donc la deuxième solution est −18/5 ÷ 2 = −9/5 (vérification : somme 2 − 9/5 = 1/5 = a/2)."},
 {"k": "int", "src": "", "q": "Un terrain rectangulaire mesure 30 m sur 20 m. On aménage une allée de largeur constante x tout autour d’une pelouse centrale rectangulaire d’aire 336 m².\n1) Montrer que x vérifie x² − 25x + 66 = 0.\n2) Calculer la largeur de l’allée.",
  "a": "1) La pelouse mesure (30 − 2x) sur (20 − 2x) : 600 − 100x + 4x² = 336 ⇔ 4x² − 100x + 264 = 0 ⇔ x² − 25x + 66 = 0.\n2) Δ = 625 − 264 = 361 ; x = (25 ± 19)/2 : 3 ou 22. 22 m est impossible (20 − 44 < 0) : l’allée mesure 3 m."},
]

SERIES["Chapitre 5 (suite) : Inéquations"] = [
 {"k": "book", "src": "p. 55, ex. 7", "q": "gₘ(x) = x² + 2x − 2m (m réel non nul).\n1) Discuter suivant m le nombre de solutions de gₘ(x) = 0.\n2) Lorsqu’il y a deux solutions x′ < x″, montrer que si m < 0 alors −2 < x′ < x″ < 0, et si m > 0 alors x′ < −2 < 0 < x″.",
  "a": "1) Δ = 4 + 8m : deux solutions si m > −1/2, une si m = −1/2, aucune si m < −1/2.\n2) Somme −2, produit −2m, et gₘ(−2) = −2m.\nSi −1/2 < m < 0 : produit > 0 et somme < 0, les racines sont négatives ; gₘ(−2) > 0 et −2 est à gauche du sommet (−1) : −2 < x′ < x″ < 0.\nSi m > 0 : produit < 0 donc x′ < 0 < x″ ; gₘ(−2) < 0 donc −2 est entre les racines : x′ < −2 < 0 < x″."},
 {"k": "book", "src": "p. 55, ex. 15", "q": "Forme canonique, racines et signe de : 1) P(x) = (1/2)x² + 5x − 1 ; 2) P(x) = −x² + x − 1 ; 3) P(x) = 3x² + 5x − 1.",
  "a": "1) P(x) = (1/2)(x + 5)² − 27/2 ; racines −5 ± 3√3 ; P < 0 entre les racines, P > 0 à l’extérieur.\n2) P(x) = −(x − 1/2)² − 3/4 < 0 pour tout x : pas de racine.\n3) P(x) = 3(x + 5/6)² − 37/12 ; racines (−5 ± √37)/6 ; P < 0 entre elles, P > 0 à l’extérieur."},
 {"k": "book", "src": "p. 56, ex. 16 (2°)", "q": "P(x) = −2x³ + 7x² − 12x + 9 et a = 3/2. Vérifier que P est factorisable par x − a, factoriser et étudier le signe de P(x).",
  "a": "P(3/2) = −27/4 + 63/4 − 18 + 9 = 0. P(x) = (x − 3/2)(−2x² + 4x − 6) = −(2x − 3)(x² − 2x + 3). x² − 2x + 3 a Δ = −8 < 0, il est toujours positif. P(x) > 0 sur ]−∞ ; 3/2[ et P(x) < 0 sur ]3/2 ; +∞[."},
 {"k": "book", "src": "p. 56, ex. 16 (3°)", "q": "P(x) = 2x³ + 3x² − 12x − 9 et a = −3. Factoriser P(x) et étudier son signe.",
  "a": "P(−3) = −54 + 27 + 36 − 9 = 0. P(x) = (x + 3)(2x² − 3x − 3) ; racines du trinôme (3 ± √33)/4 ≈ −0,69 et 2,19.\nP < 0 sur ]−∞ ; −3[, P > 0 sur ]−3 ; (3 − √33)/4[, P < 0 sur ](3 − √33)/4 ; (3 + √33)/4[, P > 0 sur ](3 + √33)/4 ; +∞[."},
 {"k": "book", "src": "p. 56, ex. 34 et 35", "q": "Déterminer m pour que 1 soit solution de : a) (m + 1)x² − 2mx + 5 = 0 ; b) mx² − (2m + 1)x + 2 = 0. Puis m pour que −1 soit solution de (2m − 1)x² − 2mx + 5 = 0.",
  "a": "a) m + 1 − 2m + 5 = 0 ⇔ m = 6.\nb) m − 2m − 1 + 2 = 0 ⇔ m = 1.\nc) (2m − 1) + 2m + 5 = 0 ⇔ 4m = −4 ⇔ m = −1."},
 {"k": "extra", "src": "", "q": "Résoudre dans ℝ : (2x − 1)/(x + 3) < 1.",
  "a": "x ≠ −3. (2x − 1)/(x + 3) − 1 = (x − 4)/(x + 3) < 0. Tableau de signes : S = ]−3 ; 4[."},
 {"k": "int", "src": "", "q": "Un artisan fabrique x objets par semaine. Le coût est C(x) = x² + 20x + 100 et chaque objet est vendu 45 (en centaines d’UM).\n1) Montrer que le bénéfice est B(x) = −x² + 25x − 100.\n2) Combien d’objets doit-il fabriquer pour ne pas perdre d’argent ?\n3) Pour quel nombre entier d’objets le bénéfice est-il maximal ?",
  "a": "1) B(x) = 45x − (x² + 20x + 100) = −x² + 25x − 100.\n2) B(x) ≥ 0 ⇔ x² − 25x + 100 ≤ 0 ⇔ (x − 5)(x − 20) ≤ 0 ⇔ 5 ≤ x ≤ 20.\n3) B(x) = −(x − 12,5)² + 56,25 : pour un entier, le maximum est atteint en x = 12 ou x = 13, avec B = 56 (soit 5600 UM)."},
]

SERIES["Chapitre 6 : Barycentre"] = [
 {"k": "book", "src": "p. 67, ex. 3 et 4", "q": "Donner les abscisses dans le repère (A ; AB⃗) de : E = bar{(A ; 2), (B ; 3)} ; F = bar{(A ; 2), (B ; 5)} ; G = bar{(A ; −3), (B ; 5)} ; H = bar{(A ; 4), (B ; −1)}.",
  "a": "L’abscisse de bar{(A ; a), (B ; b)} est b/(a + b).\nE : 3/5 ; F : 5/7 ; G : 5/2 ; H : −1/3."},
 {"k": "book", "src": "p. 67, ex. 9", "q": "ABC est un triangle. Construire G = bar{(A ; 3), (B ; 4), (C ; 5)} par la méthode des barycentres partiels.",
  "a": "H = bar{(A ; 3), (B ; 4)} : AH⃗ = (4/7)AB⃗. Par associativité G = bar{(H ; 7), (C ; 5)} : HG⃗ = (5/12)HC⃗."},
 {"k": "book", "src": "p. 67, ex. 10", "q": "ABC et A′B′C′ sont deux triangles de centres de gravité G et G′.\n1) Montrer que AA′⃗ + BB′⃗ + CC′⃗ = 3GG′⃗.\n2) En déduire une condition nécessaire et suffisante pour que G = G′.",
  "a": "1) AA′⃗ = AG⃗ + GG′⃗ + G′A′⃗, de même pour B et C. En sommant : (AG⃗ + BG⃗ + CG⃗) + 3GG′⃗ + (G′A′⃗ + G′B′⃗ + G′C′⃗) = 0⃗ + 3GG′⃗ + 0⃗.\n2) G = G′ ⇔ AA′⃗ + BB′⃗ + CC′⃗ = 0⃗."},
 {"k": "book", "src": "p. 67, ex. 12", "q": "I = bar{(A ; 1), (B ; 2)} ; J = bar{(B ; −1), (C ; 3)} ; K = bar{(A ; 1), (C ; −6)}. Montrer que (IC), (AJ) et (BK) sont concourantes.",
  "a": "Soit G = bar{(A ; 1), (B ; 2), (C ; −6)} (somme −3 ≠ 0).\nG = bar{(I ; 3), (C ; −6)} ∈ (IC).\n(B ; 2), (C ; −6) a pour barycentre J (coefficients de J multipliés par −2) : G = bar{(A ; 1), (J ; −4)} ∈ (AJ).\n(A ; 1), (C ; −6) a pour barycentre K : G = bar{(B ; 2), (K ; −5)} ∈ (BK). Les trois droites passent par G."},
 {"k": "book", "src": "p. 67, ex. 13", "q": "ABC est un triangle de centre de gravité G ; I est le milieu de [BC]. La parallèle à (BC) passant par G coupe (AC) en E. D est tel que AD⃗ = 2AB⃗.\n1) Montrer que E = bar{(A ; 1), (C ; 2)} et B = A∗D.\n2) Montrer que I = bar{(A ; 1), (D ; 1), (C ; 2)}. En déduire que D, I, E sont alignés et préciser la position de I sur (DE).",
  "a": "1) Thalès : AE/AC = AG/AI = 2/3, donc AE⃗ = (2/3)AC⃗ et E = bar{(A ; 1), (C ; 2)}. AD⃗ = 2AB⃗ : B est le milieu de [AD].\n2) bar{(A ; 1), (D ; 1)} = B, donc le barycentre cherché est bar{(B ; 2), (C ; 2)} = I. En regroupant autrement : I = bar{(D ; 1), (E ; 3)}, donc I ∈ (DE) avec DI⃗ = (3/4)DE⃗."},
 {"k": "extra", "src": "", "q": "A(2 ; −1), B(−1 ; 3), C(4 ; 5). Calculer les coordonnées de G = bar{(A ; 1), (B ; 2), (C ; 1)}.",
  "a": "x = (2 − 2 + 4)/4 = 1 ; y = (−1 + 6 + 5)/4 = 5/2. G(1 ; 5/2)."},
 {"k": "int", "src": "", "q": "Trois villages sont placés dans un repère (unité 1 km) : A(0 ; 0) avec 2000 habitants, B(6 ; 0) avec 3000 habitants et C(0 ; 8) avec 5000 habitants. On décide de construire le centre de santé au barycentre des villages pondérés par leur population.\n1) Calculer ses coordonnées.\n2) Calculer sa distance au village le plus peuplé.",
  "a": "1) G = (2000 × 0 + 3000 × 6 + 5000 × 0 ; 2000 × 0 + 3000 × 0 + 5000 × 8)/10 000 = (1,8 ; 4).\n2) GC = √(1,8² + 4²) = √19,24 ≈ 4,39 km."},
]

SERIES["Chapitre 7 : Angles orientés — Trigonométrie"] = [
 {"k": "book", "src": "p. 82, ex. 3", "q": "Résoudre dans ℝ : a) sin(3x + π/3) = sin(2π/3 − x) ; b) sin 3x = cos(x − π/6).",
  "a": "a) 3x + π/3 = 2π/3 − x + 2kπ ⇒ x = π/12 + kπ/2 ; ou 3x + π/3 = π − (2π/3 − x) + 2kπ ⇒ 2x = 2kπ ⇒ x = kπ.\nb) cos(x − π/6) = sin(π/2 − x + π/6) = sin(2π/3 − x). 3x = 2π/3 − x + 2kπ ⇒ x = π/6 + kπ/2 ; ou 3x = π/3 + x + 2kπ ⇒ x = π/6 + kπ (déjà contenu dans la première famille). S = {π/6 + kπ/2, k ∈ ℤ}."},
 {"k": "book", "src": "p. 82, ex. 6 b", "q": "Résoudre dans ℝ : 2cos²x + √3 cos x − 3 = 0.",
  "a": "On pose X = cos x : 2X² + √3X − 3 = 0 ; Δ = 3 + 24 = 27 ; X = (−√3 ± 3√3)/4, soit X = √3/2 ou X = −√3 (impossible car −√3 < −1). cos x = √3/2 ⇔ x = π/6 + 2kπ ou x = −π/6 + 2kπ."},
 {"k": "book", "src": "p. 82, ex. 8", "q": "Exprimer en fonction de cos x et sin x : a) cos(3π + x) ; b) sin(−π − x) ; c) cos(x − π/2) ; d) cos(−x + 5π/2) ; e) sin(11π − x).",
  "a": "a) cos(π + x) = −cos x. b) −sin(π + x) = sin x. c) sin x. d) cos(π/2 − x) = sin x. e) sin(π − x) = sin x."},
 {"k": "book", "src": "p. 82, ex. 9", "q": "Simplifier cos(π/10) + cos(4π/10) + cos(6π/10) + cos(9π/10).",
  "a": "cos(9π/10) = cos(π − π/10) = −cos(π/10) et cos(6π/10) = −cos(4π/10). La somme vaut 0."},
 {"k": "book", "src": "p. 82, ex. 14", "q": "Résoudre : a) cos x = −1/2 ; b) sin(2x − π/2) = −√3/2 ; c) cos x = −1 ; d) 4cos²x − 3 = 0.",
  "a": "a) x = 2π/3 + 2kπ ou x = −2π/3 + 2kπ.\nb) 2x − π/2 = −π/3 + 2kπ ⇒ x = π/12 + kπ ; ou 2x − π/2 = 4π/3 + 2kπ ⇒ x = 11π/12 + kπ.\nc) x = π + 2kπ.\nd) cos x = ±√3/2 ⇔ x = π/6 + kπ ou x = −π/6 + kπ."},
 {"k": "book", "src": "p. 82, ex. 15 et 16", "q": "1) Déterminer α : a) cos α = −√3/2 et sin α = 1/2 ; b) cos α = −√2/2 et sin α = −√2/2.\n2) Exprimer en fonction de tan x : tan(−x) ; tan(π − x) ; tan(π + x) ; tan(π/2 + x) ; tan(π/2 − x).",
  "a": "1) a) α = 5π/6 [2π]. b) α = −3π/4 [2π].\n2) tan(−x) = −tan x ; tan(π − x) = −tan x ; tan(π + x) = tan x ; tan(π/2 + x) = −1/tan x ; tan(π/2 − x) = 1/tan x."},
 {"k": "book", "src": "p. 82, ex. 11", "q": "ABCD est un parallélogramme tel que (AB⃗ ; AD⃗) = 3π/5 [2π]. Donner une mesure de (BC⃗ ; BA⃗), (CD⃗ ; CB⃗) et (DA⃗ ; DC⃗).",
  "a": "BC⃗ = AD⃗, CD⃗ = −AB⃗, CB⃗ = −AD⃗, DA⃗ = −AD⃗, DC⃗ = AB⃗.\n(BC⃗ ; BA⃗) = (AD⃗ ; −AB⃗) = −3π/5 + π = 2π/5.\n(CD⃗ ; CB⃗) = (−AB⃗ ; −AD⃗) = (AB⃗ ; AD⃗) = 3π/5.\n(DA⃗ ; DC⃗) = (−AD⃗ ; AB⃗) = −3π/5 + π = 2π/5."},
 {"k": "int", "src": "", "q": "Le faisceau d’un phare tourne dans le sens direct à la vitesse de π/6 rad par seconde. À t = 0 il est dirigé vers l’est (angle 0).\n1) Quel angle fait-il avec la direction est au bout de 5 s ? de 20 s (mesure principale) ?\n2) Au bout de combien de temps le faisceau revient-il à sa position de départ ?\n3) À quels instants de [0 ; 24] pointe-t-il vers le sud-ouest (angle −3π/4) ?",
  "a": "1) 5π/6 ; 20π/6 = 10π/3 ≡ −2π/3.\n2) Un tour complet : 2π ÷ (π/6) = 12 s.\n3) πt/6 = 5π/4 + 2kπ ⇔ t = 7,5 + 12k : t = 7,5 s et t = 19,5 s."},
]

SERIES["Chapitre 8 : Généralités sur les fonctions"] = [
 {"k": "book", "src": "p. 100, ex. 1", "q": "Donner l’ensemble de définition de : h(x) = √|x| ; l(x) = √(2|x| − 5) ; m(x) = (2x + 5)/√(x² − 4) ; n(x) = (3x − 7)/√(3|x| + 8) ; q(x) = √(3x³ + |x|).",
  "a": "h : ℝ. l : |x| ≥ 5/2, D = ]−∞ ; −5/2] ∪ [5/2 ; +∞[. m : x² > 4, D = ]−∞ ; −2[ ∪ ]2 ; +∞[. n : 3|x| + 8 > 0 toujours, D = ℝ. q : pour x ≥ 0 c’est positif ; pour x < 0, 3x³ − x = x(3x² − 1) ≥ 0 ⇔ 3x² ≤ 1 ⇔ x ≥ −√3/3. D = [−√3/3 ; +∞[."},
 {"k": "book", "src": "p. 100, ex. 2", "q": "Ensemble de définition et simplification de :\nE(x) = 3/x + 5/(x + 2) − 1/(x − 2) + 4/(x² − 4) ;\nF(x) = 16/(12x − 4) − (15x + 5)/(3x + 1)² + 9x/(9x³ − x).",
  "a": "E : D = ℝ ∖ {−2 ; 0 ; 2}. Au dénominateur x(x² − 4) : 3(x² − 4) + 5x(x − 2) − x(x + 2) + 4x = 7x² − 8x − 12 = (x − 2)(7x + 6). E(x) = (7x + 6)/(x(x + 2)).\nF : D = ℝ ∖ {−1/3 ; 0 ; 1/3}. F(x) = 4/(3x − 1) − 5/(3x + 1) + 9/((3x − 1)(3x + 1)) = (12x + 4 − 15x + 5 + 9)/(9x² − 1) = −3(x − 6)/(9x² − 1)."},
 {"k": "book", "src": "p. 100, ex. 5", "q": "Étudier la parité de : g(x) = √(3x² + 5x − 2) ; k(x) = √(x⁴ + 3x² + 5|x|) ; m(x) = (2|x| + 5)/√(x² − 4).",
  "a": "g : 3x² + 5x − 2 = (3x − 1)(x + 2) ≥ 0 sur ]−∞ ; −2] ∪ [1/3 ; +∞[, domaine non symétrique : ni paire ni impaire.\nk : D = ℝ et k(−x) = k(x) : paire.\nm : D = ]−∞ ; −2[ ∪ ]2 ; +∞[ symétrique et m(−x) = m(x) : paire."},
 {"k": "book", "src": "p. 100, ex. 7", "q": "f(x) = −(3/4)x + 1/2.\na) Calculer f(−1), f(−0,5), f(0), f(0,5), f(2), f(4).\nb) Quel est le nombre dont l’image est 4 ?",
  "a": "a) f(−1) = 5/4 ; f(−0,5) = 7/8 ; f(0) = 1/2 ; f(0,5) = 1/8 ; f(2) = −1 ; f(4) = −5/2.\nb) −(3/4)x + 1/2 = 4 ⇔ x = −14/3."},
 {"k": "book", "src": "p. 101, ex. 13 (2°)", "q": "f(x) = (2x + 3)/(x − 2) sur ℝ ∖ {2}.\na) Calculer les images de 1 et 11.\nb) Calculer les antécédents de 4, de 2 et de 0.\nc) m étant un réel quelconque, calculer les antécédents de m.",
  "a": "a) f(1) = 5/(−1) = −5 ; f(11) = 25/9.\nb) 2x + 3 = 4(x − 2) ⇔ x = 11/2 ; 2x + 3 = 2(x − 2) ⇔ 3 = −4 impossible : 2 n’a pas d’antécédent ; f(x) = 0 ⇔ x = −3/2.\nc) 2x + 3 = m(x − 2) ⇔ (2 − m)x = −2m − 3. Si m ≠ 2 : un antécédent x = (2m + 3)/(m − 2) ; si m = 2 : aucun."},
 {"k": "book", "src": "p. 100, ex. 9", "q": "Trouver les domaines de définition de f(x) = 2x⁴ − 2x³ + 4x² − 5x et g(x) = 2/x⁴ − 3/x³ + 4/x² − 5/x.",
  "a": "f est un polynôme : D_f = ℝ. g n’est pas définie en 0 : D_g = ℝ*."},
 {"k": "int", "src": "", "q": "Une course de taxi coûte 300 UM de prise en charge plus 100 UM par kilomètre, pour des trajets de 0 à 30 km. On note f(x) le prix pour x km.\n1) Exprimer f(x) et donner son ensemble de définition.\n2) f est-elle croissante ? Calculer f(12).\n3) Quelle distance peut-on parcourir avec 2500 UM ?",
  "a": "1) f(x) = 300 + 100x, D = [0 ; 30].\n2) Coefficient 100 > 0 : f est croissante. f(12) = 1500 UM.\n3) 300 + 100x = 2500 ⇔ x = 22 km."},
]

SERIES["Chapitre 8 (suite) : Fonctions de référence"] = [
 {"k": "book", "src": "p. 102, ex. 16", "q": "f(x) = x² + 2x − 1. Démontrer que f(a) − f(b) = (a − b)(a + b + 2) et en déduire que f est décroissante sur ]−∞ ; −1] et croissante sur [−1 ; +∞[.",
  "a": "f(a) − f(b) = (a² − b²) + 2(a − b) = (a − b)(a + b + 2).\nSi a < b ≤ −1 : a − b < 0 et a + b + 2 < 0 ⇒ f(a) > f(b) : décroissante.\nSi −1 ≤ a < b : a − b < 0 et a + b + 2 > 0 ⇒ f(a) < f(b) : croissante."},
 {"k": "book", "src": "p. 102, ex. 18", "q": "Étudier la parité de : 1) f(x) = 1 + x² ; 2) f(x) = 5x³ − 2x ; 3) f(x) = |x³ + x| ; 4) f(x) = x + 1 ; 5) f(x) = √x pour x ≥ 2.",
  "a": "1) Paire. 2) Impaire. 3) |(−x)³ + (−x)| = |−(x³ + x)| = f(x) : paire. 4) f(−1) = 0 et f(1) = 2 : ni paire ni impaire. 5) Domaine [2 ; +∞[ non symétrique : ni paire ni impaire."},
 {"k": "book", "src": "p. 102, ex. 22", "q": "f(x) = |x + 2|. 1) Exprimer f(x) sans valeur absolue. 2) Décrire la représentation graphique.",
  "a": "1) f(x) = x + 2 si x ≥ −2 ; f(x) = −x − 2 si x < −2.\n2) Deux demi-droites de sommet (−2 ; 0) : la courbe de |x| translatée de 2 unités vers la gauche."},
 {"k": "book", "src": "p. 102, ex. 23", "q": "La courbe de f est une ligne brisée : f(0) = 0, f(1) = 1, f(2) = 0, f(3) = 1, … (segments entre ces points).\n1) Calculer f(x) dans l’intervalle [2n ; 2n + 1] (n ∈ ℤ).\n2) Trouver une période de f.\n3) Résoudre f(x) = 1/2 dans [−1 ; 3].",
  "fig": {"page": 102, "rect": [0.51, 0.535, 0.9, 0.645], "caption": "Courbe de la fonction f"},
  "a": "1) Sur [2n ; 2n + 1], la courbe est le segment de (2n ; 0) à (2n + 1 ; 1) : f(x) = x − 2n.\n2) La courbe se répète tous les 2 unités : f(x + 2) = f(x), période 2.\n3) Sur chaque segment f prend une fois la valeur 1/2, au milieu : x = −1/2 ; 1/2 ; 3/2 ; 5/2."},
 {"k": "book", "src": "p. 102, ex. 19", "q": "f(x) = (2x² + 3)/(x² + 1). Comparer f(−x) et f(x) ; conséquence pour la courbe.",
  "a": "f(−x) = f(x) : f est paire ; M(x ; f(x)) et M′(−x ; f(−x)) sont symétriques par rapport à (Oy) : la courbe est symétrique par rapport à l’axe des ordonnées."},
 {"k": "extra", "src": "", "q": "f(x) = 2(x − 1)² + 3. Donner les variations de f et son minimum, en partant de la fonction carré.",
  "a": "La courbe est celle de x ↦ 2x² translatée de 1 vers la droite et de 3 vers le haut : f est décroissante sur ]−∞ ; 1] et croissante sur [1 ; +∞[ ; minimum f(1) = 3."},
 {"k": "int", "src": "", "q": "On veut un enclos rectangulaire de 36 m² avec le moins de clôture possible. On note x la largeur (x > 0).\n1) Montrer que le périmètre est P(x) = 2(x + 36/x). Calculer P(4), P(6) et P(9).\n2) Montrer que P(x) − 24 = 2(x − 6)²/x.\n3) En déduire la clôture minimale et les dimensions correspondantes.",
  "a": "1) Longueur 36/x : P(x) = 2(x + 36/x). P(4) = 26 m, P(6) = 24 m, P(9) = 26 m.\n2) P(x) − 24 = (2x² + 72 − 24x)/x = 2(x² − 12x + 36)/x = 2(x − 6)²/x.\n3) Cette quantité est ≥ 0 et nulle pour x = 6 : P minimal égal à 24 m pour un carré de 6 m de côté."},
]

SERIES["Chapitre 9 : Produit scalaire"] = [
 {"k": "book", "src": "p. 113, ex. 9", "q": "ABC est un triangle tel que AB = 7, AC = 9, BC = 14. Calculer sin Â puis l’aire du triangle.",
  "a": "cos Â = (49 + 81 − 196)/(2 × 7 × 9) = −66/126 = −11/21. sin Â = √(1 − 121/441) = √320/21 = 8√5/21. Aire = (1/2) × 7 × 9 × 8√5/21 = 12√5 ≈ 26,83."},
 {"k": "book", "src": "p. 113, ex. 11", "q": "Position relative du cercle C et de la droite D :\n1) D : 3x + 4y − 25 = 0 et C(O ; 5) ; 2) D : 2x + 3y − 5 = 0 et C(I(−1 ; 1) ; 3).",
  "a": "1) d(O ; D) = 25/5 = 5 = r : D est tangente à C, au point (3 ; 4) (projeté de O : t(3 ; 4) avec 25t = 25).\n2) d(I ; D) = |−2 + 3 − 5|/√13 = 4/√13 ≈ 1,11 < 3 : D coupe C en deux points."},
 {"k": "book", "src": "p. 113, ex. 12", "q": "ABCD est un carré, I et J sont les milieux de [AB] et [BC]. Montrer que (DI) ⊥ (AJ).",
  "a": "Repère orthonormé (A ; AB⃗ ; AD⃗) : D(0 ; 1), I(1/2 ; 0), J(1 ; 1/2). DI⃗(1/2 ; −1), AJ⃗(1 ; 1/2). DI⃗ · AJ⃗ = 1/2 − 1/2 = 0 : (DI) ⊥ (AJ)."},
 {"k": "book", "src": "p. 113, ex. 15", "q": "ABC est un triangle dont les médianes issues de B et de C sont perpendiculaires. Montrer que AB² + AC² = 5BC².",
  "a": "Avec b⃗ = AB⃗, c⃗ = AC⃗ et G le centre de gravité : GB⃗ = (2b⃗ − c⃗)/3, GC⃗ = (2c⃗ − b⃗)/3. GB⃗ · GC⃗ = 0 ⇔ 5b⃗ · c⃗ − 2(b² + c²) = 0 ⇔ b⃗ · c⃗ = 2(b² + c²)/5.\nBC² = b² + c² − 2b⃗ · c⃗ = (b² + c²)/5, soit AB² + AC² = 5BC²."},
 {"k": "book", "src": "p. 113, ex. 21", "q": "A(−5 ; 6), B(4 ; 3), C(3 ; −4).\n1) Déterminer G (centre de gravité), Ω (centre du cercle circonscrit) et H (orthocentre).\n2) Vérifier que G, H, Ω sont alignés et donner une équation de la droite d’Euler.",
  "a": "1) G(2/3 ; 5/3). ΩA = ΩB donne 3x − y + 6 = 0 ; ΩB = ΩC donne x = −7y ; d’où Ω(−21/11 ; 3/11). Relation d’Euler ΩH⃗ = ΩA⃗ + ΩB⃗ + ΩC⃗ : H = A + B + C − 2Ω = (64/11 ; 49/11) (vérification : AH⃗ · BC⃗ = −119/11 + 119/11 = 0).\n2) Équation de (GΩ) : 46x − 85y + 111 = 0 ; H la vérifie : (2944 − 4165 + 1221)/11 = 0. G, H, Ω sont alignés."},
 {"k": "book", "src": "p. 114, ex. 31", "q": "1) Centre et rayon de C₁ : x² + y² − 4x − 8y + 4 = 0 et C₂ : x² + y² − x − 6y + 1/4 = 0.\n2) Position relative de ces deux cercles ?",
  "a": "1) C₁ : (x − 2)² + (y − 4)² = 16, centre (2 ; 4), rayon 4. C₂ : (x − 1/2)² + (y − 3)² = 9, centre (1/2 ; 3), rayon 3.\n2) Distance des centres : √(2,25 + 1) = √3,25 ≈ 1,80. Comme |4 − 3| < 1,80 < 4 + 3, les cercles sont sécants."},
 {"k": "book", "src": "p. 114, ex. 39 (1°)", "q": "A et B sont tels que AB = 2. Déterminer l’ensemble E des points M tels que AB⃗ · AM⃗ = 3, puis l’ensemble F des points M tels que AB⃗ · AM⃗ = −3.",
  "a": "Si H est le projeté de M sur (AB) : AB⃗ · AM⃗ = AB⃗ · AH⃗.\nE : AB⃗ · AH⃗ = 3 ⇔ H sur [AB) avec AH = 3/2 : E est la perpendiculaire à (AB) en ce point H.\nF : H du côté opposé à B avec AH = 3/2 : F est la perpendiculaire à (AB) en ce point."},
 {"k": "int", "src": "", "q": "Un géomètre mesure un terrain triangulaire : AB = 60 m, AC = 80 m et l’angle Â = 60°.\n1) Calculer BC.\n2) Calculer l’aire du terrain.\n3) Le terrain est vendu 500 UM le m². Quel est son prix ?",
  "a": "1) BC² = 3600 + 6400 − 2 × 60 × 80 × cos 60° = 5200 ; BC = 20√13 ≈ 72,1 m.\n2) Aire = (1/2) × 60 × 80 × sin 60° = 1200√3 ≈ 2078,5 m².\n3) 2078,5 × 500 ≈ 1 039 230 UM."},
]

SERIES["Chapitre 10 : Transformations géométriques"] = [
 {"k": "book", "src": "p. 129, ex. 1", "q": "A(7 ; −2), B(4 ; 5), C(−1 ; 3). Coordonnées de A′, B′, C′, images de A, B, C par la translation de vecteur u⃗(4 ; −3).",
  "a": "On ajoute (4 ; −3) : A′(11 ; −5), B′(8 ; 2), C′(3 ; 0)."},
 {"k": "book", "src": "p. 129, ex. 3 (1°)", "q": "D : 5x − 3y + 3 = 0. Donner une équation de D′, image de D par la translation de vecteur u⃗(−3 ; 2).",
  "a": "D′ est parallèle à D : 5x − 3y + c = 0. Le point (0 ; 1) de D a pour image (−3 ; 3) : −15 − 9 + c = 0 ⇒ c = 24. D′ : 5x − 3y + 24 = 0."},
 {"k": "book", "src": "p. 129, ex. 4", "q": "D : 3x + 2y − 1 = 0 et la translation de vecteur u⃗(5 ; −2).\n1) Équation de D′, image de D.\n2) Équation du cercle C′, image du cercle C de centre A(−4 ; 1) et de rayon 3.",
  "a": "1) Le point (1 ; −1) de D a pour image (6 ; −3) ; D′ : 3x + 2y + c = 0 avec 18 − 6 + c = 0 ⇒ 3x + 2y − 12 = 0.\n2) A′(1 ; −1), même rayon : (x − 1)² + (y + 1)² = 9."},
 {"k": "book", "src": "p. 129, ex. 5", "q": "(d) : 4x + 5y − 2 = 0, u⃗(−3 ; 7) et v⃗(4 ; 5). Déterminer une équation de (d′), image de (d) par t_u⃗ ∘ t_v⃗.",
  "a": "t_u⃗ ∘ t_v⃗ = t_(u⃗ + v⃗) avec u⃗ + v⃗ = (1 ; 12). M′(x ; y) ∈ (d′) ⇔ M(x − 1 ; y − 12) ∈ (d) : 4(x − 1) + 5(y − 12) − 2 = 0 ⇔ 4x + 5y − 66 = 0."},
 {"k": "book", "src": "p. 129, ex. 7", "q": "ABC est un triangle de centre de gravité G ; A′, B′, C′ sont les milieux de [BC], [AC], [AB]. Déterminer l’homothétie qui transforme A, B, C en A′, B′, C′.",
  "a": "GA′⃗ = −(1/2)GA⃗, et de même pour B et C (G est aux deux tiers de chaque médiane). C’est l’homothétie de centre G et de rapport −1/2."},
 {"k": "book", "src": "p. 129, ex. 12", "q": "G = bar{(P ; −5), (Q ; 1)} et f(M) = M′ avec PM′⃗ = PQ⃗ + 5PM⃗. Démontrer que f est une homothétie et la caractériser.",
  "a": "−5GP⃗ + GQ⃗ = 0⃗ ⇒ GQ⃗ = 5GP⃗. PM′⃗ = PQ⃗ + 5PM⃗ ⇔ GM′⃗ − GP⃗ = GQ⃗ − GP⃗ + 5GM⃗ − 5GP⃗ ⇔ GM′⃗ = 5GM⃗ + (GQ⃗ − 5GP⃗) = 5GM⃗. f est l’homothétie de centre G et de rapport 5."},
 {"k": "book", "src": "p. 129, ex. 15", "q": "A(5 ; −3), B(7 ; 2) et h l’homothétie de centre Ω(4 ; −3) et de rapport 1/3.\n1) Coordonnées de A′ et B′. 2) Équation de (AB). 3) Équation de (Δ), image de (AB).",
  "a": "1) ΩA′⃗ = (1/3)ΩA⃗ : A′(13/3 ; −3) ; B′(5 ; −4/3).\n2) AB⃗(2 ; 5) : 5(x − 5) − 2(y + 3) = 0 ⇔ 5x − 2y − 31 = 0.\n3) (Δ) // (AB) passant par A′ : 15x − 6y − 83 = 0 (B′ vérifie : 75 + 8 − 83 = 0)."},
 {"k": "book", "src": "p. 129, ex. 17", "q": "(Δ₁) : 2x + 3y − 5 = 0 et (Δ₂) : 4x + 6y + 24 = 0.\n1) Position relative ? 2) Rapport k₁ de l’homothétie de centre I(3 ; 4) transformant (Δ₁) en (Δ₂). 3) Centre J d’abscisse nulle de l’homothétie de rapport 2 transformant (Δ₁) en (Δ₂).",
  "a": "1) (Δ₂) : 2x + 3y + 12 = 0 : parallèles.\n2) M′ = I + k(M − I) : 2x′ + 3y′ = 18 + k(2x + 3y − 18). Pour M ∈ (Δ₁) : 18 − 13k = −12 ⇒ k₁ = 30/13.\n3) J(0 ; b) : 2x′ + 3y′ = (1 − 2)(3b) + 2 × 5 = 10 − 3b = −12 ⇒ b = 22/3 : J(0 ; 22/3)."},
 {"k": "int", "src": "", "q": "Une lampe S éclaire un carton de 20 cm de haut placé à 2 m d’elle, parallèlement à un écran situé à 6 m de la lampe.\n1) Quelle transformation fait passer du carton à son ombre ? Préciser son centre et son rapport.\n2) Quelle est la hauteur de l’ombre ?\n3) Le carton a une aire de 300 cm². Quelle est l’aire de l’ombre ?",
  "a": "1) L’homothétie de centre S et de rapport 6/2 = 3.\n2) 20 × 3 = 60 cm.\n3) Les aires sont multipliées par k² = 9 : 2700 cm²."},
]

SERIES["Chapitre 11 : Arithmétique dans ℕ"] = [
 {"k": "book", "src": "p. 140, ex. 1", "q": "n est un entier naturel. Démontrer que 6n + 9 est multiple de 3, que (n + 2)² − n² est multiple de 4 et que (n + 2)² − (n − 2)² est multiple de 8.",
  "a": "6n + 9 = 3(2n + 3). (n + 2)² − n² = 4n + 4 = 4(n + 1). (n + 2)² − (n − 2)² = 8n."},
 {"k": "book", "src": "p. 140, ex. 2", "q": "Un groupe de majorettes (moins de 50) se place en rangées : par rangées de 6, il en reste 3 ; par rangées de 5, il n’en reste aucune. S’il se place par rangées de 3, en reste-t-il ? Par rangées de 2 ? Quel peut être le nombre de majorettes ?",
  "a": "N = 6k + 3 = 3(2k + 1) : multiple de 3, il n’en reste aucune par rangées de 3 ; N est impair : il en reste 1 par rangées de 2.\nN est un multiple de 5 inférieur à 50 et de reste 3 dans la division par 6 : N = 15 ou N = 45."},
 {"k": "book", "src": "p. 140, ex. 3", "q": "Quels sont les entiers naturels a et b tels que a² − b² = 225 ?",
  "a": "(a − b)(a + b) = 225 avec a − b ≤ a + b, tous deux impairs : (1 ; 225), (3 ; 75), (5 ; 45), (9 ; 25), (15 ; 15). D’où (a ; b) = (113 ; 112), (39 ; 36), (25 ; 20), (17 ; 8), (15 ; 0)."},
 {"k": "book", "src": "p. 140, ex. 5 et 6", "q": "1) Division euclidienne de a par b : q = 60, r = 47 et a ≤ 3000. Trouver toutes les valeurs possibles de a et b.\n2) Division de a par b avec q = r = 37. Trouver la plus petite valeur possible de a.",
  "a": "1) a = 60b + 47 avec b > 47 et 60b + 47 ≤ 3000 ⇒ b ≤ 49 : b = 48, a = 2927 ou b = 49, a = 2987.\n2) a = 37b + 37 = 37(b + 1) avec b > 37 : le minimum est pour b = 38, a = 37 × 39 = 1443."},
 {"k": "book", "src": "p. 140, ex. 12", "q": "Dans la division euclidienne de a par 7, le quotient est le double du reste. Quelles sont les valeurs possibles de a ?",
  "a": "a = 7q + r avec q = 2r et 0 ≤ r ≤ 6 : a = 15r. a ∈ {0 ; 15 ; 30 ; 45 ; 60 ; 75 ; 90}."},
 {"k": "book", "src": "p. 140, ex. 13 et 14", "q": "1) Quel est le plus petit entier naturel qui a exactement 15 diviseurs ?\n2) Je suis un nombre à trois chiffres qui a exactement trois diviseurs. La somme de mes chiffres est 13. Qui suis-je ?",
  "a": "1) Si n = p^a × q^b…, le nombre de diviseurs est (a + 1)(b + 1)… 15 = 15 donne p¹⁴ (au moins 2¹⁴ = 16 384) ; 15 = 3 × 5 donne p²q⁴, minimum 3² × 2⁴ = 144. Réponse : 144.\n2) Un nombre à trois diviseurs est le carré d’un nombre premier : 121, 169, 289, 361, 529, 841, 961. Seul 841 = 29² a une somme de chiffres égale à 13."},
 {"k": "book", "src": "p. 140, ex. 16", "q": "On borde un terrain rectangulaire de 924 m sur 728 m d’arbustes régulièrement espacés, avec un arbuste à chaque angle. La distance entre deux arbustes est un nombre entier de mètres. Trouver toutes les distances possibles et le nombre d’arbustes dans chaque cas.",
  "a": "La distance divise 924 et 728 : PGCD(924 ; 728) = 28 (algorithme d’Euclide : 924 = 728 + 196 ; 728 = 3 × 196 + 140 ; 196 = 140 + 56 ; 140 = 2 × 56 + 28 ; 56 = 2 × 28). Distances : 1, 2, 4, 7, 14, 28 m. Périmètre 3304 m, nombre d’arbustes 3304/d : 3304, 1652, 826, 472, 236, 118."},
 {"k": "int", "src": "", "q": "Pour son anniversaire, Cheyma a reçu moins de 200 timbres. En tas de 2, de 8 ou de 14, il n’en reste aucun. En tas de 5, il en reste 3. Combien de timbres a-t-elle reçus ?",
  "a": "Le nombre est un multiple de PPCM(2 ; 8 ; 14) = 56 inférieur à 200 : 56, 112 ou 168. Restes dans la division par 5 : 1, 2 et 3. Elle a reçu 168 timbres."},
]

SERIES["Chapitre 12 : Géométrie dans l’espace"] = [
 {"k": "book", "src": "p. 145, ex. 1 et 2", "q": "Repère orthonormé de l’espace.\n1) Représentation paramétrique de la droite Δ passant par A(6 ; −5 ; 2) de vecteur directeur u⃗(−3 ; 8 ; −1).\n2) (D) : x = 1 + 2β, y = −3β, z = 1. Donner des équations cartésiennes de (D).",
  "a": "1) x = 6 − 3t, y = −5 + 8t, z = 2 − t (t ∈ ℝ).\n2) β = −y/3 donne x = 1 − 2y/3 : (D) est définie par 3x + 2y − 3 = 0 et z = 1."},
 {"k": "book", "src": "p. 145, ex. 4", "q": "A(3 ; −5 ; 2) et B(4 ; 1 ; 7). Donner une équation cartésienne du plan médiateur de [AB].",
  "a": "AB⃗(1 ; 6 ; 5) est normal au plan, qui passe par le milieu (7/2 ; −2 ; 9/2) : x + 6y + 5z + d = 0 avec 3,5 − 12 + 22,5 + d = 0 ⇒ d = −14. Plan : x + 6y + 5z − 14 = 0."},
 {"k": "book", "src": "p. 145, ex. 5", "q": "(D) : x = 1 + 2t, y = −3 + t, z = 2 + 5t et le plan (Δ) : 2y + z − 5 = 0. Déterminer leur point d’intersection H.",
  "a": "2(−3 + t) + (2 + 5t) − 5 = 0 ⇔ 7t = 9 ⇔ t = 9/7. H(25/7 ; −12/7 ; 59/7)."},
 {"k": "book", "src": "p. 145, ex. 6", "q": "ABCDEFGH est un cube d’arête 1, repère (A ; AB⃗ ; AD⃗ ; AE⃗).\n1) Coordonnées des sommets. 2) Représentations paramétriques de (BG) et (DH). 3) I milieu de [BC], J milieu de [AD] : (DI) est-elle orthogonale à (CJ) ?",
  "a": "1) A(0 ; 0 ; 0), B(1 ; 0 ; 0), C(1 ; 1 ; 0), D(0 ; 1 ; 0), E(0 ; 0 ; 1), F(1 ; 0 ; 1), G(1 ; 1 ; 1), H(0 ; 1 ; 1).\n2) (BG) : x = 1, y = t, z = t ; (DH) : x = 0, y = 1, z = t.\n3) I(1 ; 1/2 ; 0), J(0 ; 1/2 ; 0) ; DI⃗(1 ; −1/2 ; 0), CJ⃗(−1 ; −1/2 ; 0) ; DI⃗ · CJ⃗ = −1 + 1/4 = −3/4 ≠ 0 : non orthogonales."},
 {"k": "book", "src": "p. 145, ex. 9 et 10", "q": "ABCDEFGH est un cube ; I et J sont les milieux de [AB] et [BC].\n1) Prouver que (IJ) // (EG).\n2) Prouver que les plans (ACH) et (EBG) sont parallèles.",
  "a": "1) Dans le triangle ABC, (IJ) // (AC) (droite des milieux) ; ACGE est un rectangle donc (AC) // (EG). Ainsi (IJ) // (EG).\n2) (AC) // (EG) et (AH) // (BG) (ABGH est un rectangle). Le plan (ACH) contient deux droites sécantes parallèles au plan (EBG) : les plans sont parallèles."},
 {"k": "book", "src": "p. 145, ex. 12", "q": "L’aire d’une sphère est 16 m². 1) Quel est son rayon (valeur exacte et valeur approchée à 1 cm près) ? 2) Quel est son volume ?",
  "a": "1) 4πr² = 16 ⇒ r = 2/√π ≈ 1,13 m.\n2) V = (4/3)πr³ = (4/3)π × 8/(π√π) = 32/(3√π) ≈ 6,02 m³."},
 {"k": "book", "src": "p. 146, ex. 21", "q": "ABCDEFGH est un cube. Vrai ou faux ? 1) (AF) et (BG) sont parallèles. 2) (AF) et (BG) sont sécantes. 3) (AF) est parallèle au plan (DCG). 4) (AF) et (CH) sont sécantes. 5) (BG) et (AH) sont parallèles. 6) L’angle AFC mesure π/2.",
  "a": "1) Faux. 2) Faux : (AF) et (BG) ne sont pas coplanaires. 3) Vrai : (AF) est dans la face (ABFE), parallèle à la face (DCGH). 4) Faux : elles sont dans deux faces parallèles et ne sont pas parallèles. 5) Vrai : ABGH est un rectangle. 6) Faux : AF = FC = AC (diagonales de faces), le triangle est équilatéral et l’angle vaut π/3."},
 {"k": "int", "src": "", "q": "Un ballon est rangé dans une boîte cubique de 30 cm d’arête ; il touche les six faces.\n1) Quel est le rayon du ballon ?\n2) Calculer le volume du ballon et celui de la boîte.\n3) Quel pourcentage de la boîte reste vide ?",
  "a": "1) r = 15 cm.\n2) V_ballon = (4/3)π × 15³ = 4500π ≈ 14 137 cm³ ; V_boîte = 27 000 cm³.\n3) Vide ≈ 12 863 cm³, soit environ 47,6 % (1 − π/6)."},
]

SERIES["Chapitre 13 : Applications"] = [
 {"k": "book", "src": "p. 154, ex. 5", "q": "Déterminer u et v telles que h = u∘v : h(x) = cos(x² − 5x + 3) ; h(x) = 1/(x² − 5x + 3) ; h(x) = (cos x)² − 5cos x + 3 ; h(x) = (2cos x + 3)/(5cos x − 4).",
  "a": "1) v(x) = x² − 5x + 3, u(x) = cos x.\n2) v(x) = x² − 5x + 3, u(x) = 1/x.\n3) v(x) = cos x, u(x) = x² − 5x + 3.\n4) v(x) = cos x, u(x) = (2x + 3)/(5x − 4)."},
 {"k": "book", "src": "p. 154, ex. 9", "q": "f : [0 ; 1] → [0 ; 1] avec f(x) = x si x ∈ [0 ; 1] ∩ ℚ et f(x) = 1 − x sinon. Démontrer que f∘f = id.",
  "a": "Si x est rationnel : f(x) = x est rationnel, donc f(f(x)) = x. Si x est irrationnel : 1 − x est irrationnel, donc f(f(x)) = 1 − (1 − x) = x. Ainsi f∘f = id : f est bijective et égale à sa réciproque."},
 {"k": "book", "src": "p. 154, ex. 11", "q": "Ces applications sont-elles injectives, surjectives, bijectives ? a) ℕ → ℕ, n ↦ n − 1 (pour n ≥ 1) ; b) ℤ → ℤ, n ↦ n − 1 ; c) ℝ² → ℝ², (x ; y) ↦ (x + y ; x − y).",
  "a": "a) Dans ℕ, n − 1 n’est pas défini pour n = 0 : ce n’est pas une application de ℕ dans ℕ (sur ℕ* → ℕ elle serait bijective).\nb) Bijective, réciproque n ↦ n + 1.\nc) Bijective : X = x + y et Y = x − y donnent x = (X + Y)/2 et y = (X − Y)/2, solution unique."},
 {"k": "book", "src": "p. 154, ex. 14", "q": "g associe à toute chaîne de caractères sa longueur (dans ℕ). g est-elle injective, surjective, bijective ?",
  "a": "Non injective : « ab » et « ba » ont la même longueur. Surjective : pour tout n il existe une chaîne de n caractères (la chaîne vide pour 0). Non bijective."},
 {"k": "book", "src": "p. 154, ex. 15", "q": "E = {A ; B ; C ; D} et F = {1 ; 2 ; 3}. Construire une application surjective de E sur F et une application non injective. Peut-on construire une application injective de E dans F ?",
  "a": "Surjective : A ↦ 1, B ↦ 2, C ↦ 3, D ↦ 3 (elle n’est pas injective). Aucune application de E dans F n’est injective : 4 éléments ne peuvent pas avoir 4 images distinctes dans un ensemble de 3 éléments."},
 {"k": "book", "src": "p. 154, ex. 19", "q": "Compléter : f(x) = x² de ℝ dans ℝ est … ; de ℝ₊ dans ℝ est … ; de ℝ dans ℝ₊ est … ; de ℝ₊ dans ℝ₊ est …",
  "a": "ℝ → ℝ : ni injective ni surjective. ℝ₊ → ℝ : injective, non surjective. ℝ → ℝ₊ : surjective, non injective. ℝ₊ → ℝ₊ : bijective (réciproque x ↦ √x)."},
 {"k": "int", "src": "", "q": "Pour coder un message, on remplace chaque lettre par celle qui se trouve 3 rangs plus loin dans l’alphabet (après Z on revient à A) : A ↦ D, B ↦ E, …, Z ↦ C.\n1) Cette application de l’alphabet dans lui-même est-elle bijective ? Pourquoi est-ce indispensable ?\n2) Quelle est l’application de décodage ?\n3) Que donne le codage appliqué deux fois ? Coder puis décoder le mot « LYCEE ».",
  "a": "1) Oui : deux lettres différentes ont des codes différents et chaque lettre est le code d’une lettre. Sans bijection on ne pourrait pas décoder sans ambiguïté.\n2) La réciproque : reculer de 3 rangs (D ↦ A, …, C ↦ Z).\n3) Coder deux fois revient à avancer de 6 rangs. « LYCEE » se code « OBFHH » et se décode en « LYCEE »."},
]

SERIES["Chapitre 14 : Dénombrement"] = [
 {"k": "book", "src": "p. 166, ex. 1 et 6", "q": "1) Les numéros d’un réseau sont des nombres de 6 chiffres. Capacité du réseau ?\n2) a) 3 personnes occupent au hasard 3 des 5 places d’une voiture : nombre de façons ? b) Le chauffeur et 3 personnes occupent la voiture, le chauffeur étant à sa place : nombre de façons ?",
  "a": "1) 10⁶ = 1 000 000 numéros.\n2) a) A(5 ; 3) = 60. b) Le chauffeur est fixé ; les 3 passagers occupent 3 des 4 places restantes : A(4 ; 3) = 24."},
 {"k": "book", "src": "p. 166, ex. 8", "q": "Une caisse contient 5 boules numérotées 1 à 5. On tire successivement deux boules sans remise.\n1) Nombre de tirages possibles ? 2) Nombre de tirages donnant a + b > 7 ?",
  "a": "1) 5 × 4 = 20.\n2) a ≠ b et a + b ≥ 8 : (3 ; 5), (5 ; 3), (4 ; 5), (5 ; 4) : 4 tirages."},
 {"k": "book", "src": "p. 166, ex. 9 et 10", "q": "1) Montrer que pour n ≥ 1 : Σ (k = 0 à n) (−1)ᵏ Cₙᵏ = 0 (Correction : le manuel fait commencer cette somme à k = 1 ; elle vaudrait alors −1) et Σ (k = 1 à n) k Cₙᵏ = n 2ⁿ⁻¹.\n2) Résoudre dans ℝ : Σ (k = 0 à n) Cₙᵏ 2ᵏ xᵏ = 0.",
  "a": "1) Binôme : Σ Cₙᵏ(−1)ᵏ = (1 − 1)ⁿ = 0. Comme k Cₙᵏ = n Cₙ₋₁ᵏ⁻¹ : Σ k Cₙᵏ = n Σ Cₙ₋₁ʲ = n 2ⁿ⁻¹.\n2) La somme vaut (1 + 2x)ⁿ ; elle est nulle ⇔ x = −1/2."},
 {"k": "book", "src": "p. 166, ex. 11", "q": "Une caisse contient 4 boules numérotées de 1 à 4. Nombre de tirages possibles et nombre de tirages donnant |a − b| = 1 lorsqu’on tire deux boules : 1) successivement avec remise ; 2) successivement sans remise ; 3) simultanément.",
  "a": "1) 4² = 16 ; |a − b| = 1 : (1 ; 2), (2 ; 1), (2 ; 3), (3 ; 2), (3 ; 4), (4 ; 3) : 6.\n2) 4 × 3 = 12 ; toujours 6.\n3) C(4 ; 2) = 6 ; {1 ; 2}, {2 ; 3}, {3 ; 4} : 3."},
 {"k": "book", "src": "p. 166, ex. 13", "q": "Une pièce doit passer sur quatre machines A, B, C, D. Nombre de trajets possibles si : a) l’ordre est indifférent ; b) la pièce doit d’abord passer par A ; c) elle doit passer par B avant C et D.",
  "a": "a) 4! = 24. b) A en premier, les trois autres dans un ordre quelconque : 3! = 6. c) Parmi les ordres de B, C, D, un tiers commence par B : 24/3 = 8."},
 {"k": "book", "src": "p. 166, ex. 14", "q": "T est l’ensemble des naturels formés de 3 chiffres distincts non nuls. a) Cardinal de T ? b) Somme des éléments de T ?",
  "a": "a) 9 × 8 × 7 = 504.\nb) Chaque chiffre d apparaît 8 × 7 = 56 fois à chaque rang. Somme des chiffres 1 à 9 : 45. Somme = 56 × 45 × (100 + 10 + 1) = 279 720."},
 {"k": "book", "src": "p. 166, ex. 15", "q": "L’urne A contient 2 boules blanches, 3 bleues et 5 rouges ; l’urne B contient 4 boules bleues. On tire 2 boules de A qu’on place dans B, puis 3 boules simultanément de B. Nombre de tirages tricolores ?",
  "a": "Pour avoir les trois couleurs dans B, il faut transférer une blanche et une rouge : 2 × 5 = 10 façons. B contient alors 1 blanche, 1 rouge, 4 bleues : 1 × 1 × 4 = 4 tirages tricolores. Total : 10 × 4 = 40."},
 {"k": "int", "src": "", "q": "Une classe de 30 élèves doit élire un bureau : un président, un secrétaire et un trésorier (trois élèves différents).\n1) Combien de bureaux possibles ?\n2) Combien de comités de 3 élèves (sans fonctions) ?\n3) Expliquer le lien entre les deux résultats.",
  "a": "1) L’ordre compte : A(30 ; 3) = 30 × 29 × 28 = 24 360.\n2) C(30 ; 3) = 4060.\n3) Chaque comité de 3 élèves donne 3! = 6 bureaux : 4060 × 6 = 24 360."},
]

SERIES["Chapitre 15 : Statistiques"] = [
 {"k": "book", "src": "p. 175, ex. 5", "q": "Trois classes de terminale C ont le même sujet de Bac blanc.\nTC₁ : notes 6,5 ; 8 ; 9 ; 10 ; 11 ; 12,5 ; 14 ; 16 — effectifs 3 ; 7 ; 5 ; 3 ; 3 ; 4 ; 1 ; 1.\nTC₂ : notes 7 ; 8 ; 9 ; 10 ; 11 ; 12,5 ; 14 ; 15 ; 17 — effectifs 2 ; 5 ; 6 ; 5 ; 3 ; 4 ; 2 ; 1 ; 2.\nTC₃ : notes 6 ; 7,5 ; 9 ; 10 ; 11 ; 12 ; 14 ; 15 ; 17 — effectifs 4 ; 4 ; 5 ; 4 ; 2 ; 3 ; 4 ; 2 ; 3.\n1) Calculer les moyennes m₁, m₂, m₃. 2) En déduire la moyenne des trois classes réunies.",
  "a": "1) TC₁ : N = 27, Σ = 263,5, m₁ ≈ 9,76. TC₂ : N = 30, Σ = 318, m₂ = 10,6. TC₃ : N = 31, Σ = 334, m₃ ≈ 10,77.\n2) m = (263,5 + 318 + 334)/88 = 915,5/88 ≈ 10,40. (Ce n’est pas la moyenne des trois moyennes, car les effectifs sont différents.)"},
 {"k": "book", "src": "p. 175, ex. 11", "q": "Contrôle de 400 pointes (taille en mm) : 28,5 (2) ; 28,8 (9) ; 29,1 (5) ; 29,4 (15) ; 29,7 (60) ; 30 (165) ; 30,3 (95) ; 30,6 (21) ; 30,9 (15) ; 31,12 (9) ; 31,5 (4).\n1) Calculer la moyenne m et l’écart type σ. 2) Pourcentage de pointes dont la taille est comprise entre m − σ et m + σ ?",
  "a": "1) m ≈ 30,06 mm ; V ≈ 0,198 ; σ ≈ 0,45 mm.\n2) [m − σ ; m + σ] ≈ [29,62 ; 30,51] contient les tailles 29,7 ; 30 ; 30,3 : 60 + 165 + 95 = 320 pointes, soit 80 %."},
 {"k": "book", "src": "p. 175, ex. 1", "q": "Série : xᵢ = 3 ; 4 ; 5 ; 6 ; 7 ; 8 ; 9 et nᵢ = 5 ; 8 ; 9 ; 11 ; 9 ; 8 ; 5. Donner le mode, la médiane, la moyenne, la variance et l’écart type.",
  "a": "N = 55. Mode 6 ; médiane : 28e valeur = 6 ; moyenne 330/55 = 6. Σnᵢ(xᵢ − 6)² = 172 ; V = 172/55 ≈ 3,13 ; σ ≈ 1,77."},
 {"k": "book", "src": "p. 175, ex. 8 et 9", "q": "1) La moyenne d’un élève est 12,5 ; avec 16 au prochain contrôle elle passerait à 13. Combien de contrôles a-t-il faits ?\n2) Après neuf devoirs la moyenne est 11,75. Meilleure moyenne possible après un dixième devoir ? Peut-elle passer sous 10 ?",
  "a": "1) 12,5n + 16 = 13(n + 1) ⇔ n = 6.\n2) Total 105,75 : au mieux (105,75 + 20)/10 = 12,575 ; au pire 10,575 > 10, donc non."},
 {"k": "book", "src": "p. 175, ex. 6", "q": "Âges de 20 personnes : 20 ; 18 ; 36 ; 30 ; 20 ; 24 ; 60 ; 26 ; 40 ; 24 ; 30 ; 32 ; 18 ; 24 ; 50 ; 26 ; 42 ; 28 ; 52 ; 28. Mode, moyenne, médiane, étendue ?",
  "a": "Mode 24 ; moyenne 628/20 = 31,4 ; médiane (28 + 28)/2 = 28 ; étendue 60 − 18 = 42."},
 {"k": "extra", "src": "", "q": "On ajoute 2 points à toutes les notes d’une série de moyenne 9,5 et d’écart type 3. Que deviennent la moyenne et l’écart type ? Et si on multiplie toutes les notes par 1,2 ?",
  "a": "+2 : moyenne 11,5, écart type inchangé (3). × 1,2 : moyenne 11,4, écart type 3,6."},
 {"k": "int", "src": "", "q": "Une coopérative relève la production de lait (en litres) de ses 50 vaches : classes [5 ; 10[, [10 ; 15[, [15 ; 20[, [20 ; 25[ avec les effectifs 8, 17, 20, 5.\n1) Calculer la production moyenne par vache (avec les centres de classes).\n2) Quelle est la classe modale ?\n3) Quel pourcentage de vaches produit au moins 15 L ?",
  "a": "1) Centres 7,5 ; 12,5 ; 17,5 ; 22,5 : Σ = 60 + 212,5 + 350 + 112,5 = 735 ; moyenne 735/50 = 14,7 L.\n2) [15 ; 20[.\n3) (20 + 5)/50 = 50 %."},
]



# extras-mats-v2 : 4 exercices supplémentaires par série (mêmes thèmes, solutions vérifiées par calcul)
def _add(t, items):
    L = SERIES[t]
    i = max(k for k, e in enumerate(L) if e['k'] != 'int') + 1
    L[i:i] = [{'k': 'extra', 'src': '', 'q': e['q'], 'a': e['a']} for e in items]


_add('Chapitre 1 : Calcul dans ℝ', [
 {
  "q": "1) Décomposer 360 et 756 en produits de facteurs premiers.\n2) En déduire leur PGCD et leur PPCM.\n3) Simplifier la fraction 360/756.",
  "a": "1) 360 = 2³ × 3² × 5 ; 756 = 2² × 3³ × 7.\n2) PGCD = 2² × 3² = 36 ; PPCM = 2³ × 3³ × 5 × 7 = 7560.\n3) 360/756 = (36 × 10)/(36 × 21) = 10/21."
 },
 {
  "q": "Écrire plus simplement : a) A = √50 + 3√8 − √98 ; b) B = 3/(√5 − √2) (sans radical au dénominateur).",
  "a": "a) √50 = 5√2, √8 = 2√2, √98 = 7√2 : A = 5√2 + 6√2 − 7√2 = 4√2.\nb) B = 3(√5 + √2)/((√5)² − (√2)²) = 3(√5 + √2)/3 = √5 + √2."
 },
 {
  "q": "1) Développer (2 − √3)².\n2) En déduire une écriture simplifiée de √(7 − 4√3).",
  "a": "1) (2 − √3)² = 4 − 4√3 + 3 = 7 − 4√3.\n2) Comme 2 − √3 > 0 : √(7 − 4√3) = |2 − √3| = 2 − √3."
 },
 {
  "q": "Résoudre dans ℝ : a) |4x + 1| = 7 ; b) |x − 1| < 4 ; c) |x + 2| ≥ 3.",
  "a": "a) 4x + 1 = 7 ou 4x + 1 = −7 ⇔ x = 3/2 ou x = −2.\nb) −4 < x − 1 < 4 ⇔ −3 < x < 5 : S = ]−3 ; 5[.\nc) x + 2 ≥ 3 ou x + 2 ≤ −3 ⇔ x ≥ 1 ou x ≤ −5 : S = ]−∞ ; −5] ∪ [1 ; +∞[."
 }
])
_add('Chapitre 2 : Polynômes', [
 {
  "q": "P(x) = x³ − 4x² + x + 6.\n1) Calculer P(−1).\n2) Factoriser P(x) en produit de facteurs du premier degré.\n3) Résoudre P(x) = 0.",
  "a": "1) P(−1) = −1 − 4 − 1 + 6 = 0.\n2) Hörner avec −1 : P(x) = (x + 1)(x² − 5x + 6) = (x + 1)(x − 2)(x − 3).\n3) S = {−1 ; 2 ; 3}."
 },
 {
  "q": "Effectuer la division euclidienne de A(x) = 2x³ + x² − 5x + 3 par x + 2 (tableau de Hörner).",
  "a": "Coefficients 2 ; 1 ; −5 ; 3, avec −2 : 2 ; 1 − 4 = −3 ; −5 + 6 = 1 ; 3 − 2 = 1.\nQ(x) = 2x² − 3x + 1 et R = 1 (= A(−2))."
 },
 {
  "q": "Déterminer le polynôme P(x) = ax² + bx + c tel que P(0) = 1, P(−1) = 2 et P(2) = 5.",
  "a": "P(0) = c = 1 ; P(−1) = a − b + 1 = 2 ⇒ a − b = 1 ; P(2) = 4a + 2b + 1 = 5 ⇒ 2a + b = 2. Par addition : 3a = 3, a = 1, b = 0. P(x) = x² + 1."
 },
 {
  "q": "Montrer que x⁴ + x² + 1 = (x² + x + 1)(x² − x + 1) et en déduire que x⁴ + x² + 1 > 0 pour tout réel x.",
  "a": "(x² + 1 + x)(x² + 1 − x) = (x² + 1)² − x² = x⁴ + 2x² + 1 − x² = x⁴ + x² + 1.\nLes deux trinômes ont Δ = 1 − 4 = −3 < 0 et a = 1 > 0 : ils sont strictement positifs, donc leur produit aussi."
 }
])
_add('Chapitre 2 (suite) : Courbes algébriques du second degré', [
 {
  "q": "Identifier la courbe d’équation x² + y² − 4x + 2y − 4 = 0.",
  "a": "(x − 2)² − 4 + (y + 1)² − 1 − 4 = 0 ⇔ (x − 2)² + (y + 1)² = 9 : cercle de centre Ω(2 ; −1) et de rayon 3."
 },
 {
  "q": "Identifier la courbe d’équation 4x² + 9y² − 8x − 36y + 4 = 0 et donner ses sommets.",
  "a": "4(x − 1)² − 4 + 9(y − 2)² − 36 + 4 = 0 ⇔ 4(x − 1)² + 9(y − 2)² = 36 ⇔ (x − 1)²/9 + (y − 2)²/4 = 1.\nEllipse de centre Ω(1 ; 2), a = 3, b = 2. Sommets : (4 ; 2), (−2 ; 2), (1 ; 4), (1 ; 0)."
 },
 {
  "q": "Identifier la courbe d’équation y² − 2y − 4x − 7 = 0.",
  "a": "(y − 1)² − 1 − 4x − 7 = 0 ⇔ (y − 1)² = 4(x + 2). Parabole de sommet S(−2 ; 1), d’axe la droite y = 1, tournée vers les x positifs (paramètre p = 2)."
 },
 {
  "q": "Identifier la courbe d’équation x² − y² + 2x + 4y − 4 = 0.",
  "a": "(x + 1)² − 1 − [(y − 2)² − 4] − 4 = 0 ⇔ (x + 1)² − (y − 2)² = 1. Hyperbole de centre Ω(−1 ; 2), a = b = 1 (équilatère), asymptotes y − 2 = ±(x + 1)."
 }
])
_add('Chapitre 3 : Calcul vectoriel', [
 {
  "q": "Dans une base (i⃗ ; j⃗), u⃗(2 ; −3) et v⃗(−4 ; 6). Calculer det(u⃗ ; v⃗). Les vecteurs sont-ils colinéaires ?",
  "a": "det(u⃗ ; v⃗) = 2 × 6 − (−3)(−4) = 12 − 12 = 0 : u⃗ et v⃗ sont colinéaires (v⃗ = −2u⃗)."
 },
 {
  "q": "a⃗(1 ; 2) et b⃗(−1 ; 3). Calculer les coordonnées de w⃗ = 3a⃗ − 2b⃗ et sa norme dans une base orthonormée.",
  "a": "w⃗ = (3 + 2 ; 6 − 6) = (5 ; 0) ; ‖w⃗‖ = 5."
 },
 {
  "q": "ABC est un triangle, I le milieu de [AB] et J le milieu de [AC]. Démontrer, à l’aide de la relation de Chasles, que IJ⃗ = (1/2)BC⃗.",
  "a": "IJ⃗ = IA⃗ + AJ⃗ = (1/2)BA⃗ + (1/2)AC⃗ = (1/2)(BA⃗ + AC⃗) = (1/2)BC⃗. (La droite des milieux est parallèle à (BC) et IJ = BC/2.)"
 },
 {
  "q": "ABCD est un parallélogramme. E est le milieu de [BC] et F le milieu de [DC]. Exprimer AE⃗ et AF⃗ en fonction de AB⃗ et AD⃗, puis montrer que AE⃗ + AF⃗ = (3/2)AC⃗.",
  "a": "AE⃗ = AB⃗ + BE⃗ = AB⃗ + (1/2)BC⃗ = AB⃗ + (1/2)AD⃗ (car BC⃗ = AD⃗) ; AF⃗ = AD⃗ + DF⃗ = AD⃗ + (1/2)DC⃗ = AD⃗ + (1/2)AB⃗ (car DC⃗ = AB⃗).\nAE⃗ + AF⃗ = (3/2)AB⃗ + (3/2)AD⃗ = (3/2)(AB⃗ + AD⃗) = (3/2)AC⃗."
 }
])
_add('Chapitre 4 : Géométrie analytique', [
 {
  "q": "Déterminer le point d’intersection des droites D₁ : 2x − y − 1 = 0 et D₂ : x + y − 5 = 0.",
  "a": "Par addition : 3x − 6 = 0 ⇒ x = 2 ; y = 5 − 2 = 3. Les droites se coupent en I(2 ; 3)."
 },
 {
  "q": "Donner une équation cartésienne de la droite passant par A(1 ; −2) et parallèle à D : 3x + y − 4 = 0, puis une représentation paramétrique.",
  "a": "La droite cherchée a une équation 3x + y + c = 0 ; A : 3 − 2 + c = 0 ⇒ c = −1 : 3x + y − 1 = 0.\nVecteur directeur u⃗(1 ; −3) : x = 1 + t, y = −2 − 3t (t ∈ ℝ)."
 },
 {
  "q": "Donner une équation de la médiatrice du segment [AB] avec A(2 ; 1) et B(4 ; 5) (repère orthonormé).",
  "a": "Milieu I(3 ; 3) ; AB⃗(2 ; 4) est normal à la médiatrice : 2x + 4y + c = 0 avec I : 6 + 12 + c = 0 ⇒ c = −18. Médiatrice : x + 2y − 9 = 0."
 },
 {
  "q": "A(1 ; 3), B(2 ; 5), C(−1 ; −1). Montrer que A, B, C sont alignés et donner une équation de la droite qui les contient.",
  "a": "AB⃗(1 ; 2), AC⃗(−2 ; −4) : det = 1 × (−4) − 2 × (−2) = 0, donc alignés.\nM(x ; y) ∈ (AB) ⇔ det(AM⃗ ; AB⃗) = 0 ⇔ 2(x − 1) − (y − 3) = 0 ⇔ 2x − y + 1 = 0."
 }
])
_add('Chapitre 5 : Équations et systèmes', [
 {
  "q": "Résoudre dans ℝ : x⁴ − 10x² + 9 = 0.",
  "a": "X = x² ≥ 0 : X² − 10X + 9 = 0 ⇔ X = 1 ou X = 9 ⇔ x = ±1 ou x = ±3. S = {−3 ; −1 ; 1 ; 3}."
 },
 {
  "q": "Résoudre dans ℝ² par la méthode des déterminants : 2x + 3y = 7 ; 5x − 2y = 8.",
  "a": "D = 2 × (−2) − 3 × 5 = −19 ≠ 0. Dx = 7 × (−2) − 3 × 8 = −38 ; Dy = 2 × 8 − 7 × 5 = −19. x = 2, y = 1. S = {(2 ; 1)}."
 },
 {
  "q": "Résoudre dans ℝ³ : x + y + z = 6 ; x − y + 2z = 5 ; 2x + y − z = 1.",
  "a": "L₂ − L₁ : −2y + z = −1 ; L₃ − 2L₁ : −y − 3z = −11. De la première : z = 2y − 1 ; puis −y − 6y + 3 = −11 ⇔ y = 2, z = 3, x = 1. S = {(1 ; 2 ; 3)}."
 },
 {
  "q": "Sans résoudre l’équation 3x² − 7x + 2 = 0, calculer la somme S, le produit P de ses racines, puis 1/x₁ + 1/x₂.",
  "a": "Δ = 49 − 24 = 25 > 0 : deux racines. S = 7/3 ; P = 2/3. 1/x₁ + 1/x₂ = S/P = (7/3)/(2/3) = 7/2. (Les racines sont 2 et 1/3 : 1/2 + 3 = 7/2 ✓.)"
 }
])
_add('Chapitre 5 (suite) : Inéquations', [
 {
  "q": "Résoudre dans ℝ : a) x² − x − 6 < 0 ; b) −x² + 4x − 5 < 0.",
  "a": "a) Racines −2 et 3, a = 1 > 0 : négatif entre les racines. S = ]−2 ; 3[.\nb) Δ = 16 − 20 = −4 < 0 : le trinôme a toujours le signe de a = −1 < 0. S = ℝ."
 },
 {
  "q": "Résoudre dans ℝ : (x + 2)/(x − 1) ≥ 0.",
  "a": "Tableau de signes : x + 2 s’annule en −2, x − 1 en 1 (valeur interdite). Le quotient est positif ou nul pour x ≤ −2 ou x > 1. S = ]−∞ ; −2] ∪ ]1 ; +∞[."
 },
 {
  "q": "P(x) = x³ − 2x² − 5x + 6.\n1) Vérifier que 1 est racine et factoriser P(x).\n2) Étudier le signe de P(x).",
  "a": "1) P(1) = 1 − 2 − 5 + 6 = 0 ; P(x) = (x − 1)(x² − x − 6) = (x − 1)(x − 3)(x + 2).\n2) P(x) < 0 sur ]−∞ ; −2[ ∪ ]1 ; 3[ ; P(x) > 0 sur ]−2 ; 1[ ∪ ]3 ; +∞[ ; nul en −2, 1, 3."
 },
 {
  "q": "Déterminer m pour que l’équation x² − 2x + m = 0 admette deux solutions distinctes, puis pour qu’elle admette une solution double.",
  "a": "Δ = 4 − 4m. Deux solutions distinctes ⇔ Δ > 0 ⇔ m < 1. Solution double ⇔ m = 1 (x = 1)."
 }
])
_add('Chapitre 6 : Barycentre', [
 {
  "q": "A(1 ; 3) et B(4 ; 0). Calculer les coordonnées du barycentre G de {(A ; 2), (B ; 1)}.",
  "a": "x_G = (2 × 1 + 1 × 4)/3 = 2 ; y_G = (6 + 0)/3 = 2. G(2 ; 2)."
 },
 {
  "q": "A(0 ; 0), B(6 ; 0), C(0 ; 9). Déterminer le centre de gravité G du triangle ABC et vérifier que AG⃗ = (2/3)AI⃗ où I est le milieu de [BC].",
  "a": "G = bar{(A ; 1), (B ; 1), (C ; 1)} : G(2 ; 3). I(3 ; 4,5) ; (2/3)AI⃗ = (2/3)(3 ; 4,5) = (2 ; 3) = AG⃗ ✓."
 },
 {
  "q": "A(2 ; 1), B(5 ; 4). Déterminer G = bar{(A ; 3), (B ; −1)}. Exprimer AG⃗ en fonction de AB⃗.",
  "a": "Somme des coefficients 2 : x_G = (6 − 5)/2 = 1/2 ; y_G = (3 − 4)/2 = −1/2. G(1/2 ; −1/2).\nAG⃗ = (−1/2)AB⃗ (car AG⃗ = (b/(a + b))AB⃗ = (−1/2)AB⃗) : (−3/2 ; −3/2) ✓."
 },
 {
  "q": "ABC est un triangle. G = bar{(A ; 1), (B ; 2), (C ; 1)}. Soit I le milieu de [AC]. Montrer que G est le milieu de [BI].",
  "a": "Associativité : bar{(A ; 1), (C ; 1)} = I avec le poids 2. Donc G = bar{(I ; 2), (B ; 2)} : G est le milieu de [BI]."
 }
])
_add('Chapitre 7 : Angles orientés — Trigonométrie', [
 {
  "q": "1) Donner la mesure principale de 47π/6.\n2) Calculer cos(5π/6), sin(7π/4) et tan(2π/3).",
  "a": "1) 47π/6 = 8π − π/6 : mesure principale −π/6.\n2) cos(5π/6) = −cos(π/6) = −√3/2 ; sin(7π/4) = −sin(π/4) = −√2/2 ; tan(2π/3) = −tan(π/3) = −√3."
 },
 {
  "q": "x ∈ [π/2 ; π] et sin x = 12/13. Calculer cos x et tan x.",
  "a": "cos²x = 1 − 144/169 = 25/169 ; x ∈ [π/2 ; π] donc cos x ≤ 0 : cos x = −5/13 ; tan x = (12/13)/(−5/13) = −12/5."
 },
 {
  "q": "Résoudre dans ℝ, puis dans [0 ; 2π[ : 2cos x − √2 = 0.",
  "a": "cos x = √2/2 = cos(π/4) ⇔ x = π/4 + 2kπ ou x = −π/4 + 2kπ (k ∈ ℤ). Dans [0 ; 2π[ : S = {π/4 ; 7π/4}."
 },
 {
  "q": "Montrer que pour tout réel x : cos⁴x − sin⁴x = 2cos²x − 1.",
  "a": "cos⁴x − sin⁴x = (cos²x − sin²x)(cos²x + sin²x) = cos²x − sin²x = cos²x − (1 − cos²x) = 2cos²x − 1."
 }
])
_add('Chapitre 8 : Généralités sur les fonctions', [
 {
  "q": "Déterminer l’ensemble de définition de : a) f(x) = (2x − 1)/(x² − 4) ; b) g(x) = √(4 − x²) ; c) h(x) = 1/√(x − 3).",
  "a": "a) x² − 4 ≠ 0 : D = ℝ ∖ {−2 ; 2}.\nb) 4 − x² ≥ 0 ⇔ −2 ≤ x ≤ 2 : D = [−2 ; 2].\nc) x − 3 > 0 : D = ]3 ; +∞[."
 },
 {
  "q": "Étudier la parité de : a) f(x) = x³ − 2x ; b) g(x) = x² + |x| ; c) h(x) = x² + x.",
  "a": "Les trois sont définies sur ℝ (symétrique par rapport à 0).\na) f(−x) = −x³ + 2x = −f(x) : impaire.\nb) g(−x) = x² + |x| = g(x) : paire.\nc) h(−1) = 0 et h(1) = 2 : ni paire ni impaire."
 },
 {
  "q": "f(x) = 2x + 1 et g(x) = x². Calculer (g∘f)(x) et (f∘g)(x). A-t-on g∘f = f∘g ?",
  "a": "(g∘f)(x) = (2x + 1)² = 4x² + 4x + 1 ; (f∘g)(x) = 2x² + 1. Pour x = 1 : 9 ≠ 3 : g∘f ≠ f∘g."
 },
 {
  "q": "f(x) = (2x − 1)/(x + 3) pour x ≠ −3.\n1) Montrer que f(x) = 2 − 7/(x + 3).\n2) En déduire le sens de variation de f sur ]−3 ; +∞[.",
  "a": "1) 2 − 7/(x + 3) = (2x + 6 − 7)/(x + 3) = (2x − 1)/(x + 3).\n2) Si −3 < a < b : 0 < a + 3 < b + 3 ⇒ 1/(a + 3) > 1/(b + 3) ⇒ −7/(a + 3) < −7/(b + 3) ⇒ f(a) < f(b) : f est croissante sur ]−3 ; +∞[."
 }
])
_add('Chapitre 8 (suite) : Fonctions de référence', [
 {
  "q": "f(x) = −x² + 4x − 1.\n1) Mettre f sous forme canonique.\n2) En déduire le tableau de variations et le maximum de f.",
  "a": "1) f(x) = −(x² − 4x) − 1 = −[(x − 2)² − 4] − 1 = −(x − 2)² + 3.\n2) f croissante sur ]−∞ ; 2], décroissante sur [2 ; +∞[ ; maximum f(2) = 3."
 },
 {
  "q": "f(x) = 2x² − 12x + 10.\n1) Forme canonique et sommet de la parabole.\n2) Points d’intersection avec l’axe des abscisses.",
  "a": "1) f(x) = 2(x² − 6x) + 10 = 2(x − 3)² − 18 + 10 = 2(x − 3)² − 8. Sommet S(3 ; −8).\n2) f(x) = 0 ⇔ (x − 3)² = 4 ⇔ x = 1 ou x = 5 : points (1 ; 0) et (5 ; 0)."
 },
 {
  "q": "f(x) = |x − 1| + |x + 1|. Exprimer f(x) sans valeur absolue sur chaque intervalle et décrire sa courbe.",
  "a": "x ≤ −1 : f(x) = −(x − 1) − (x + 1) = −2x.\n−1 ≤ x ≤ 1 : f(x) = −(x − 1) + (x + 1) = 2.\nx ≥ 1 : f(x) = 2x.\nLa courbe est une ligne brisée : demi-droite de pente −2, segment horizontal y = 2 sur [−1 ; 1], demi-droite de pente 2 ; f est paire."
 },
 {
  "q": "Résoudre graphiquement puis algébriquement x² < x + 6 (comparer la parabole y = x² et la droite y = x + 6).",
  "a": "x² − x − 6 < 0 ⇔ (x + 2)(x − 3) < 0 ⇔ −2 < x < 3. La parabole est au-dessous de la droite entre les points d’intersection (−2 ; 4) et (3 ; 9). S = ]−2 ; 3[."
 }
])
_add('Chapitre 9 : Produit scalaire', [
 {
  "q": "ABC est un triangle avec AB = 4, AC = 6, BC = 5. Calculer AB⃗ · AC⃗ et cos Â.",
  "a": "AB⃗ · AC⃗ = (AB² + AC² − BC²)/2 = (16 + 36 − 25)/2 = 27/2. cos Â = (27/2)/(4 × 6) = 27/48 = 9/16."
 },
 {
  "q": "Dans un repère orthonormé, u⃗(2 ; 1) et v⃗(−1 ; 3). Calculer u⃗ · v⃗. Les vecteurs sont-ils orthogonaux ? Trouver a tel que w⃗(a ; 4) soit orthogonal à u⃗.",
  "a": "u⃗ · v⃗ = −2 + 3 = 1 ≠ 0 : non orthogonaux.\nu⃗ · w⃗ = 2a + 4 = 0 ⇔ a = −2."
 },
 {
  "q": "Calculer la distance du point A(2 ; −1) à la droite D : 4x − 3y + 4 = 0.",
  "a": "d = |4 × 2 − 3 × (−1) + 4|/√(16 + 9) = 15/5 = 3."
 },
 {
  "q": "C est le cercle de centre Ω(1 ; 2) et de rayon 5.\n1) Écrire une équation de C.\n2) Vérifier que A(4 ; 6) ∈ C et donner une équation de la tangente à C en A.",
  "a": "1) (x − 1)² + (y − 2)² = 25 ⇔ x² + y² − 2x − 4y − 20 = 0.\n2) 9 + 16 = 25 ✓. La tangente est perpendiculaire à ΩA⃗(3 ; 4) en A : 3(x − 4) + 4(y − 6) = 0 ⇔ 3x + 4y − 36 = 0."
 }
])
_add('Chapitre 10 : Transformations géométriques', [
 {
  "q": "t est la translation de vecteur u⃗(3 ; −2).\n1) Image de A(1 ; 4).\n2) Équation de l’image de la droite D : 2x − y + 1 = 0.",
  "a": "1) A′(4 ; 2).\n2) M′(x ; y) ∈ D′ ⇔ M(x − 3 ; y + 2) ∈ D ⇔ 2(x − 3) − (y + 2) + 1 = 0 ⇔ 2x − y − 7 = 0 (droite parallèle à D)."
 },
 {
  "q": "h est l’homothétie de centre Ω(1 ; 1) et de rapport 3. Déterminer l’image A′ de A(2 ; 3), puis l’image du segment [ΩA] et sa longueur.",
  "a": "ΩA′⃗ = 3ΩA⃗ = 3(1 ; 2) = (3 ; 6) : A′(4 ; 7). L’image de [ΩA] est [ΩA′], de longueur 3ΩA = 3√5."
 },
 {
  "q": "s est la symétrie de centre I(2 ; −1). Déterminer l’image de A(5 ; 1) et l’image de la droite (IA).",
  "a": "I est le milieu de [AA′] : A′(2 × 2 − 5 ; 2 × (−1) − 1) = (−1 ; −3). La droite (IA) passe par le centre : elle est globalement invariante."
 },
 {
  "q": "Quelle est la nature de la composée de deux symétries centrales de centres A et B ? Application : A(0 ; 0), B(2 ; 1), image de M(1 ; 3) par s_B ∘ s_A.",
  "a": "s_B ∘ s_A est la translation de vecteur 2AB⃗.\nApplication : 2AB⃗ = (4 ; 2) : l’image de M est (5 ; 5). (Vérification : s_A(M) = (−1 ; −3), puis s_B(−1 ; −3) = (5 ; 5).)"
 }
])
_add('Chapitre 11 : Arithmétique dans ℕ', [
 {
  "q": "1) Donner la liste des diviseurs de 72 et leur nombre.\n2) Vérifier ce nombre avec la décomposition 72 = 2³ × 3².",
  "a": "1) 1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36, 72 : 12 diviseurs.\n2) (3 + 1)(2 + 1) = 12 ✓."
 },
 {
  "q": "Un nombre n compris entre 100 et 200 donne un reste 3 dans la division par 4, par 5 et par 6. Déterminer n.",
  "a": "n − 3 est divisible par 4, 5 et 6, donc par PPCM(4 ; 5 ; 6) = 60 : n = 60k + 3. Entre 100 et 200 : n = 123 ou n = 183."
 },
 {
  "q": "1) Effectuer la division euclidienne de 2026 par 17.\n2) 323 est-il premier ? Et 227 ?",
  "a": "1) 2026 = 17 × 119 + 3 (17 × 119 = 2023).\n2) 323 = 17 × 19 : non premier. 227 : non divisible par 2, 3, 5, 7, 11, 13 (et 17² = 289 > 227) : 227 est premier."
 },
 {
  "q": "Montrer que pour tout entier naturel n, n³ − n est divisible par 6.",
  "a": "n³ − n = (n − 1)n(n + 1) : produit de trois entiers consécutifs. Parmi eux il y a un multiple de 2 et un multiple de 3 ; 2 et 3 étant premiers entre eux, le produit est divisible par 6."
 }
])
_add('Chapitre 12 : Géométrie dans l’espace', [
 {
  "q": "A(1 ; 2 ; −1) et B(3 ; 0 ; 1). Calculer les coordonnées du milieu I de [AB] et la longueur AB.",
  "a": "I(2 ; 1 ; 0). AB⃗(2 ; −2 ; 2) : AB = √(4 + 4 + 4) = 2√3."
 },
 {
  "q": "Déterminer l’intersection de la droite D : x = 1 + t, y = 2 − t, z = 3t et du plan P : 2x − y + 3z − 12 = 0.",
  "a": "On remplace : 2(1 + t) − (2 − t) + 3 × 3t − 12 = 0 ⇔ 12t − 12 = 0 ⇔ t = 1. La droite coupe le plan au point I(2 ; 1 ; 3) (vérification : 4 − 1 + 9 − 12 = 0)."
 },
 {
  "q": "Une sphère a un rayon de 3 cm. Calculer son aire et son volume. Que remarque-t-on ?",
  "a": "Aire : 4πR² = 36π cm² ; volume : (4/3)πR³ = 36π cm³. Les deux nombres sont égaux (pour R = 3 uniquement, avec ces unités)."
 },
 {
  "q": "ABCDEFGH est un cube d’arête a (ABCD face du bas, E au-dessus de A). Calculer la longueur de la diagonale de face [AC], puis celle de la grande diagonale [AG]. Application numérique pour a = 5 cm.",
  "a": "ABC est rectangle en B : AC² = a² + a² ⇒ AC = a√2.\n(CG) est orthogonale au plan (ABC), donc ACG est rectangle en C : AG² = AC² + CG² = 2a² + a² ⇒ AG = a√3.\nPour a = 5 cm : AC = 5√2 ≈ 7,07 cm ; AG = 5√3 ≈ 8,66 cm."
 }
])
_add('Chapitre 13 : Applications', [
 {
  "q": "f : ℝ → ℝ, f(x) = 3x − 2.\n1) Montrer que f est bijective.\n2) Déterminer sa bijection réciproque.",
  "a": "1) Pour tout y réel, l’équation 3x − 2 = y a une unique solution x = (y + 2)/3 : f est bijective.\n2) f⁻¹ : ℝ → ℝ, f⁻¹(y) = (y + 2)/3."
 },
 {
  "q": "k : ℕ → ℕ, k(n) = n + 1. k est-elle injective ? surjective ? Même question pour k : ℤ → ℤ, k(n) = n + 1.",
  "a": "Sur ℕ : n + 1 = m + 1 ⇒ n = m : injective ; 0 n’a pas d’antécédent dans ℕ : non surjective.\nSur ℤ : tout entier m a l’unique antécédent m − 1 ∈ ℤ : k est bijective (k⁻¹(m) = m − 1)."
 },
 {
  "q": "E = {1 ; 2 ; 3} et F = {a ; b}. Combien y a-t-il d’applications de E dans F ? Combien sont surjectives ? Peut-il en exister une injective ?",
  "a": "Applications : 2³ = 8. Non surjectives : les 2 applications constantes ; surjectives : 8 − 2 = 6.\nInjective impossible : card E = 3 > card F = 2."
 },
 {
  "q": "f(x) = 2x + 1 et g(x) = (x − 1)/2. Calculer f∘g et g∘f. Conclure.",
  "a": "(f∘g)(x) = 2 × (x − 1)/2 + 1 = x ; (g∘f)(x) = (2x + 1 − 1)/2 = x. f et g sont des bijections réciproques l’une de l’autre."
 }
])
_add('Chapitre 14 : Dénombrement', [
 {
  "q": "Un club de 10 membres élit un président, un trésorier et un secrétaire (trois personnes distinctes).\n1) Combien de bureaux possibles ?\n2) Combien de façons de choisir 3 membres pour un comité (sans fonctions) ?",
  "a": "1) A₁₀³ = 10 × 9 × 8 = 720.\n2) C₁₀³ = 720/3! = 120."
 },
 {
  "q": "Un code est formé de 3 symboles choisis parmi 4 couleurs (répétitions autorisées). Combien de codes ? Combien ont trois couleurs différentes ?",
  "a": "3-listes : 4³ = 64. Couleurs différentes : A₄³ = 4 × 3 × 2 = 24."
 },
 {
  "q": "Une urne contient 7 boules rouges et 5 vertes. On tire simultanément 5 boules. Combien de tirages contiennent exactement 3 rouges ?",
  "a": "C₇³ × C₅² = 35 × 10 = 350."
 },
 {
  "q": "Combien d’anagrammes du mot « BALADE » ? (6 lettres dont deux A)",
  "a": "Si toutes les lettres étaient distinctes : 6! = 720. Les deux A sont identiques : 720/2! = 360 anagrammes."
 }
])
_add('Chapitre 15 : Statistiques', [
 {
  "q": "Notes de 10 élèves : 8 ; 10 ; 10 ; 12 ; 12 ; 12 ; 14 ; 15 ; 15 ; 17.\n1) Calculer la moyenne et la médiane.\n2) Calculer la variance et l’écart type.",
  "a": "1) Somme 125 : moyenne 12,5. Médiane : moyenne des 5e et 6e valeurs : (12 + 12)/2 = 12.\n2) Moyenne des carrés : (64 + 100 + 100 + 144 × 3 + 196 + 225 × 2 + 289)/10 = 1631/10 = 163,1. V = 163,1 − 156,25 = 6,85 ; σ = √6,85 ≈ 2,62."
 },
 {
  "q": "Nombre d’enfants par famille dans un quartier (20 familles) : 0 (3 familles) ; 1 (7) ; 2 (5) ; 3 (4) ; 4 (1). Calculer la moyenne et le mode.",
  "a": "Moyenne : (0 + 7 + 10 + 12 + 4)/20 = 33/20 = 1,65 enfant. Mode : 1 (effectif 7)."
 },
 {
  "q": "Une moyenne trimestrielle est calculée avec les coefficients : devoir 1 (coef 2) : 12 ; devoir 2 (coef 3) : 14 ; composition (coef 5) : 9. Calculer la moyenne pondérée.",
  "a": "(2 × 12 + 3 × 14 + 5 × 9)/10 = (24 + 42 + 45)/10 = 111/10 = 11,1."
 },
 {
  "q": "On multiplie toutes les valeurs d’une série de moyenne 8 et d’écart type 1,5 par 2, puis on ajoute 1. Quelles sont la nouvelle moyenne et le nouvel écart type ?",
  "a": "Moyenne : 2 × 8 + 1 = 17. Écart type : |2| × 1,5 = 3 (l’ajout de 1 ne change pas la dispersion)."
 }
])
