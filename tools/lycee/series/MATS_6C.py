# Série d'exercices de fin de chapitre — Mathématiques 6C.
# k = "book" : exercice du manuel (src = page et numéro) ; "extra" : exercice du même type ; "int" : situation d'intégration.
SERIES = {}

SERIES["Chapitre 1 : Exercices (polynômes et fractions)"] = [
 {"k": "book", "src": "p. 14, ex. 1", "q": "Vrai ou faux ? Justifier ou donner un contre-exemple.\n1) Si une fonction polynôme est de degré 3, son carré est de degré 9.\n2) Une fonction polynôme admet toujours une racine réelle.\n3) P(x) = x⁵ + x⁴ + 7x + 1 n’a pas de racine positive.\n4) Deux fonctions polynômes qui ont les mêmes racines sont égales.\n5) Si α est racine de R et de S, alors R(x) − S(x) est factorisable par x − α.",
  "a": "1) Faux : le carré est de degré 6 (exemple x³ ↦ x⁶).\n2) Faux : x² + 1 n’a pas de racine réelle.\n3) Vrai : pour x ≥ 0, P(x) ≥ 1 > 0.\n4) Faux : x et 2x ont la même racine 0 mais sont différents.\n5) Vrai : (R − S)(α) = 0, donc R − S est divisible par x − α."},
 {"k": "book", "src": "p. 14, ex. 3", "q": "Quotient et reste de la division de P(x) par x − a : 1) x³ + 5x² − x + 1 par x + 1 ; 2) 4x³ − 5x² − 2x + 3 par x − 2 ; 3) x⁴ + 5x³ − x + 1 par x − 1.",
  "a": "Tableau de Hörner :\n1) Q = x² + 4x − 5, R = 6 (= P(−1)).\n2) Q = 4x² + 3x + 4, R = 11 (= P(2)).\n3) Q = x³ + 6x² + 6x + 5, R = 6 (= P(1))."},
 {"k": "book", "src": "p. 14, ex. 4", "q": "P(x) = x⁵ − 3x⁴ + 4x³ − 12x² − 5x + 15 (Correction : le manuel écrit « − 15 » ; avec ce signe, P(3) = −30 et 3 n’est pas racine).\n1) Montrer que 3 est une racine de P.\n2) Déterminer Q tel que P(x) = (x − 3)Q(x), puis factoriser P(x) au maximum.",
  "a": "1) P(3) = 243 − 243 + 108 − 108 − 15 + 15 = 0.\n2) P(x) = x⁴(x − 3) + 4x²(x − 3) − 5(x − 3) = (x − 3)(x⁴ + 4x² − 5). Q(x) = x⁴ + 4x² − 5 = (x² − 1)(x² + 5), donc P(x) = (x − 3)(x − 1)(x + 1)(x² + 5)."},
 {"k": "book", "src": "p. 14, ex. 5", "q": "P(x) = 2x³ + 7x² + 2x − 3.\n1) Calculer P(−3) puis déterminer Q tel que P(x) = (x + 3)Q(x) (Correction : le manuel écrit (x − 3) ; c’est −3 qui est racine).\n2) On suppose |x| ≤ 1 : montrer que |2x² + x − 1| ≤ 2 et |x + 3| ≤ 4, et en déduire |P(x)| ≤ 8.",
  "a": "1) P(−3) = −54 + 63 − 6 − 3 = 0. Hörner avec −3 : Q(x) = 2x² + x − 1.\n2) Sur [−1 ; 1], 2x² + x − 1 varie entre son minimum −9/8 (en x = −1/4) et son maximum 2 (en x = 1) : |2x² + x − 1| ≤ 2. Et 2 ≤ x + 3 ≤ 4. Donc |P(x)| = |x + 3| × |2x² + x − 1| ≤ 4 × 2 = 8."},
 {"k": "book", "src": "p. 14, ex. 6", "q": "P(x) = 2x⁴ − ax + b.\n1) Montrer que P est divisible par x − 2 si et seulement si 2a − b = 2⁵.\n2) On suppose 2a − b = 32. a) Déterminer Q tel que P = (x − 2)Q. b) Déterminer a tel que Q soit divisible par x + 1. c) Pour a = 10, factoriser P en produit de trois polynômes.",
  "a": "1) P(2) = 32 − 2a + b = 0 ⇔ 2a − b = 32.\n2) a) Hörner avec 2 : Q(x) = 2x³ + 4x² + 8x + 16 − a.\nb) Q(−1) = −2 + 4 − 8 + 16 − a = 10 − a = 0 ⇔ a = 10.\nc) a = 10, b = −12 : Q(x) = (x + 1)(2x² + 2x + 6), donc P(x) = 2(x − 2)(x + 1)(x² + x + 3)."},
 {"k": "book", "src": "p. 14, ex. 10", "q": "Le polynôme x³ + 4x² − 5x + 8 a trois racines a, b, c. Sans les calculer, déterminer a + b + c, abc et 1/a + 1/b + 1/c.",
  "a": "x³ + 4x² − 5x + 8 = (x − a)(x − b)(x − c) : a + b + c = −4 ; ab + bc + ca = −5 ; abc = −8. Donc 1/a + 1/b + 1/c = (ab + bc + ca)/abc = 5/8."},
 {"k": "extra", "src": "", "q": "Décomposer en éléments simples F(x) = (3x + 1)/((x − 1)(x + 2)).",
  "a": "F(x) = a/(x − 1) + b/(x + 2) avec 3x + 1 = a(x + 2) + b(x − 1). x = 1 : 4 = 3a ⇒ a = 4/3 ; x = −2 : −5 = −3b ⇒ b = 5/3. F(x) = (4/3)/(x − 1) + (5/3)/(x + 2)."},
 {"k": "int", "src": "", "q": "Une entreprise produit x tonnes (0 ≤ x ≤ 6). Le coût est C(x) = x³ − 6x² + 15x et la recette R(x) = 10x (en millions d’UM).\n1) Montrer que le bénéfice est B(x) = −x(x − 1)(x − 5).\n2) Pour quelles productions l’entreprise gagne-t-elle de l’argent ?",
  "a": "1) B(x) = 10x − x³ + 6x² − 15x = −x³ + 6x² − 5x = −x(x² − 6x + 5) = −x(x − 1)(x − 5).\n2) Tableau de signes sur [0 ; 6] : B(x) > 0 ⇔ 1 < x < 5. Il faut produire entre 1 et 5 tonnes."},
]

SERIES["Chapitre 2 : Exercices (équations, systèmes, matrices)"] = [
 {"k": "book", "src": "p. 29, ex. 5", "q": "(E) : x⁴ − 8x³ − 5x² − 8x + 1 = 0.\n1) Montrer que (E) ⇔ X = x + 1/x et X² − 8X − 7 = 0.\n2) Résoudre (E) dans ℝ.",
  "a": "1) 0 n’est pas racine ; on divise par x² : (x² + 1/x²) − 8(x + 1/x) − 5 = 0 et x² + 1/x² = X² − 2, d’où X² − 8X − 7 = 0.\n2) X = 4 ± √23. x + 1/x = X ⇔ x² − Xx + 1 = 0, qui a des solutions si |X| ≥ 2. X = 4 − √23 ≈ −0,80 ne convient pas ; X = 4 + √23 donne x = (4 + √23 ± √(35 + 8√23))/2 (deux solutions réelles positives)."},
 {"k": "book", "src": "p. 29, ex. 13", "q": "A(−3 ; 2), B(0 ; −3), C(2 ; 2).\n1) Déterminer une équation des droites (AB), (AC) et (BC).\n2) Donner un système d’inéquations définissant l’intérieur du triangle ABC.",
  "a": "1) (AB) : 5x + 3y + 9 = 0 ; (AC) : y = 2 ; (BC) : 5x − 2y − 6 = 0.\n2) On teste le centre de gravité (−1/3 ; 1/3) : intérieur défini par 5x + 3y + 9 > 0, y < 2 et 5x − 2y − 6 < 0."},
 {"k": "book", "src": "p. 29, ex. 15", "q": "Résoudre dans ℝ : a) √(2x² + 5x − 7) = √(x² − x − 2) ; b) 2√(x(x − 3)) < 2x + 2.",
  "a": "a) Conditions : 2x² + 5x − 7 = (2x + 7)(x − 1) ≥ 0 et (x − 2)(x + 1) ≥ 0, soit x ≤ −7/2 ou x ≥ 2. En élevant au carré : x² + 6x − 5 = 0 ⇔ x = −3 ± √14. Seul −3 − √14 ≈ −6,74 vérifie les conditions. S = {−3 − √14}.\nb) Condition x ≤ 0 ou x ≥ 3, et il faut 2x + 2 > 0. Alors 4x² − 12x < 4x² + 8x + 4 ⇔ x > −1/5. S = ]−1/5 ; 0] ∪ [3 ; +∞[."},
 {"k": "book", "src": "p. 29, ex. 17", "q": "(E) : ax² + 2x + c = 0 avec a et c entiers, a ∈ [−3 ; 3] ∖ {0} et c ∈ [−3 ; 3]. Trouver les couples (a ; c) tels que : (E) admet une solution unique ; (E) admet 0 comme solution ; (E) admet 0 et 2 comme solutions.",
  "a": "Solution unique : Δ = 4 − 4ac = 0 ⇔ ac = 1 : (1 ; 1) et (−1 ; −1).\n0 solution : c = 0, avec a ∈ {−3 ; −2 ; −1 ; 1 ; 2 ; 3} : 6 couples.\n0 et 2 : c = 0 et 4a + 4 = 0 ⇒ a = −1 : (−1 ; 0)."},
 {"k": "book", "src": "p. 29, ex. 18", "q": "Déterminer m pour que les équations aient deux solutions strictement positives : a) 2x² + mx + 2 = 0 ; b) (m − 3)x² + (2m − 1)x − 2 + 4m = 0.",
  "a": "a) Δ = m² − 16 > 0, P = 1 > 0, S = −m/2 > 0 ⇒ m < −4.\nb) m ≠ 3. Δ = −12m² + 52m − 23 > 0 ⇔ 1/2 < m < 23/6. P = (4m − 2)/(m − 3) > 0 ⇔ m < 1/2 ou m > 3. S = −(2m − 1)/(m − 3) > 0 ⇔ 1/2 < m < 3. Les conditions sur P et S sont incompatibles : aucune valeur de m ne convient."},
 {"k": "book", "src": "p. 29, ex. 19", "q": "Résoudre dans ℝ² : x² + y² = 20 et x/y + y/x = 5/2.",
  "a": "x/y + y/x = (x² + y²)/(xy) = 20/(xy) = 5/2 ⇒ xy = 8. (x + y)² = 20 + 16 = 36 ⇒ x + y = ±6. x, y racines de X² − 6X + 8 = 0 (2 et 4) ou de X² + 6X + 8 = 0 (−2 et −4). S = {(2 ; 4) ; (4 ; 2) ; (−2 ; −4) ; (−4 ; −2)}."},
 {"k": "extra", "src": "", "q": "Calculer le déterminant du système puis le résoudre : x + 2y − z = 2 ; 2x − y + z = 3 ; x + y + z = 6.",
  "a": "Δ = 1(−1 − 1) − 2(2 − 1) + (−1)(2 + 1) = −7 ≠ 0 : solution unique. z = 6 − x − y ; on obtient 2x + 3y = 8 et x − 2y = −3, d’où y = 2, x = 1, z = 3. S = {(1 ; 2 ; 3)}."},
 {"k": "int", "src": "", "q": "Une librairie vend des cahiers, des stylos et des règles. Trois clients paient : 3 cahiers + 2 stylos + 1 règle = 650 UM ; 2 cahiers + 3 stylos + 2 règles = 620 UM ; 1 cahier + 1 stylo + 3 règles = 350 UM.\n1) Écrire le système.\n2) Trouver le prix de chaque article.",
  "a": "1) 3c + 2s + r = 650 ; 2c + 3s + 2r = 620 ; c + s + 3r = 350.\n2) De la 3e : c = 350 − s − 3r. En remplaçant : −s − 8r = −400 et s − 4r = −80. D’où r = 40, s = 80, c = 150. Un cahier coûte 150 UM, un stylo 80 UM, une règle 40 UM."},
]

SERIES["Chapitre 3 : Continuité et théorème des valeurs intermédiaires"] = [
 {"k": "book", "src": "p. 49, ex. 6", "q": "Limites en +∞ et −∞ : a) f(x) = 4x³ + 3x² − 1 ; b) f(x) = −x⁶ − x² + 4 ; c) f(x) = (4x − 5)/(2x + 3) ; d) f(x) = (x² + 4)/(x³ − 1).",
  "a": "On garde les termes de plus haut degré.\na) +∞ en +∞, −∞ en −∞. b) −∞ en ±∞. c) 4x/2x → 2 en ±∞. d) x²/x³ = 1/x → 0 en ±∞."},
 {"k": "book", "src": "p. 49, ex. 7", "q": "Limites en x₀ : a) 3/(x − 2)² en 2 ; b) (x² − 4)/(x + 2) en −2 ; c) (x² + 3x − 4)/(x² − 1) en −1.",
  "a": "a) Le dénominateur tend vers 0⁺ : +∞.\nb) (x² − 4)/(x + 2) = x − 2 → −4.\nc) Le numérateur tend vers −6 ; (x − 1)(x + 1) → 0⁺ à gauche de −1 et 0⁻ à droite : limite −∞ à gauche, +∞ à droite."},
 {"k": "book", "src": "p. 49, ex. 8", "q": "Limites en x₀ : a) (x − 4)/(√x − 2) en 4 ; b) (√(x + 2) − 2)/(x − 2) en 2 ; c) x/(√(1 + x²) − 1) en 0.",
  "a": "a) x − 4 = (√x − 2)(√x + 2) : la fonction vaut √x + 2 → 4.\nb) Expression conjuguée : 1/(√(x + 2) + 2) → 1/4.\nc) x(√(1 + x²) + 1)/x² = (√(1 + x²) + 1)/x : +∞ en 0⁺ et −∞ en 0⁻."},
 {"k": "book", "src": "p. 49, ex. 9", "q": "Limites : a) √(x² + x) − √(x² + 1) en +∞ ; b) x + 2 + √(x² − 3x + 1) en −∞.",
  "a": "a) (x − 1)/(√(x² + x) + √(x² + 1)) ; en divisant par x : → 1/2.\nb) x + √(x² − 3x + 1) = (3x − 1)/(x − √(x² − 3x + 1)) ; en −∞, √(x² − 3x + 1) = −x√(1 − 3/x + 1/x²), le dénominateur ≈ 2x : limite 3/2. Donc la limite est 2 + 3/2 = 7/2."},
 {"k": "book", "src": "p. 49, ex. 10", "q": "Calculer en 0 : a) x/sin x ; b) tan x/x ; c) sin 3x/(2x) ; d) tan 2x/(5x) ; e) sin 3x/sin 5x ; f) sin 2x/(x cos x).",
  "a": "On utilise lim sin u/u = 1 et lim tan u/u = 1.\na) 1. b) 1. c) (3/2) × sin 3x/(3x) → 3/2. d) 2/5. e) (3x/5x) × … → 3/5. f) 2 × (sin 2x/2x)/cos x → 2."},
 {"k": "book", "src": "p. 49, ex. 11 et 12", "q": "1) Étudier la continuité en 2 de f(x) = x² + 4 (x ≤ 2), 3x + 2 (x > 2).\n2) Prolongements par continuité éventuels : a) (x² − 3x + 2)/(3x² − 7x + 2) en 2 ; b) x/|x| en 0 ; c) (x − √x)/√x en 0.",
  "a": "1) f(2) = 8 et lim (x → 2⁺) (3x + 2) = 8 : f est continue en 2.\n2) a) (x − 1)(x − 2)/((3x − 1)(x − 2)) → 1/5 : on pose f(2) = 1/5.\nb) Limites −1 à gauche et 1 à droite : pas de prolongement.\nc) La fonction vaut √x − 1 → −1 : on pose f(0) = −1 (prolongement à droite)."},
 {"k": "extra", "src": "", "q": "Montrer que x³ + x − 1 = 0 a une solution unique α dans [0 ; 1], puis donner un encadrement de α d’amplitude 0,1.",
  "a": "f(x) = x³ + x − 1 est continue et strictement croissante ; f(0) = −1 < 0 < f(1) = 1 : solution unique α (théorème des valeurs intermédiaires). f(0,6) = −0,184 et f(0,7) = 0,043 : 0,6 < α < 0,7."},
 {"k": "int", "src": "", "q": "On sort un plat du four. Sa température (en °C) après t minutes est T(t) = (20t + 80)/(t + 1).\n1) Quelle est la température à la sortie du four ?\n2) Calculer la limite de T en +∞ et l’interpréter.\n3) Au bout de combien de temps le plat est-il à 30 °C ?",
  "a": "1) T(0) = 80 °C.\n2) T(t) → 20t/t = 20 : la température tend vers celle de la pièce, 20 °C.\n3) 20t + 80 = 30(t + 1) ⇔ t = 5 min."},
]

SERIES["Chapitre 4 : Barycentre d’un système de points pondérés"] = [
 {"k": "book", "src": "p. 58, ex. 19", "q": "ABC est rectangle isocèle en A avec AB = AC = a ; I est le milieu de [BC].\n1) G est le barycentre de (A ; 4), (B ; −1), (C ; −1). Déterminer sa position.\n2) Déterminer l’ensemble des points M tels que 4MA² − MB² − MC² = a².",
  "a": "1) AG⃗ = (−AB⃗ − AC⃗)/2 = −AI⃗ : G est le symétrique de I par rapport à A.\n2) Repère (A ; B ; C) : G(−a/2 ; −a/2), GA² = a²/2, GB² = GC² = 5a²/2. 4MA² − MB² − MC² = 2MG² + 4GA² − GB² − GC² = 2MG² − 3a². L’égalité donne MG² = 2a² : c’est le cercle de centre G et de rayon a√2."},
 {"k": "book", "src": "p. 58, ex. 21", "q": "AB = 4 cm ; G = bar{(A ; 7), (B ; −3)}.\n1) Construire G. 2) Réduire 7MA⃗ − 3MB⃗. 3) Réduire 5MA⃗ − MB⃗ avec un barycentre H. 4) Ensemble des M tels que ‖7MA⃗ − 3MB⃗‖ = ‖5MA⃗ − MB⃗‖.",
  "a": "1) AG⃗ = (−3/4)AB⃗ : G est sur (AB), du côté opposé à B, à 3 cm de A.\n2) 7MA⃗ − 3MB⃗ = 4MG⃗.\n3) H = bar{(A ; 5), (B ; −1)} : AH⃗ = (−1/4)AB⃗ (à 1 cm de A, côté opposé à B) et 5MA⃗ − MB⃗ = 4MH⃗.\n4) MG = MH : médiatrice de [GH], perpendiculaire à (AB) au point situé à 2 cm de A du côté opposé à B."},
 {"k": "book", "src": "p. 58, ex. 22", "q": "ABC est un triangle de centre de gravité G ; AP⃗ = (1/3)AB⃗, AR⃗ = (1/3)AC⃗, BU⃗ = (1/3)BC⃗, BV⃗ = (2/3)BC⃗ (et de même Q, S).\n1) Démontrer que P = bar{(A ; 2), (B ; 1)} et V = bar{(C ; 2), (B ; 1)}.\n2) En déduire que G est le milieu de [PV].\n3) Sachant que G est aussi le milieu de [RU], démontrer que RPUV est un parallélogramme.",
  "a": "1) AP⃗ = (1/3)AB⃗ ⇔ P = bar{(A ; 2), (B ; 1)} ; BV⃗ = (2/3)BC⃗ ⇔ V = bar{(B ; 1), (C ; 2)}.\n2) Le milieu de [PV] est bar{(P ; 3), (V ; 3)} = bar{(A ; 2), (B ; 1), (B ; 1), (C ; 2)} = bar{(A ; 1), (B ; 1), (C ; 1)} = G.\n3) Les diagonales [PV] et [RU] ont le même milieu G : RPUV est un parallélogramme."},
 {"k": "book", "src": "p. 58, ex. 20", "q": "ABCD est un quadrilatère, G le centre de gravité de ABC, I et J les milieux de [AB] et [BC], L = bar{(A ; 1), (D ; 3)} et K = bar{(C ; 1), (D ; 3)}. En utilisant H = bar{(A ; 1), (B ; 1), (C ; 1), (D ; 3)}, démontrer que (IK), (JL) et (DG) sont concourantes.",
  "a": "Par associativité : H = bar{(G ; 3), (D ; 3)} (milieu de [GD]) ; H = bar{(J ; 2), (L ; 4)} ; H = bar{(I ; 2), (K ; 4)}. H appartient donc à (DG), (JL) et (IK) : les trois droites sont concourantes en H."},
 {"k": "extra", "src": "", "q": "A(1 ; 2) et B(3 ; −2). Déterminer l’ensemble des points M tels que MA² + MB² = 20.",
  "a": "Avec O(2 ; 0) milieu de [AB] et AB² = 20 : MA² + MB² = 2MO² + AB²/2 = 2MO² + 10. MA² + MB² = 20 ⇔ MO² = 5 : cercle de centre (2 ; 0) et de rayon √5."},
 {"k": "int", "src": "", "q": "Une plaque métallique homogène en forme de T est formée de deux rectangles de même aire : R₁ (6 cm × 2 cm) de centre (3 ; 7) et R₂ (2 cm × 6 cm) de centre (3 ; 3).\n1) Où se trouve le centre de gravité de la plaque ?\n2) On découpe dans R₂ un carré de 1 cm de côté centré en (3 ; 1). Où se trouve le nouveau centre de gravité ?",
  "a": "1) Barycentre des centres pondérés par les aires (12 et 12) : milieu (3 ; 5).\n2) On retire une masse 1 en (3 ; 1) : G′ = bar{((3 ; 7) ; 12), ((3 ; 3) ; 12), ((3 ; 1) ; −1)} : y = (84 + 36 − 1)/23 = 119/23 ≈ 5,17. G′(3 ; 119/23)."},
]

SERIES["Chapitre 5 : Primitives"] = [
 {"k": "book", "src": "p. 77, ex. 1 a", "q": "En utilisant la définition, calculer le nombre dérivé de f(x) = −3x² + 4x + 5 en x₀ = 2.",
  "a": "f(2) = 1 ; f(2 + h) = 1 − 8h − 3h². (f(2 + h) − f(2))/h = −8 − 3h → −8. Donc f′(2) = −8."},
 {"k": "book", "src": "p. 77, ex. 2", "q": "Équation de la tangente à la courbe de f au point d’abscisse x₀ : a) f(x) = x² − 3x + 1, x₀ = −2 ; b) f(x) = x³, x₀ = 1/2 ; c) f(x) = 1/x, x₀ = −2.",
  "a": "y = f′(x₀)(x − x₀) + f(x₀).\na) f(−2) = 11, f′(−2) = −7 : y = −7x − 3.\nb) f(1/2) = 1/8, f′(1/2) = 3/4 : y = (3/4)x − 1/4.\nc) f(−2) = −1/2, f′(−2) = −1/4 : y = −x/4 − 1."},
 {"k": "book", "src": "p. 77, ex. 3 et 4", "q": "1) f(x) = x√x : ensemble de définition, f′(2), dérivabilité en 0 et demi-tangente.\n2) f(x) = x|x − 3| : nombres dérivés à droite et à gauche en 3 ; f est-elle dérivable en 3 ? en 0 ?",
  "a": "1) D = [0 ; +∞[ ; f′(x) = (3/2)√x pour x > 0, f′(2) = 3√2/2. (f(h) − f(0))/h = √h → 0 : f est dérivable à droite en 0, demi-tangente horizontale y = 0.\n2) Pour x > 3 : (f(3 + h))/h = 3 + h → 3 ; pour x < 3 : (3 + h)(−h)/h → −3. Nombres dérivés différents : point anguleux, f n’est pas dérivable en 3. Près de 0, f(x) = 3x − x² : dérivable, f′(0) = 3."},
 {"k": "book", "src": "p. 77, ex. 5", "q": "f(x) = x²/2 − 1 si x < 1 et f(x) = (x − 2)/(x + 1) si x ≥ 1. Montrer que f est continue en 1, étudier sa dérivabilité en 1 et donner les demi-tangentes.",
  "a": "f(1) = −1/2 et lim (x → 1⁻) (x²/2 − 1) = −1/2 : continue. Dérivée à gauche : x → 1 ; à droite : 3/(x + 1)² → 3/4. Non dérivable en 1. Demi-tangente à gauche : y = x − 3/2 ; à droite : y = (3/4)x − 5/4."},
 {"k": "book", "src": "p. 77, ex. 7 à 15", "q": "Dériver : a) (2x + 3)(3x − 7) ; b) (2x² + 5)³ ; c) (3x − 1)⁵ ; d) (2x + 1)/(3x − 1) ; e) 2x + 1/√x ; f) sin²x ; g) 1/(2 − cos x).",
  "a": "a) 12x − 5. b) 3(2x² + 5)² × 4x = 12x(2x² + 5)². c) 15(3x − 1)⁴. d) [2(3x − 1) − 3(2x + 1)]/(3x − 1)² = −5/(3x − 1)². e) 2 − 1/(2x√x). f) 2 sin x cos x = sin 2x. g) −sin x/(2 − cos x)²."},
 {"k": "extra", "src": "", "q": "Déterminer une primitive de : a) 3x² − 4x + 1 ; b) 1/x² sur ]0 ; +∞[ ; c) (2x + 1)(x² + x)³ ; d) cos x − 2 sin x. Puis la primitive F de 2x + 3 telle que F(1) = 0.",
  "a": "a) x³ − 2x² + x. b) −1/x. c) (x² + x)⁴/4 (forme u′uⁿ). d) sin x + 2 cos x.\nF(x) = x² + 3x + C avec 1 + 3 + C = 0 : F(x) = x² + 3x − 4."},
 {"k": "int", "src": "", "q": "Une usine fabrique des boîtes cylindriques de 1 L (1000 cm³). On veut utiliser le moins de métal possible.\n1) Montrer que la surface totale vaut S(r) = 2πr² + 2000/r (r en cm).\n2) Étudier les variations de S sur ]0 ; +∞[.\n3) Quelles dimensions choisir ?",
  "a": "1) h = 1000/(πr²) ; S = 2πr² + 2πrh = 2πr² + 2000/r.\n2) S′(r) = 4πr − 2000/r² = (4πr³ − 2000)/r² : négative puis positive, nulle pour r³ = 500/π.\n3) r = (500/π)^(1/3) ≈ 5,42 cm et h = 1000/(πr²) ≈ 10,84 cm : la hauteur égale le diamètre."},
]

SERIES["Chapitre 6 : Angles orientés de vecteurs"] = [
 {"k": "book", "src": "p. 88, ex. 1", "q": "ABC est un triangle isocèle rectangle en A, direct ; I est le milieu de [BC]. Mesure principale de : (AB⃗ ; AC⃗) ; (AB⃗ ; AI⃗) ; (AC⃗ ; AI⃗) ; (CA⃗ ; CB⃗) ; (BA⃗ ; BI⃗) ; (IA⃗ ; IC⃗) ; (IA⃗ ; IB⃗) ; (IB⃗ ; IC⃗).",
  "a": "π/2 ; π/4 ; −π/4 ; π/4 ; −π/4 ; −π/2 ; π/2 ; π.\n(Repère A(0 ; 0), B(1 ; 0), C(0 ; 1), I(1/2 ; 1/2) pour vérifier.)"},
 {"k": "book", "src": "p. 88, ex. 2", "q": "ABC est un triangle équilatéral direct de centre O. Mesure principale de : (BA⃗ ; AC⃗) ; (OB⃗ ; OC⃗) ; (OA⃗ ; BA⃗) ; (OA⃗ ; BC⃗).",
  "a": "(BA⃗ ; AC⃗) = −2π/3 ; (OB⃗ ; OC⃗) = 2π/3 ; (OA⃗ ; BA⃗) = −π/6 ; (OA⃗ ; BC⃗) = −π/2 (car (OA) est la médiatrice de [BC])."},
 {"k": "book", "src": "p. 88, ex. 3", "q": "ABCDE est un pentagone régulier direct de centre O. Mesure principale de (OA⃗ ; OB⃗), (OA⃗ ; OC⃗), (OA⃗ ; OD⃗).",
  "a": "2π/5 ; 4π/5 ; 6π/5 ≡ −4π/5."},
 {"k": "book", "src": "p. 88, ex. 11", "q": "1) (u⃗ ; v⃗) = α et k, k′ réels non nuls. Exprimer (ku⃗ ; k′v⃗) si kk′ > 0 puis si kk′ < 0.\n2) (u⃗ ; v⃗) = 2π/3. Mesure principale de (2u⃗ ; v⃗), (−u⃗ ; v⃗), (−u⃗ ; −v⃗), (u⃗ ; v⃗/2), (3u⃗ ; 5v⃗), (2u⃗ ; −7v⃗).",
  "a": "1) kk′ > 0 : α ; kk′ < 0 : α + π.\n2) 2π/3 ; −π/3 ; 2π/3 ; 2π/3 ; 2π/3 ; −π/3."},
 {"k": "book", "src": "p. 88, ex. 9", "q": "ABC est un triangle équilatéral direct. Déterminer l’ensemble Γ des points M tels que (MA⃗ ; MB⃗) = π/3 [2π], puis l’ensemble Γ′ des points M tels que (MA⃗ ; MB⃗) = π/6 [π].",
  "a": "Γ : arc AB du cercle circonscrit à ABC contenant C (A et B exclus), car (CA⃗ ; CB⃗) = π/3.\nΓ′ : cercle passant par A et B dont le centre O′ vérifie (O′A⃗ ; O′B⃗) = 2 × π/6 = π/3, c’est-à-dire O′ = C : cercle de centre C et de rayon AB, privé de A et B."},
 {"k": "book", "src": "p. 88, ex. 12", "q": "ABC est un triangle ; A′, B′, C′ sont des points de [BC], [CA], [AB]. Les cercles circonscrits à A′BC′ et A′B′C se recoupent en I. Démontrer que I appartient au cercle circonscrit à AB′C′.",
  "a": "Angles de droites (modulo π) : I, A′, B, C′ cocycliques ⇒ (IC′ ; IA′) = (BC′ ; BA′) = (BA ; BC). I, A′, B′, C cocycliques ⇒ (IA′ ; IB′) = (CA′ ; CB′) = (CB ; CA). En additionnant : (IC′ ; IB′) = (BA ; CA) = (AB ; AC) = (AC′ ; AB′). Donc A, B′, C′, I sont cocycliques."},
 {"k": "extra", "src": "", "q": "(u⃗ ; v⃗) = π/3 et (v⃗ ; w⃗) = π/4. Calculer (u⃗ ; w⃗) et (w⃗ ; −u⃗).",
  "a": "(u⃗ ; w⃗) = π/3 + π/4 = 7π/12. (w⃗ ; −u⃗) = −7π/12 + π = 5π/12."},
 {"k": "int", "src": "", "q": "Un robot regarde vers l’est. Il tourne successivement de +π/3, puis de −3π/4, puis de +5π/6 (sens direct positif).\n1) Quelle est sa direction finale (angle avec l’est) ?\n2) De quel angle doit-il encore tourner pour regarder vers l’ouest ?",
  "a": "1) π/3 − 3π/4 + 5π/6 = (4 − 9 + 10)π/12 = 5π/12.\n2) π − 5π/12 = 7π/12 (ou −17π/12)."},
]

SERIES["Chapitre 7 : Formules trigonométriques et équations"] = [
 {"k": "book", "src": "p. 100, ex. 2", "q": "Démontrer que pour tout réel α : a) cos α + cos(α + 2π/3) + cos(α + 4π/3) = 0 ; b) sin α + sin(α + 2π/3) + sin(α + 4π/3) = 0 (Correction : le manuel écrit « −sin α » au début ; la somme vaudrait alors −2 sin α).",
  "a": "a) cos(α + 2π/3) = −(1/2)cos α − (√3/2)sin α et cos(α + 4π/3) = −(1/2)cos α + (√3/2)sin α. La somme vaut cos α − cos α + 0 = 0.\nb) sin(α + 2π/3) = −(1/2)sin α + (√3/2)cos α et sin(α + 4π/3) = −(1/2)sin α − (√3/2)cos α : la somme vaut sin α − sin α = 0."},
 {"k": "book", "src": "p. 100, ex. 5", "q": "En remarquant que π/4 = 2 × π/8, démontrer que cos(π/8) = √(2 + √2)/2 et sin(π/8) = √(2 − √2)/2. En déduire cos(3π/8) et sin(3π/8).",
  "a": "cos(π/4) = 2cos²(π/8) − 1 ⇒ cos²(π/8) = (2 + √2)/4 ; cos(π/8) > 0 donc cos(π/8) = √(2 + √2)/2. De même sin²(π/8) = (1 − cos(π/4))/2 = (2 − √2)/4.\n3π/8 = π/2 − π/8 : cos(3π/8) = sin(π/8) = √(2 − √2)/2 et sin(3π/8) = cos(π/8) = √(2 + √2)/2."},
 {"k": "book", "src": "p. 100, ex. 6", "q": "1) Écrire cos 3x en fonction de cos x et sin 3x en fonction de sin x.\n2) En déduire que tan 3x = tan x (3 − tan²x)/(1 − 3tan²x).",
  "a": "1) cos 3x = cos 2x cos x − sin 2x sin x = 4cos³x − 3cos x ; sin 3x = 3sin x − 4sin³x.\n2) tan 3x = tan(2x + x) = (tan 2x + tan x)/(1 − tan 2x tan x) ; avec tan 2x = 2t/(1 − t²) on obtient (3t − t³)/(1 − 3t²) = t(3 − t²)/(1 − 3t²)."},
 {"k": "book", "src": "p. 100, ex. 7 et 8", "q": "1) Calculer A = cos(π/12)cos(5π/12) + sin(π/12)sin(5π/12) et en déduire sin(π/12)sin(5π/12) = cos(π/12)cos(5π/12) = 1/4.\n2) En remarquant que π/12 = π/3 − π/4, calculer cos(π/12), sin(π/12) et tan(π/12).",
  "a": "1) A = cos(5π/12 − π/12) = cos(π/3) = 1/2. Et cos(5π/12 + π/12) = cos(π/2) = 0 = cc − ss, donc cc = ss = A/2 = 1/4.\n2) cos(π/12) = (√6 + √2)/4 ; sin(π/12) = (√6 − √2)/4 ; tan(π/12) = (√6 − √2)/(√6 + √2) = 2 − √3."},
 {"k": "book", "src": "p. 100, ex. 14", "q": "Résoudre dans ℝ : a) 3cos x − √3 sin x + √6 = 0 ; b) cos 2x − sin 2x = −1.",
  "a": "a) 3cos x − √3 sin x = 2√3 cos(x + π/6) : cos(x + π/6) = −√2/2 ⇔ x + π/6 = ±3π/4 + 2kπ ⇔ x = 7π/12 + 2kπ ou x = −11π/12 + 2kπ.\nb) cos 2x − sin 2x = √2 cos(2x + π/4) : cos(2x + π/4) = −√2/2 ⇔ 2x + π/4 = ±3π/4 + 2kπ ⇔ x = π/4 + kπ ou x = −π/2 + kπ."},
 {"k": "book", "src": "p. 100, ex. 17", "q": "(E) : cos 2x + √3 sin 2x = −1. Résoudre (E) dans ℝ puis donner les solutions dans ]−3π/2 ; 2π[.",
  "a": "cos 2x + √3 sin 2x = 2cos(2x − π/3) : cos(2x − π/3) = −1/2 ⇔ 2x − π/3 = ±2π/3 + 2kπ ⇔ x = π/2 + kπ ou x = −π/6 + kπ.\nDans ]−3π/2 ; 2π[ : −7π/6, −π/2, −π/6, π/2, 5π/6, 3π/2, 11π/6."},
 {"k": "book", "src": "p. 100, ex. 20", "q": "On admet que cos 5x = cos x(16cos⁴x − 20cos²x + 5) et 1 − cos 5x = (1 − cos x)(4cos²x + 2cos x − 1)².\na) En déduire que cos(2π/5) est solution de 4x² + 2x − 1 = 0.\nb) Calculer cos(2π/5) et cos(π/5).",
  "a": "a) Pour x = 2π/5 : 1 − cos 2π = 0 = (1 − c)(4c² + 2c − 1)² avec c = cos(2π/5) ≠ 1, donc 4c² + 2c − 1 = 0.\nb) c > 0 : c = (−1 + √5)/4. cos(2π/5) = 2cos²(π/5) − 1 ⇒ cos²(π/5) = (3 + √5)/8 ⇒ cos(π/5) = (1 + √5)/4."},
 {"k": "int", "src": "", "q": "Dans un port, la hauteur d’eau (en m) t heures après minuit est h(t) = 3 + 2cos(πt/6), pour t ∈ [0 ; 12].\n1) Quelles sont la hauteur maximale et la hauteur minimale ?\n2) Un bateau a besoin d’au moins 4 m d’eau. Pendant quelles périodes peut-il entrer dans le port ?",
  "a": "1) Maximum 5 m (t = 0 ou 12), minimum 1 m (t = 6).\n2) h(t) ≥ 4 ⇔ cos(πt/6) ≥ 1/2 ⇔ πt/6 ∈ [0 ; π/3] ∪ [5π/3 ; 2π] ⇔ t ∈ [0 ; 2] ∪ [10 ; 12] : entre minuit et 2 h, puis entre 10 h et midi."},
]

SERIES["Chapitre 8 : Produit scalaire et applications"] = [
 {"k": "book", "src": "p. 112, ex. 1", "q": "ABCD est un rectangle de centre O, AB = 4, AD = 3. Calculer AB⃗ · AC⃗ ; AB⃗ · DC⃗ ; OA⃗ · AB⃗ ; AD⃗ · DB⃗ ; OA⃗ · OC⃗.",
  "a": "AB⃗ · AC⃗ = AB² = 16 (projection de C sur (AB) en B). AB⃗ · DC⃗ = AB² = 16. OA⃗ = −(AB⃗ + AD⃗)/2 donc OA⃗ · AB⃗ = −8. AD⃗ · DB⃗ = AD⃗ · (AB⃗ − AD⃗) = −9. AC = 5, OA⃗ · OC⃗ = −OA² = −25/4."},
 {"k": "book", "src": "p. 112, ex. 2", "q": "ABC est équilatéral de côté a et de centre O. Calculer AB⃗ · AC⃗ ; OA⃗ · OB⃗ ; OA⃗ · AB⃗ ; BC⃗ · CA⃗.",
  "a": "AB⃗ · AC⃗ = a² cos 60° = a²/2. OA = a/√3 et l’angle AOB vaut 120° : OA⃗ · OB⃗ = (a²/3)(−1/2) = −a²/6. Le projeté de O sur (AB) est le milieu de [AB] : AO⃗ · AB⃗ = a²/2, donc OA⃗ · AB⃗ = −a²/2. BC⃗ · CA⃗ = −CB⃗ · CA⃗ = −a²/2."},
 {"k": "book", "src": "p. 112, ex. 3", "q": "1) Montrer que (u⃗ + v⃗)² + (u⃗ − v⃗)² = 2(u⃗² + v⃗²).\n2) ABCD est un parallélogramme : en posant u⃗ = AB⃗ et v⃗ = AD⃗, en déduire AC² + BD² = AB² + BC² + CD² + DA².",
  "a": "1) En développant : u² + 2u⃗·v⃗ + v² + u² − 2u⃗·v⃗ + v² = 2(u² + v²).\n2) AC⃗ = u⃗ + v⃗ et DB⃗ = u⃗ − v⃗ : AC² + BD² = 2(AB² + AD²) = AB² + BC² + CD² + DA²."},
 {"k": "book", "src": "p. 112, ex. 4", "q": "ABC est tel que AB = 3, AC = 5 et Â = π/3.\n1) Calculer BC.\n2) I est le milieu de [AB] et D le symétrique de B par rapport à A. Calculer IC et CD.",
  "a": "1) BC² = 9 + 25 − 2 × 15 × 1/2 = 19 ; BC = √19.\n2) Théorème de la médiane dans ABC : CI² = (CA² + CB²)/2 − AB²/4 = 22 − 9/4 = 79/4 ; IC = √79/2. Dans BCD, A est le milieu de [BD] (BD = 6) : CA² = (CB² + CD²)/2 − BD²/4 ⇒ 25 = (19 + CD²)/2 − 9 ⇒ CD² = 49 ; CD = 7."},
 {"k": "book", "src": "p. 112, ex. 10 et 11", "q": "Repère orthonormé de l’espace.\n1) Équation du plan P passant par A(1 ; 2 ; −1) de vecteur normal n⃗(1 ; 1 ; 2). Position de P′ : x + y + 2z + 3 = 0 ? Distance d(A ; P′) ?\n2) (d) : x = 1 + t, y = t, z = −2 + 3t. Équation du plan orthogonal à (d) contenant A(1 ; 0 ; 1).",
  "a": "1) x + y + 2z − 1 = 0. P′ a le même vecteur normal : P // P′. d(A ; P′) = |1 + 2 − 2 + 3|/√6 = 4/√6 = 2√6/3 : c’est la distance entre les deux plans.\n2) (d) est dirigée par (1 ; 1 ; 3) : x + y + 3z + d = 0 avec 1 + 3 + d = 0 ⇒ x + y + 3z − 4 = 0."},
 {"k": "book", "src": "p. 112, ex. 12", "q": "ABC est tel que AB = 2, AC = 3, BC = 4 ; G = bar{(A ; 1), (B ; 2), (C ; 3)}.\n1) Calculer AB⃗ · AC⃗, BA⃗ · BC⃗, CA⃗ · CB⃗.\n2) Calculer GA², GB², GC².\n3) f(M) = MA² + 2MB² + 3MC². Calculer f(G) puis l’ensemble des M tels que f(M) = 41.",
  "a": "1) AB⃗ · AC⃗ = (4 + 9 − 16)/2 = −3/2 ; BA⃗ · BC⃗ = (4 + 16 − 9)/2 = 11/2 ; CA⃗ · CB⃗ = (9 + 16 − 4)/2 = 21/2.\n2) AG⃗ = (2AB⃗ + 3AC⃗)/6 : GA² = (16 + 81 − 18)/36 = 79/36. BG⃗ = (BA⃗ + 3BC⃗)/6 : GB² = 181/36. CG⃗ = (CA⃗ + 2CB⃗)/6 : GC² = 115/36.\n3) f(G) = (79 + 362 + 345)/36 = 131/6. f(M) = 6MG² + f(G) = 41 ⇔ MG² = 115/36 : cercle de centre G et de rayon √115/6 (il passe par C)."},
 {"k": "book", "src": "p. 112, ex. 14", "q": "(d) : y = −1/4 et F(0 ; 1/4). P est l’ensemble des points équidistants de (d) et de F. Donner une équation simple de P et le représenter.",
  "a": "MF² = x² + (y − 1/4)² et d(M ; d)² = (y + 1/4)². L’égalité donne x² − y/2 = y/2, soit y = x² : P est la parabole d’équation y = x²."},
 {"k": "int", "src": "", "q": "Un champ a la forme d’un parallélogramme ABCD avec AB = 50 m, AD = 30 m et (AB ; AD) = 60°. On veut tirer deux câbles selon les diagonales.\n1) Calculer AC et BD.\n2) Vérifier le résultat avec la relation AC² + BD² = 2(AB² + AD²).",
  "a": "1) AC² = AB² + AD² + 2AB⃗ · AD⃗ = 2500 + 900 + 1500 = 4900 ⇒ AC = 70 m. BD² = 3400 − 1500 = 1900 ⇒ BD ≈ 43,6 m.\n2) 4900 + 1900 = 6800 = 2 × 3400."},
]

SERIES["Chapitre 9 : Étude et représentation de fonctions"] = [
 {"k": "book", "src": "p. 129, ex. 1", "q": "a) Tracer la courbe de x ↦ x² − 6x + 5. b) En déduire celle de x ↦ |x² − 6x + 5|.",
  "a": "a) Parabole tournée vers le haut, de sommet (3 ; −4), coupant l’axe des abscisses en 1 et 5.\nb) On garde la partie au-dessus de l’axe et on remplace la partie située entre x = 1 et x = 5 par sa symétrique par rapport à l’axe des abscisses (sommet (3 ; 4))."},
 {"k": "book", "src": "p. 129, ex. 2", "q": "Étudier : a) f(x) = 1 − 1/(x − 2) ; b) f(x) = (2x + 1)/(3x + 2).",
  "a": "a) D = ℝ ∖ {2} ; f′(x) = 1/(x − 2)² > 0 : f croissante sur chaque intervalle. Asymptotes x = 2 et y = 1 ; centre de symétrie (2 ; 1).\nb) D = ℝ ∖ {−2/3} ; f′(x) = (4 − 3)/(3x + 2)² > 0 : croissante sur chaque intervalle. Asymptotes x = −2/3 et y = 2/3."},
 {"k": "book", "src": "p. 129, ex. 4", "q": "Déterminer a, b, c pour que la courbe de y = (ax + b)/(x + c) ait pour centre de symétrie Ω(−1 ; 2) et admette au point d’abscisse 1 une tangente parallèle à y = −x.",
  "a": "Centre (−c ; a) = (−1 ; 2) : c = 1 et a = 2. f′(x) = (ac − b)/(x + c)² = (2 − b)/(x + 1)² ; f′(1) = (2 − b)/4 = −1 ⇒ b = 6. f(x) = (2x + 6)/(x + 1)."},
 {"k": "book", "src": "p. 129, ex. 5", "q": "f(x) = x/2 − 1 + 2/x sur [1 ; +∞[.\n1) Limite en +∞. 2) Variations. 3) Position de la courbe par rapport à Δ : y = x/2 − 1.",
  "a": "1) +∞.\n2) f′(x) = 1/2 − 2/x² = (x² − 4)/(2x²) : f décroissante sur [1 ; 2], croissante sur [2 ; +∞[ ; f(1) = 3/2, minimum f(2) = 1.\n3) f(x) − (x/2 − 1) = 2/x > 0 : la courbe est au-dessus de Δ, qui est asymptote en +∞ (2/x → 0)."},
 {"k": "book", "src": "p. 129, ex. 8", "q": "h(x) = (3x + 1)/(−x + 1) sur ℝ ∖ {1}.\n1) Limites et asymptotes. 2) Variations. 3) Montrer que A(1 ; −3) est centre de symétrie.",
  "a": "1) En ±∞ : −3 (asymptote y = −3). En 1⁻ : +∞ ; en 1⁺ : −∞ (asymptote x = 1).\n2) h′(x) = [3(1 − x) + (3x + 1)]/(1 − x)² = 4/(1 − x)² > 0 : croissante sur chaque intervalle.\n3) h(2 − x) + h(x) = (7 − 3x)/(x − 1) − (3x + 1)/(x − 1) = (6 − 6x)/(x − 1) = −6 = 2 × (−3)."},
 {"k": "book", "src": "p. 129, ex. 9", "q": "f(x) = x + 1/x sur ℝ*. 1) Montrer que f est impaire. 2) Limite en 0⁺ et en +∞ ; montrer que Δ : y = x est asymptote. 3) Variations sur ]0 ; +∞[.",
  "a": "1) f(−x) = −x − 1/x = −f(x).\n2) En 0⁺ : +∞ (asymptote x = 0). En +∞ : +∞ et f(x) − x = 1/x → 0 : y = x est asymptote.\n3) f′(x) = 1 − 1/x² : décroissante sur ]0 ; 1], croissante sur [1 ; +∞[, minimum f(1) = 2."},
 {"k": "book", "src": "p. 129, ex. 12", "q": "f(x) = (3x² + ax + b)/(x² + 1).\na) Déterminer a et b pour que la courbe soit tangente en 0 à la droite y = 4x + 3.\nb) Montrer que I(0 ; 3) est centre de symétrie et étudier les variations.",
  "a": "a) f(0) = b = 3 ; f′(0) = a = 4. f(x) = (3x² + 4x + 3)/(x² + 1) = 3 + 4x/(x² + 1).\nb) f(−x) + f(x) = 6 : I(0 ; 3) est centre de symétrie. f′(x) = 4(1 − x²)/(x² + 1)² : décroissante sur ]−∞ ; −1], croissante sur [−1 ; 1], décroissante sur [1 ; +∞[ ; f(−1) = 1, f(1) = 5 ; limite 3 en ±∞."},
 {"k": "int", "src": "", "q": "Le coût de fabrication de x centaines d’objets est C(x) = x² + 100 (en milliers d’UM), x > 0. Le coût moyen est C_M(x) = C(x)/x.\n1) Exprimer C_M(x) et étudier ses variations.\n2) Pour quelle production le coût moyen est-il minimal ? Quel est ce coût ?\n3) Montrer que la droite y = x est asymptote à la courbe de C_M.",
  "a": "1) C_M(x) = x + 100/x ; C_M′(x) = 1 − 100/x² = (x² − 100)/x² : décroissante sur ]0 ; 10], croissante sur [10 ; +∞[.\n2) Pour x = 10 (1000 objets) : C_M(10) = 20, soit 20 000 UM par centaine d’objets.\n3) C_M(x) − x = 100/x → 0 en +∞."},
]

SERIES["Chapitre 10 : Raisonnement par récurrence et limites de suites"] = [
 {"k": "book", "src": "p. 159, ex. 5 et 6", "q": "1) Montrer que Uₙ = 1/(n + 2) est strictement décroissante.\n2) Montrer que Uₙ = (2n + 1)/(n + 3) est strictement croissante.",
  "a": "1) Uₙ₊₁ − Uₙ = 1/(n + 3) − 1/(n + 2) = −1/((n + 2)(n + 3)) < 0.\n2) Uₙ₊₁ − Uₙ = [(2n + 3)(n + 3) − (2n + 1)(n + 4)]/((n + 3)(n + 4)) = 5/((n + 3)(n + 4)) > 0."},
 {"k": "book", "src": "p. 159, ex. 12", "q": "U₀ = 2 et Uₙ = Uₙ₊₁ − 5.\n1) Montrer que U est arithmétique. 2) Exprimer Uₙ en fonction de n. 3) Calculer Sₙ = U₃ + U₄ + … + Uₙ et trouver n tel que Sₙ = 6456.",
  "a": "1) Uₙ₊₁ = Uₙ + 5 : suite arithmétique de raison 5.\n2) Uₙ = 2 + 5n.\n3) Sₙ compte n − 2 termes : Sₙ = (n − 2)(U₃ + Uₙ)/2 = (n − 2)(5n + 19)/2. Sₙ = 6456 ⇔ 5n² + 9n − 12 950 = 0 ; Δ = 259 081 = 509² ; n = (−9 + 509)/10 = 50."},
 {"k": "book", "src": "p. 159, ex. 13", "q": "U₀ = 1 et Uₙ₊₁ = Uₙ/(1 + Uₙ).\n1) Calculer U₁ à U₅. 2) On pose tₙ = 1/Uₙ : montrer que (tₙ) est arithmétique. 3) En déduire Uₙ.",
  "a": "1) U₁ = 1/2, U₂ = 1/3, U₃ = 1/4, U₄ = 1/5, U₅ = 1/6.\n2) tₙ₊₁ = (1 + Uₙ)/Uₙ = tₙ + 1 : arithmétique de raison 1 et t₀ = 1.\n3) tₙ = n + 1 donc Uₙ = 1/(n + 1)."},
 {"k": "book", "src": "p. 159, ex. 14", "q": "Montrer que (Uₙ) est géométrique, préciser U₀ et la raison : a) 2ⁿ⁺³ ; b) 4ⁿ⁻¹ ; c) 3ⁿ/2⁴ⁿ ; d) 2ⁿ⁺²/5ⁿ.",
  "a": "a) Uₙ = 8 × 2ⁿ : U₀ = 8, q = 2. b) Uₙ = (1/4) × 4ⁿ : U₀ = 1/4, q = 4. c) Uₙ = (3/16)ⁿ : U₀ = 1, q = 3/16. d) Uₙ = 4 × (2/5)ⁿ : U₀ = 4, q = 2/5."},
 {"k": "book", "src": "p. 159, ex. 15", "q": "U₁ = 1 et Uₙ₊₁ = 1 + 10Uₙ. Calculer U₂ à U₅. Démontrer que Uₙ est la somme de n termes d’une suite géométrique et en déduire Uₙ.",
  "a": "U₂ = 11, U₃ = 111, U₄ = 1111, U₅ = 11 111. Par récurrence : Uₙ = 1 + 10 + … + 10ⁿ⁻¹ (si c’est vrai au rang n, Uₙ₊₁ = 1 + 10Uₙ = 1 + 10 + … + 10ⁿ). Donc Uₙ = (10ⁿ − 1)/9."},
 {"k": "book", "src": "p. 159, ex. 16", "q": "a, b, c sont trois termes consécutifs d’une suite géométrique ; a + b + c = 19 et 2a + b − c = 5. Calculer a, b, c.",
  "a": "En additionnant : 3a + 2b = 24 ⇒ b = (24 − 3a)/2 et c = 7 + a/2. b² = ac ⇒ 7a² − 172a + 576 = 0 ; Δ = 116² ; a = 4 ou a = 144/7.\n(4 ; 6 ; 9) de raison 3/2, ou (144/7 ; −132/7 ; 121/7) de raison −11/12."},
 {"k": "book", "src": "p. 159, ex. 17", "q": "Limites : a) (−1)ⁿ/n ; b) √(n⁴ + 3) ; c) n⁵/(n² − π) ; d) √(4n² + 1) − n ; e) n + 2cos n².",
  "a": "a) |(−1)ⁿ/n| ≤ 1/n → 0. b) +∞. c) ≈ n³ → +∞. d) √(4n² + 1) ≥ 2n donc la suite est ≥ n → +∞. e) n + 2cos n² ≥ n − 2 → +∞ (comparaison)."},
 {"k": "book", "src": "p. 159, ex. 21", "q": "(Uₙ) est géométrique décroissante avec U₀U₃ = 128 et U₀ + U₃ = 36. a) Calculer U₀ et U₃. b) La raison q. c) Sₙ (somme des n premiers termes). d) Limite de Sₙ.",
  "a": "a) U₀ et U₃ sont les racines de X² − 36X + 128 = 0 : 32 et 4. Suite décroissante : U₀ = 32, U₃ = 4.\nb) q³ = 1/8 : q = 1/2 (tous les termes sont positifs).\nc) Sₙ = 32(1 − (1/2)ⁿ)/(1 − 1/2) = 64(1 − (1/2)ⁿ).\nd) Sₙ → 64."},
 {"k": "book", "src": "p. 159, ex. 22", "q": "(Uₙ) est arithmétique et croissante (Correction : le manuel écrit « constante », ce qui est incompatible avec les données), avec U₁ + U₂ + U₃ = −9 et U₁² + U₂² + U₃² = 99. Calculer U₀ et la raison r.",
  "a": "3U₂ = −9 ⇒ U₂ = −3. (−3 − r)² + 9 + (−3 + r)² = 99 ⇒ 27 + 2r² = 99 ⇒ r² = 36. Suite croissante : r = 6 et U₀ = U₂ − 2r = −15."},
 {"k": "int", "src": "", "q": "Aïcha place 100 000 UM à 5 % par an à intérêts composés ; son frère place la même somme à intérêts simples (5000 UM par an).\n1) Exprimer les capitaux Uₙ et Vₙ après n années. Quelle est la nature de chaque suite ?\n2) Au bout de combien d’années chaque capital aura-t-il doublé ?",
  "a": "1) Uₙ = 100 000 × 1,05ⁿ (géométrique de raison 1,05) ; Vₙ = 100 000 + 5000n (arithmétique de raison 5000).\n2) 1,05¹⁴ ≈ 1,98 et 1,05¹⁵ ≈ 2,08 : le capital d’Aïcha double au bout de 15 ans. Vₙ = 200 000 ⇔ n = 20 ans."},
]

SERIES["Chapitre 11 : Rotations, homothéties et applications"] = [
 {"k": "book", "fig": {"page": 170, "rect": [0.091, 0.42, 0.445, 0.61], "caption": "Triangle ABC et médiatrices (d₁), (d₂)"}, "src": "p. 170, ex. 4", "q": "ABC est un triangle ; (d₁) et (d₂) sont les médiatrices de [BC] et [AC], S₁ et S₂ les symétries orthogonales d’axes (d₁) et (d₂).\n1) Quelle est la nature de S₂∘S₁ ?\n2) A′B′C′ est l’image de ABC par S₂∘S₁. Démontrer que A, A′, B, B′, C, C′ sont sur un même cercle.\n3) Quelle est la nature du triangle ABC pour que S₂∘S₁ soit une symétrie centrale ?",
  "a": "1) Les axes se coupent au centre O du cercle circonscrit : S₂∘S₁ est la rotation de centre O et d’angle 2(d₁ ; d₂).\n2) Une rotation de centre O conserve la distance à O ; comme OA = OB = OC = R, les six points sont sur le cercle de centre O et de rayon R.\n3) Il faut (d₁) ⊥ (d₂), c’est-à-dire (BC) ⊥ (AC) : ABC rectangle en C."},
 {"k": "book", "src": "p. 170, ex. 5", "q": "ABCD est un quadrilatère ; S_A, S_B, S_C sont les symétries centrales de centres A, B, C. Déterminer l’image de D par S_A∘S_B∘S_C.",
  "a": "S_A∘S_B est la translation de vecteur 2BA⃗ ; t∘S_C est la symétrie centrale de centre E tel que CE⃗ = BA⃗ (E est le quatrième sommet du parallélogramme ABCE). L’image de D est D′ = S_E(D), le symétrique de D par rapport à E."},
 {"k": "book", "src": "p. 170, ex. 6", "q": "ABC est équilatéral ; (d₁), (d₂), (d₃) sont les médiatrices de [BC], [CA], [AB] et S₁, S₂, S₃ les symétries d’axes correspondants. Démontrer que S₁∘S₂∘S₃ est une symétrie orthogonale et préciser son axe.",
  "a": "Les trois axes passent par le centre O ; ce sont les droites (OA), (OB), (OC), qui font entre elles des angles de π/3. S₁∘S₂ est la rotation de centre O d’angle 2(d₂ ; d₁) ; composée avec S₃ on obtient la symétrie d’axe Δ passant par O avec (d₃ ; Δ) = (d₂ ; d₁). Le calcul des directions (90°, 30°, 150° pour d₁, d₂, d₃) donne 90° − 30° + 150° ≡ 30° : Δ = (d₂). S₁∘S₂∘S₃ = S₂."},
 {"k": "extra", "src": "", "q": "Repère orthonormé. 1) Image de A(3 ; 1) par la rotation de centre O et d’angle π/2.\n2) Image de A par l’homothétie de centre Ω(1 ; −1) et de rapport −2, puis image du cercle de centre A et de rayon 1.",
  "a": "1) (x ; y) ↦ (−y ; x) : A′(−1 ; 3).\n2) ΩA″⃗ = −2ΩA⃗ = −2(2 ; 3) : A″(−3 ; −7). Le cercle image a pour centre A″ et pour rayon |−2| × 1 = 2."},
 {"k": "extra", "src": "", "q": "O et O′ sont deux points distincts. Déterminer la nature de h(O ; 2)∘h(O′ ; 1/2).",
  "a": "Pour tout M : h(O′ ; 1/2)(M) = O′ + (1/2)(M − O′), puis h(O ; 2) donne O + 2[O′ + (M − O′)/2 − O] = M + (O′ − O). C’est la translation de vecteur OO′⃗ (le produit des rapports vaut 1)."},
 {"k": "int", "src": "", "q": "Deux arbres sont plantés en A(0 ; 0) et B(4 ; 0) (unité 1 m). Le jardinier veut placer une fontaine F telle que le triangle ABF soit équilatéral et direct.\n1) Quelle transformation envoie B sur F ?\n2) Calculer les coordonnées de F.",
  "a": "1) La rotation de centre A et d’angle π/3.\n2) F(4cos(π/3) ; 4sin(π/3)) = (2 ; 2√3) ≈ (2 ; 3,46)."},
]

SERIES["Chapitre 12 : Vecteurs et géométrie dans l’espace"] = [
 {"k": "book", "src": "p. 187, ex. 4", "q": "(D) est définie par (2x − 1)/3 = (y + 1)/4 = (3 − 4z)/4.\n1) Déterminer un point et un vecteur directeur de (D).\n2) Donner une représentation paramétrique de (D).",
  "a": "1) (2x − 1)/3 = (x − 1/2)/(3/2) et (3 − 4z)/4 = (z − 3/4)/(−1) : en multipliant par 1/2, (x − 1/2)/3 = (y + 1)/8 = (z − 3/4)/(−2). Point A(1/2 ; −1 ; 3/4), vecteur u⃗(3 ; 8 ; −2).\n2) x = 1/2 + 3t, y = −1 + 8t, z = 3/4 − 2t."},
 {"k": "book", "src": "p. 187, ex. 5", "q": "(D) : x = −4 + 5t, y = −1 − 2t, z = −3 + t et (P) : x + 3y + z + 4 = 0. Position relative de (P) et (D) ?",
  "a": "n⃗(1 ; 3 ; 1) et u⃗(5 ; −2 ; 1) : u⃗ · n⃗ = 5 − 6 + 1 = 0, donc (D) // (P). A(−4 ; −1 ; −3) ∈ (D) et −4 − 3 − 3 + 4 = −6 ≠ 0 : A ∉ (P). (D) est strictement parallèle à (P)."},
 {"k": "book", "src": "p. 187, ex. 6", "q": "QCM. 1) (D) : x = 1 − α, y = −2 + 2α, z = α. A : A(1 ; 0 ; 0) ∈ (D) ; B : u⃗(2 ; −4 ; −2) dirige (D) ; C : A(−1 ; 2 ; 1) ∈ (D).\n2) (P) : x = 1 − 2α − 3β, y = 2 + 2β, z = −1 − α + 2β et (D) : x = 1 − 2t, y = −2, z = −t. A : strictement parallèles ; B : sécants ; C : (D) ⊂ (P).",
  "a": "1) Réponse B : (2 ; −4 ; −2) = −2 × (−1 ; 2 ; 1). (Pour x = 1, α = 0 donne y = −2 ; pour z = 1, on obtient (0 ; 0 ; 1).)\n2) Réponse A : le vecteur directeur (−2 ; 0 ; −1) de (D) est un vecteur directeur de (P) ; le point (1 ; −2 ; 0) de (D) n’est pas dans (P) (y = −2 impose β = −2, x = 1 impose α = 3, et alors z = −8 ≠ 0)."},
 {"k": "extra", "src": "", "q": "Donner une équation cartésienne du plan passant par A(1 ; 0 ; 0), B(0 ; 2 ; 0) et C(0 ; 0 ; 3).",
  "a": "x/1 + y/2 + z/3 = 1 ⇔ 6x + 3y + 2z − 6 = 0 (les trois points vérifient l’équation)."},
 {"k": "extra", "src": "", "q": "Déterminer une représentation paramétrique de la droite d’intersection des plans x + y + z = 1 et x − y + 2z = 0.",
  "a": "On pose z = t : x + y = 1 − t et x − y = −2t ⇒ x = (1 − 3t)/2, y = (1 + t)/2, z = t."},
 {"k": "extra", "src": "", "q": "Les vecteurs u⃗(1 ; 2 ; −1), v⃗(2 ; 0 ; 1) et w⃗(4 ; 4 ; −1) sont-ils coplanaires ?",
  "a": "2u⃗ + v⃗ = (4 ; 4 ; −1) = w⃗ : oui, ils sont coplanaires."},
 {"k": "int", "src": "", "q": "Une tente a la forme d’une pyramide régulière à base carrée de 4 m de côté et de 3 m de hauteur. Repère : O centre de la base, sommet S(0 ; 0 ; 3), coin A(2 ; 2 ; 0).\n1) Calculer la longueur d’une arête SA.\n2) Calculer le volume de la tente.\n3) Donner une représentation paramétrique de (SA).",
  "a": "1) SA = √(4 + 4 + 9) = √17 ≈ 4,12 m.\n2) V = (1/3) × 16 × 3 = 16 m³.\n3) SA⃗(2 ; 2 ; −3) : x = 2t, y = 2t, z = 3 − 3t."},
]

SERIES["Chapitre 13 : Dénombrement"] = [
 {"k": "book", "src": "p. 201, ex. 6", "q": "1) 3 personnes occupent au hasard 3 des 5 places d’une voiture : nombre de façons ?\n2) Le chauffeur et 3 personnes occupent la voiture, le chauffeur à sa place : nombre de façons ?",
  "a": "1) A(5 ; 3) = 60. 2) A(4 ; 3) = 24."},
 {"k": "book", "src": "p. 201, ex. 9", "q": "Montrer que pour n ≥ 1 : Σ (k = 0 à n) (−1)ᵏ Cₙᵏ = 0 (Correction : le manuel fait commencer cette somme à k = 1 ; elle vaudrait alors −1) et Σ (k = 1 à n) k Cₙᵏ = n 2ⁿ⁻¹.",
  "a": "(1 − 1)ⁿ = Σ Cₙᵏ(−1)ᵏ = 0. Et k Cₙᵏ = n Cₙ₋₁ᵏ⁻¹, donc Σ k Cₙᵏ = n Σ Cₙ₋₁ʲ = n 2ⁿ⁻¹."},
 {"k": "book", "src": "p. 201, ex. 17", "q": "À l’aide du développement de (1 + x)ⁿ, calculer : a) Cₙ⁰ + 2Cₙ¹ + 2²Cₙ² + … + 2ⁿCₙⁿ ; b) Cₙ¹ + 2Cₙ² + 3Cₙ³ + … + nCₙⁿ.",
  "a": "a) Avec x = 2 : (1 + 2)ⁿ = 3ⁿ.\nb) En dérivant (1 + x)ⁿ = Σ Cₙᵏxᵏ : n(1 + x)ⁿ⁻¹ = Σ k Cₙᵏ xᵏ⁻¹ ; pour x = 1 : n 2ⁿ⁻¹."},
 {"k": "book", "src": "p. 201, ex. 13", "q": "Une pièce doit passer sur quatre machines A, B, C, D. Nombre de trajets si : a) l’ordre est indifférent ; b) elle passe d’abord par A ; c) elle passe par B avant C et D.",
  "a": "a) 4! = 24. b) 3! = 6. c) B doit être le premier des trois B, C, D : 24/3 = 8."},
 {"k": "book", "src": "p. 201, ex. 14", "q": "T est l’ensemble des naturels de 3 chiffres distincts non nuls. Cardinal de T et somme de ses éléments ?",
  "a": "9 × 8 × 7 = 504. Chaque chiffre apparaît 56 fois à chaque rang : somme = 56 × 45 × 111 = 279 720."},
 {"k": "book", "src": "p. 201, ex. 15", "q": "Urne A : 2 blanches, 3 bleues, 5 rouges ; urne B : 4 bleues. On tire 2 boules de A qu’on met dans B, puis 3 boules de B. Nombre de tirages tricolores ?",
  "a": "Il faut transférer une blanche et une rouge (2 × 5 = 10 façons), puis tirer la blanche, la rouge et une des 4 bleues (4 façons) : 40 tirages."},
 {"k": "book", "src": "p. 201, ex. 16", "q": "Démontrer que pour 1 ≤ p ≤ n + 1 : p Cₙ₊₁ᵖ = (n + 1) Cₙᵖ⁻¹.",
  "a": "p × (n + 1)!/(p!(n + 1 − p)!) = (n + 1)!/((p − 1)!(n + 1 − p)!) = (n + 1) × n!/((p − 1)!(n − (p − 1))!) = (n + 1)Cₙᵖ⁻¹."},
 {"k": "int", "src": "", "q": "Un cadenas a un code de 3 chiffres (de 0 à 9).\n1) Combien de codes possibles ?\n2) Combien de codes ont trois chiffres distincts ?\n3) Combien de codes contiennent au moins un 7 ?",
  "a": "1) 10³ = 1000. 2) 10 × 9 × 8 = 720. 3) Codes sans 7 : 9³ = 729 ; donc 1000 − 729 = 271."},
]

SERIES["Chapitre 14 : Échantillonnage et intervalle de fluctuation"] = [
 {"k": "book", "src": "p. 205, ex. 1", "q": "Une urne contient 75 % de boules rouges. Ahmed dit avoir tiré 60 boules avec remise et obtenu 35 rouges. Sidi affirme qu’il n’a pas fait l’expérience sérieusement.\n1) p et n ? 2) Fréquence observée f ? 3) Intervalle de fluctuation au seuil de 95 % ? 4) Conclure.",
  "a": "1) p = 0,75 ; n = 60 (conditions n ≥ 25 et 0,2 ≤ p ≤ 0,8 vérifiées).\n2) f = 35/60 ≈ 0,583.\n3) 1/√60 ≈ 0,129 : I = [0,621 ; 0,879].\n4) f ∉ I : au risque de 5 %, Sidi a de bonnes raisons de douter."},
 {"k": "book", "src": "p. 205, ex. 2 et 3", "q": "1) Proportion de cheveux châtains : 50 %. Dans un échantillon de 150 personnes, 89 ont les cheveux châtains. Est-il représentatif ?\n2) Un délégué est élu avec 60 % des voix ; parmi les 17 filles, 11 ont voté pour lui. Les filles sont-elles représentatives ?",
  "a": "1) f = 89/150 ≈ 0,593 ; I = [0,5 − 0,082 ; 0,5 + 0,082] = [0,418 ; 0,582]. f ∉ I : échantillon non représentatif (risque 5 %).\n2) n = 17 < 25 : les conditions d’utilisation de l’intervalle ne sont pas remplies, on ne peut pas conclure avec cette méthode."},
 {"k": "book", "src": "p. 205, ex. 4", "q": "Une maladie guérit naturellement dans 70 % des cas. Avec un nouveau médicament, 77 % de 500 malades ont guéri. Que penser de l’efficacité du médicament ?",
  "a": "I = [0,7 − 1/√500 ; 0,7 + 1/√500] ≈ [0,655 ; 0,745]. f = 0,77 ∉ I : au risque de 5 %, le médicament semble efficace."},
 {"k": "book", "src": "p. 205, ex. 5 et 6", "q": "1) Un centre commercial attire 22 % de clients extérieurs. Après agrandissement, 72 clients sur 300 sont extérieurs. L’agrandissement a-t-il eu un impact ?\n2) Un fournisseur avait 25 % du marché ; un sondage sur 200 foyers donne 19 %. A-t-il perdu des parts ?",
  "a": "1) f = 0,24 ; I ≈ [0,22 − 0,058 ; 0,22 + 0,058] = [0,162 ; 0,278]. f ∈ I : pas d’impact significatif.\n2) I ≈ [0,25 − 0,071 ; 0,25 + 0,071] = [0,179 ; 0,321]. f = 0,19 ∈ I : on ne peut pas conclure à une perte."},
 {"k": "book", "src": "p. 205, ex. 7 et 8", "q": "1) Un musée a 71 % de visiteurs français. L’exposition a-t-elle un impact si : a) sur 50 visiteurs, 82 % sont français ; b) sur 500 visiteurs, 77 % sont français ?\n2) Fatou obtient 32 « pile » en 50 lancers. A-t-elle raison de s’étonner ?",
  "a": "1) a) I ≈ [0,569 ; 0,851] : 0,82 ∈ I, pas d’impact décelable. b) I ≈ [0,665 ; 0,755] : 0,77 ∉ I, impact significatif.\n2) p = 0,5, I ≈ [0,359 ; 0,641] ; f = 0,64 ∈ I (de justesse) : pas de raison de s’étonner."},
 {"k": "book", "src": "p. 205, ex. 9", "q": "Groupes sanguins dans le monde : O 45 %, A 40 %, B 11 %, AB 4 %. Sur 480 Esquimaux, 211 sont du groupe A et 62 du groupe B.\n1) La proportion du groupe A est-elle conforme ? 2) Que dire pour le groupe B ?",
  "a": "1) p = 0,40, n = 480, f = 211/480 ≈ 0,440 ; I ≈ [0,354 ; 0,446] : f ∈ I, conforme.\n2) p = 0,11 < 0,2 : les conditions ne sont pas réunies, on ne peut pas utiliser cet intervalle (f ≈ 0,129)."},
 {"k": "int", "src": "", "q": "Dans le pays, 52 % des élèves du lycée sont des filles. Une classe de 36 élèves compte 12 filles.\n1) Calculer la fréquence des filles dans la classe.\n2) Cette classe est-elle représentative au seuil de 95 % ?",
  "a": "1) f = 12/36 ≈ 0,333.\n2) I = [0,52 − 1/6 ; 0,52 + 1/6] ≈ [0,353 ; 0,687]. f ∉ I : la classe n’est pas représentative (au risque de 5 %)."},
]

SERIES["Chapitre 15 : Probabilités"] = [
 {"k": "book", "fig": {"page": 211, "rect": [0.262, 0.205, 0.495, 0.353], "caption": "Arbre des trois lancers à compléter"}, "src": "p. 211, ex. 12", "q": "On jette trois fois une pièce. 1) Nombre de tirages possibles ? 2) Probabilité que le deuxième jet donne « Face » ? 3) On associe 20 points à « Pile » et 10 à « Face » ; X est la somme des points. Loi de X et espérance.",
  "a": "1) 2³ = 8. 2) 4/8 = 1/2.\n3) X = 30 (FFF) : 1/8 ; X = 40 (deux F) : 3/8 ; X = 50 (un F) : 3/8 ; X = 60 (PPP) : 1/8. E(X) = (30 + 120 + 150 + 60)/8 = 45."},
 {"k": "book", "src": "p. 211, ex. 13", "q": "On jette trois fois une pièce. Avec trois « Pile » ou trois « Face » on gagne 100 UM, sinon on perd 10 UM.\n1) Espérance, variance et écart type du gain.\n2) Même question si l’on ajoute 5 UM aux gains. 3) Si l’on multiplie les gains par 2.",
  "a": "1) P(gain 100) = 2/8 = 1/4, P(−10) = 3/4. E = 25 − 7,5 = 17,5 UM. E(X²) = 2500 + 75 = 2575 ; V = 2575 − 306,25 = 2268,75 ; σ ≈ 47,63.\n2) E(X + 5) = 22,5 ; variance et écart type inchangés.\n3) E(2X) = 35 ; V(2X) = 4V = 9075 ; σ ≈ 95,26."},
 {"k": "book", "src": "p. 211, ex. 14", "q": "Ville de 12 000 ménages : 8400 pratiquent le tri sélectif (T) ; parmi eux 40 % consomment bio (B) ; parmi les autres, 360 consomment bio.\n1) p(T), p(T̄ ∩ B), p(T ∩ B). 2) Justifier p(B) = 0,31. 3) La ville donne 500 UM aux ménages T et 200 UM aux ménages B (cumulables). Loi de S, espérance, variance, écart type.",
  "a": "1) p(T) = 0,7 ; p(T̄ ∩ B) = 360/12 000 = 0,03 ; p(T ∩ B) = 0,7 × 0,4 = 0,28.\n2) p(B) = 0,28 + 0,03 = 0,31.\n3) S = 0 : 0,27 ; S = 200 : 0,03 ; S = 500 : 0,42 ; S = 700 : 0,28. E(S) = 6 + 210 + 196 = 412 UM. E(S²) = 243 400 ; V = 243 400 − 412² = 73 656 ; σ ≈ 271,4 UM. (Montants doublés : E = 824, σ ≈ 542,8.)"},
 {"k": "book", "src": "p. 211, ex. 15", "q": "Un restaurant : plat à 80 UM, dessert macarons (40 UM) ou tarte (50 UM), café 20 UM en option. 70 % des clients prennent les macarons ; parmi eux 80 % prennent un café ; parmi les clients « tarte », 60 % prennent un café. S est la somme payée.\na) Valeurs et loi de S. b) Espérance de S.",
  "a": "a) 120 (macarons sans café) : 0,14 ; 140 (macarons + café) : 0,56 ; 130 (tarte sans café) : 0,12 ; 150 (tarte + café) : 0,18.\nb) E(S) = 16,8 + 78,4 + 15,6 + 27 = 137,8 UM : c’est la dépense moyenne par client."},
 {"k": "book", "src": "p. 212, ex. 16", "q": "On jette 5 fois une pièce équilibrée. G = 50 si l’on obtient cinq résultats identiques, 10 si quatre résultats identiques exactement, −15 sinon. Loi, espérance et écart type de G.",
  "a": "P(G = 50) = 2/32 ; P(G = 10) = 2 × 5/32 = 10/32 ; P(G = −15) = 20/32. E(G) = (100 + 100 − 300)/32 = −3,125. E(G²) = 10 500/32 = 328,125 ; V ≈ 318,36 ; σ ≈ 17,84."},
 {"k": "extra", "src": "", "q": "Une boîte contient 3 boules rouges et 2 blanches. On tire deux boules sans remise. Calculer la probabilité que la deuxième soit rouge sachant que la première est rouge, puis la probabilité de tirer deux rouges.",
  "a": "Après une rouge il reste 2 rouges sur 4 : p = 1/2. P(R₁ ∩ R₂) = (3/5) × (1/2) = 3/10."},
 {"k": "int", "src": "", "q": "Une usine fabrique des pièces sur deux machines : A produit 60 % des pièces dont 2 % sont défectueuses ; B produit 40 % des pièces dont 5 % sont défectueuses.\n1) Quelle est la probabilité qu’une pièce prise au hasard soit défectueuse ?\n2) Une pièce est défectueuse : quelle est la probabilité qu’elle vienne de A ?",
  "a": "1) p(D) = 0,6 × 0,02 + 0,4 × 0,05 = 0,012 + 0,02 = 0,032.\n2) p_D(A) = 0,012/0,032 = 0,375."},
]




# extras-mats-v2 : 4 exercices supplémentaires par série (mêmes thèmes, solutions vérifiées par calcul)
def _add(t, items):
    L = SERIES[t]
    i = max(k for k, e in enumerate(L) if e['k'] != 'int') + 1
    L[i:i] = [{'k': 'extra', 'src': '', 'q': e['q'], 'a': e['a']} for e in items]


_add('Chapitre 1 : Exercices (polynômes et fractions)', [
 {
  "q": "P(x) = 2x³ − x² − 13x − 6.\n1) Vérifier que 3 est racine de P.\n2) Factoriser P(x) en produit de trois facteurs du premier degré.\n3) Résoudre P(x) ≤ 0.",
  "a": "1) P(3) = 54 − 9 − 39 − 6 = 0.\n2) Hörner avec 3 : P(x) = (x − 3)(2x² + 5x + 2) ; Δ = 25 − 16 = 9, racines −2 et −1/2 : P(x) = (x − 3)(x + 2)(2x + 1).\n3) Tableau de signes : P(x) ≤ 0 ⇔ x ∈ ]−∞ ; −2] ∪ [−1/2 ; 3]."
 },
 {
  "q": "Effectuer la division euclidienne de A(x) = x⁴ + 2x³ − x + 3 par B(x) = x² + 1.",
  "a": "x⁴ + 2x³ − x + 3 = (x² + 1)(x²) + 2x³ − x² − x + 3 ; puis 2x³ − x² − x + 3 = (x² + 1)(2x) − x² − 3x + 3 ; puis −x² − 3x + 3 = (x² + 1)(−1) − 3x + 4.\nQ(x) = x² + 2x − 1 et R(x) = −3x + 4 (deg R < 2)."
 },
 {
  "q": "Le polynôme x³ − 6x² + 11x − 6 a trois racines a, b, c.\n1) Sans les calculer, donner a + b + c, ab + bc + ca et abc.\n2) En déduire a² + b² + c².\n3) Vérifier en trouvant les racines (1 est racine évidente).",
  "a": "1) a + b + c = 6 ; ab + bc + ca = 11 ; abc = 6.\n2) a² + b² + c² = (a + b + c)² − 2(ab + bc + ca) = 36 − 22 = 14.\n3) x³ − 6x² + 11x − 6 = (x − 1)(x² − 5x + 6) = (x − 1)(x − 2)(x − 3) : 1 + 4 + 9 = 14 ✓."
 },
 {
  "q": "P(x) = x³ + mx² − 4x + 4.\n1) Déterminer m pour que P soit divisible par x − 2.\n2) Pour cette valeur, factoriser P(x).",
  "a": "1) P(2) = 8 + 4m − 8 + 4 = 4m + 4 = 0 ⇔ m = −1.\n2) P(x) = x³ − x² − 4x + 4 = x²(x − 1) − 4(x − 1) = (x − 1)(x − 2)(x + 2)."
 }
])
_add('Chapitre 2 : Exercices (équations, systèmes, matrices)', [
 {
  "q": "Résoudre dans ℝ : x⁴ − 13x² + 36 = 0 (équation bicarrée).",
  "a": "On pose X = x² ≥ 0 : X² − 13X + 36 = 0, Δ = 169 − 144 = 25, X = 4 ou X = 9.\nx² = 4 ⇔ x = ±2 ; x² = 9 ⇔ x = ±3. S = {−3 ; −2 ; 2 ; 3}."
 },
 {
  "q": "Résoudre dans ℝ : √(x + 5) = x − 1.",
  "a": "Conditions : x + 5 ≥ 0 et x − 1 ≥ 0, donc x ≥ 1. En élevant au carré : x + 5 = x² − 2x + 1 ⇔ x² − 3x − 4 = 0 ⇔ x = 4 ou x = −1. Seul x = 4 vérifie x ≥ 1 (√9 = 3 ✓). S = {4}."
 },
 {
  "q": "On considère le système 2x + 3y = 12 ; x − y = 1.\n1) Écrire le système sous la forme AX = B et calculer det A.\n2) Calculer A⁻¹ et résoudre le système.",
  "a": "1) A = (2 3 ; 1 −1), B = (12 ; 1). det A = −2 − 3 = −5 ≠ 0.\n2) A⁻¹ = (1/−5)(−1 −3 ; −1 2) = (1/5)(1 3 ; 1 −2). X = A⁻¹B : x = (12 + 3)/5 = 3 ; y = (12 − 2)/5 = 2. S = {(3 ; 2)}."
 },
 {
  "q": "Le prix d’un ticket de concert est x UM. À 500 UM, 300 personnes viennent ; chaque baisse de 50 UM attire 60 personnes de plus. Pour un prix x = 500 − 50k (k entier), la recette est R = (500 − 50k)(300 + 60k).\n1) Développer R en fonction de k.\n2) Pour quelles valeurs de k la recette dépasse-t-elle 162 000 UM ?",
  "a": "1) R = 150 000 + 30 000k − 15 000k − 3000k² = −3000k² + 15 000k + 150 000.\n2) R > 162 000 ⇔ −3000k² + 15 000k − 12 000 > 0 ⇔ k² − 5k + 4 < 0 ⇔ (k − 1)(k − 4) < 0 ⇔ 1 < k < 4. Donc k = 2 ou k = 3 (prix 400 UM ou 350 UM, recette 168 000 UM dans les deux cas)."
 }
])
_add('Chapitre 3 : Continuité et théorème des valeurs intermédiaires', [
 {
  "q": "Montrer que l’équation x³ − 3x − 3 = 0 admet une unique solution α dans [2 ; 3] et donner un encadrement de α d’amplitude 0,1.",
  "a": "f(x) = x³ − 3x − 3 : f′(x) = 3(x² − 1) > 0 sur [2 ; 3] ; f continue et strictement croissante ; f(2) = −1 < 0 et f(3) = 15 > 0 : solution unique α (théorème des valeurs intermédiaires).\nf(2,1) = 9,261 − 6,3 − 3 = −0,039 < 0 et f(2,2) = 10,648 − 6,6 − 3 = 1,048 > 0 : 2,1 < α < 2,2."
 },
 {
  "q": "Calculer : a) lim (x → 2) (x³ − 8)/(x − 2) ; b) lim (x → 0) (√(x² + 9) − 3)/x² ; c) lim (x → 0) (1 − cos 2x)/x².",
  "a": "a) x³ − 8 = (x − 2)(x² + 2x + 4) : limite 4 + 4 + 4 = 12.\nb) Conjuguée : x²/(x²(√(x² + 9) + 3)) = 1/(√(x² + 9) + 3) → 1/6.\nc) 1 − cos 2x = 2sin²x : 2(sin x/x)² → 2."
 },
 {
  "q": "Calculer : a) lim (x → +∞) (√(x² + 4x) − x) ; b) lim (x → −∞) (x + 1)/√(x² + 1).",
  "a": "a) 4x/(√(x² + 4x) + x) = 4/(√(1 + 4/x) + 1) → 2.\nb) Pour x < 0, √(x² + 1) = −x√(1 + 1/x²) : (x + 1)/√(x² + 1) = (1 + 1/x)/(−√(1 + 1/x²)) → −1."
 },
 {
  "q": "f(x) = (x² + ax − 2)/(x − 1) pour x ≠ 1.\n1) Pour quelle valeur de a la fonction f admet-elle une limite finie en 1 ?\n2) Préciser alors le prolongement par continuité de f en 1.",
  "a": "1) Le dénominateur tend vers 0 ; une limite finie exige que le numérateur s’annule en 1 : 1 + a − 2 = 0 ⇔ a = 1.\n2) x² + x − 2 = (x − 1)(x + 2) : f(x) = x + 2 → 3. Le prolongement est f(1) = 3."
 }
])
_add('Chapitre 4 : Barycentre d’un système de points pondérés', [
 {
  "q": "Dans un repère, A(1 ; 0) et B(6 ; 5). Déterminer les coordonnées du barycentre G de {(A ; 2), (B ; 3)} et vérifier que G ∈ [AB].",
  "a": "x_G = (2 × 1 + 3 × 6)/5 = 4 ; y_G = (0 + 15)/5 = 3. G(4 ; 3). Les coefficients sont de même signe : G ∈ [AB] (AG→ = (3/5)AB→)."
 },
 {
  "q": "A(0 ; 0), B(6 ; 0), C(0 ; 6). G = bar{(A ; 1), (B ; 2), (C ; −1)}.\n1) Calculer les coordonnées de G.\n2) Réduire le vecteur MA→ + 2MB→ − MC→.",
  "a": "1) Somme des coefficients 2 : x_G = (0 + 12 − 0)/2 = 6 ; y_G = (0 + 0 − 6)/2 = −3. G(6 ; −3).\n2) MA→ + 2MB→ − MC→ = 2MG→ pour tout point M."
 },
 {
  "q": "A et B sont deux points tels que AB = 4 et I est le milieu de [AB].\n1) Montrer que pour tout point M : MA² − MB² = 2IM⃗ · AB⃗.\n2) Déterminer l’ensemble des points M tels que MA² − MB² = 12.",
  "a": "1) MA² − MB² = (MA⃗ − MB⃗) · (MA⃗ + MB⃗) avec MA⃗ − MB⃗ = BA⃗ et MA⃗ + MB⃗ = 2MI⃗ : MA² − MB² = 2MI⃗ · BA⃗ = 2IM⃗ · AB⃗.\n2) 2IM⃗ · AB⃗ = 12 ⇔ IM⃗ · AB⃗ = 6. Si H est le projeté orthogonal de M sur (AB) : IH × AB = 6 avec H du côté de B, soit IH = 3/2. L’ensemble est la droite perpendiculaire à (AB) passant par le point H de [IB] tel que IH = 1,5."
 },
 {
  "q": "A et B sont deux points tels que AB = 3. G = bar{(A ; 2), (B ; −1)}.\n1) Placer G (exprimer AG→ en fonction de AB→).\n2) Montrer que 2MA² − MB² = MG² + 2GA² − GB² puis déterminer l’ensemble des M tels que 2MA² − MB² = −18.",
  "a": "1) AG→ = (−1/1)AB→ = −AB→ : G est le symétrique de B par rapport à A ; GA = 3, GB = 6.\n2) En introduisant G : 2MA² − MB² = (2 − 1)MG² + 2GA² − GB² (car 2GA→ − GB→ = 0⃗) = MG² + 18 − 36 = MG² − 18.\n2MA² − MB² = −18 ⇔ MG² = 0 ⇔ M = G : l’ensemble est réduit au point G."
 }
])
_add('Chapitre 5 : Primitives', [
 {
  "q": "Déterminer une primitive sur l’intervalle indiqué de : a) f(x) = x³ − 3x² + 2 sur ℝ ; b) g(x) = 1/(2x + 1)² sur ]−1/2 ; +∞[ ; c) h(x) = x(x² + 1)³ sur ℝ.",
  "a": "a) F(x) = x⁴/4 − x³ + 2x.\nb) Forme u′/u² avec u = 2x + 1 : G(x) = −1/(2(2x + 1)).\nc) Forme (1/2)u′u³ avec u = x² + 1 : H(x) = (x² + 1)⁴/8."
 },
 {
  "q": "Déterminer une primitive de : a) f(x) = 1/√(2x − 1) sur ]1/2 ; +∞[ ; b) g(x) = sin 3x + cos 2x sur ℝ.",
  "a": "a) Forme u′/(2√u) avec u = 2x − 1 (u′ = 2) : F(x) = √(2x − 1).\nb) G(x) = −cos(3x)/3 + sin(2x)/2."
 },
 {
  "q": "Déterminer la primitive F de f(x) = 3x² − 2x + 3 sur ℝ telle que F(1) = 5.",
  "a": "Les primitives sont F(x) = x³ − x² + 3x + C. F(1) = 1 − 1 + 3 + C = 3 + C = 5 ⇒ C = 2. F(x) = x³ − x² + 3x + 2."
 },
 {
  "q": "f(x) = (x − 1)/(x + 2).\n1) Calculer f′(x).\n2) En déduire une primitive de 3/(x + 2)² sur ]−2 ; +∞[.\n3) Équation de la tangente à la courbe de g(x) = x² − 3x au point d’abscisse 2.",
  "a": "1) f′(x) = ((x + 2) − (x − 1))/(x + 2)² = 3/(x + 2)².\n2) f est donc une primitive de 3/(x + 2)² (de même que −3/(x + 2)).\n3) g(2) = −2 ; g′(x) = 2x − 3, g′(2) = 1 : y = (x − 2) − 2 = x − 4."
 }
])
_add('Chapitre 6 : Angles orientés de vecteurs', [
 {
  "q": "Donner la mesure principale de : a) 37π/6 ; b) −29π/4 ; c) 2025π.",
  "a": "a) 37π/6 = 6π + π/6 : mesure principale π/6.\nb) −29π/4 = −8π + 3π/4 : 3π/4.\nc) 2025π = 2024π + π = 1012 × 2π + π : π."
 },
 {
  "q": "u⃗, v⃗, w⃗ sont des vecteurs non nuls tels que (u⃗ ; v⃗) = 2π/3 et (u⃗ ; w⃗) = −π/4. Calculer (v⃗ ; w⃗) puis (−v⃗ ; w⃗).",
  "a": "Chasles : (v⃗ ; w⃗) = (v⃗ ; u⃗) + (u⃗ ; w⃗) = −2π/3 − π/4 = −11π/12 [2π].\n(−v⃗ ; w⃗) = (v⃗ ; w⃗) + π = π/12 [2π]."
 },
 {
  "q": "ABCD est un carré direct de centre O. Donner la mesure principale de : (AB→ ; AD→) ; (OA→ ; OB→) ; (AB→ ; CD→) ; (AC→ ; AB→).",
  "a": "(AB→ ; AD→) = π/2 (carré direct) ; (OA→ ; OB→) = π/2 (diagonales perpendiculaires, rotation directe de A vers B) ; CD→ = −AB→ donc (AB→ ; CD→) = π ; (AC→ ; AB→) = −π/4 (la diagonale fait un angle de π/4 avec le côté)."
 },
 {
  "q": "A, B, C sont trois points distincts. Montrer que A, B, C sont alignés si et seulement si (AB→ ; AC→) = 0 [π]. Application : si (AB→ ; AC→) = 5π/6 et (AC→ ; AD→) = π/6, que dire de A, B, D ?",
  "a": "AB→ et AC→ sont colinéaires ⇔ leur angle vaut 0 ou π [2π] ⇔ (AB→ ; AC→) = 0 [π] ⇔ A, B, C alignés.\nApplication : (AB→ ; AD→) = 5π/6 + π/6 = π : AB→ et AD→ sont de sens contraires ; A, B, D sont alignés et A est entre B et D."
 }
])
_add('Chapitre 7 : Formules trigonométriques et équations', [
 {
  "q": "Résoudre dans [0 ; 2π[ : 2sin²x + sin x − 1 = 0.",
  "a": "X = sin x : 2X² + X − 1 = 0 ⇔ X = 1/2 ou X = −1.\nsin x = 1/2 ⇔ x = π/6 ou x = 5π/6 ; sin x = −1 ⇔ x = 3π/2. S = {π/6 ; 5π/6 ; 3π/2}."
 },
 {
  "q": "1) Montrer que sin x − cos x = √2 sin(x − π/4).\n2) Résoudre dans ]−π ; π] : sin x − cos x = 1.",
  "a": "1) √2 sin(x − π/4) = √2(sin x × √2/2 − cos x × √2/2) = sin x − cos x.\n2) sin(x − π/4) = 1/√2 = sin(π/4) ⇔ x − π/4 = π/4 + 2kπ ou x − π/4 = π − π/4 + 2kπ ⇔ x = π/2 + 2kπ ou x = π + 2kπ. Dans ]−π ; π] : S = {π/2 ; π}."
 },
 {
  "q": "En remarquant que π/12 = π/3 − π/4, calculer sin(π/12) et cos(π/12).",
  "a": "sin(π/12) = sin(π/3)cos(π/4) − cos(π/3)sin(π/4) = (√3/2)(√2/2) − (1/2)(√2/2) = (√6 − √2)/4.\ncos(π/12) = cos(π/3)cos(π/4) + sin(π/3)sin(π/4) = (√2 + √6)/4."
 },
 {
  "q": "Linéariser sin⁴x (exprimer sin⁴x en fonction de cos 2x et cos 4x).",
  "a": "sin²x = (1 − cos 2x)/2, donc sin⁴x = (1 − 2cos 2x + cos²2x)/4 et cos²2x = (1 + cos 4x)/2.\nsin⁴x = (1 − 2cos 2x)/4 + (1 + cos 4x)/8 = 3/8 − (1/2)cos 2x + (1/8)cos 4x."
 }
])
_add('Chapitre 8 : Produit scalaire et applications', [
 {
  "q": "Dans un triangle ABC, AB = 5, AC = 8 et l’angle Â mesure π/3.\n1) Calculer AB→ · AC→.\n2) Calculer BC.",
  "a": "1) AB→ · AC→ = 5 × 8 × cos(π/3) = 20.\n2) Al-Kashi : BC² = 25 + 64 − 2 × 20 = 49, BC = 7."
 },
 {
  "q": "Dans un repère orthonormé, u⃗(3 ; −1) et v⃗(2 ; 4).\n1) Calculer u⃗ · v⃗, ‖u⃗‖ et ‖v⃗‖.\n2) En déduire cos(u⃗ ; v⃗).",
  "a": "1) u⃗ · v⃗ = 6 − 4 = 2 ; ‖u⃗‖ = √10 ; ‖v⃗‖ = √20 = 2√5.\n2) cos(u⃗ ; v⃗) = 2/(√10 × 2√5) = 1/√50 = √2/10 ≈ 0,141."
 },
 {
  "q": "1) Calculer la distance du point A(1 ; 2) à la droite D : 3x − 4y + 10 = 0.\n2) Déterminer le centre et le rayon du cercle C : x² + y² − 4x + 6y − 3 = 0.",
  "a": "1) d = |3 − 8 + 10|/√(9 + 16) = 5/5 = 1.\n2) (x − 2)² + (y + 3)² = 3 + 4 + 9 = 16 : centre Ω(2 ; −3), rayon 4."
 },
 {
  "q": "ABC est un triangle avec AB = 6, AC = 8, BC = 10 et I milieu de [BC]. Calculer la longueur de la médiane AI (théorème de la médiane).",
  "a": "AB² + AC² = 2AI² + BC²/2 ⇔ 36 + 64 = 2AI² + 50 ⇔ AI² = 25 ⇔ AI = 5. (Le triangle est rectangle en A et AI = BC/2.)"
 }
])
_add('Chapitre 9 : Étude et représentation de fonctions', [
 {
  "q": "f(x) = (x² + x + 4)/(x + 1).\n1) Écrire f(x) = x + c/(x + 1).\n2) Asymptotes de la courbe.\n3) Variations de f.",
  "a": "1) x² + x + 4 = x(x + 1) + 4 : f(x) = x + 4/(x + 1).\n2) Asymptote verticale x = −1 ; asymptote oblique y = x (f(x) − x → 0 en ±∞).\n3) f′(x) = 1 − 4/(x + 1)² = (x − 1)(x + 3)/(x + 1)². Croissante sur ]−∞ ; −3], décroissante sur [−3 ; −1[ et ]−1 ; 1], croissante sur [1 ; +∞[. Maximum local f(−3) = −5, minimum local f(1) = 3."
 },
 {
  "q": "f(x) = x³ − 3x + 2.\n1) Factoriser f(x).\n2) Dresser le tableau de variations.\n3) Discuter selon m le nombre de solutions de f(x) = m.",
  "a": "1) f(1) = 0 : f(x) = (x − 1)(x² + x − 2) = (x − 1)²(x + 2).\n2) f′(x) = 3(x − 1)(x + 1) : croissante sur ]−∞ ; −1], décroissante sur [−1 ; 1], croissante sur [1 ; +∞[ ; maximum f(−1) = 4, minimum f(1) = 0.\n3) m < 0 ou m > 4 : 1 solution ; m = 0 ou m = 4 : 2 solutions ; 0 < m < 4 : 3 solutions."
 },
 {
  "q": "f(x) = √(x² − 2x + 5).\n1) Montrer que f est définie sur ℝ.\n2) Montrer que les droites y = x − 1 et y = −x + 1 sont asymptotes respectivement en +∞ et en −∞.",
  "a": "1) x² − 2x + 5 = (x − 1)² + 4 > 0.\n2) f(x) − (x − 1) = 4/(√((x − 1)² + 4) + (x − 1)) → 0 en +∞. En −∞, f(x) − (−x + 1) = 4/(√((x − 1)² + 4) − (x − 1)) → 0. D’où les deux asymptotes obliques."
 },
 {
  "q": "f(x) = 2sin x + sin 2x sur [0 ; π].\n1) Montrer que f′(x) = 2(2cos x − 1)(cos x + 1).\n2) Dresser le tableau de variations de f sur [0 ; π].",
  "a": "1) f′(x) = 2cos x + 2cos 2x = 2(cos x + 2cos²x − 1) = 2(2cos x − 1)(cos x + 1).\n2) cos x + 1 ≥ 0 ; 2cos x − 1 > 0 ⇔ x < π/3. f croissante sur [0 ; π/3], décroissante sur [π/3 ; π]. f(0) = 0, f(π/3) = √3 + √3/2 = 3√3/2, f(π) = 0."
 }
])
_add('Chapitre 10 : Raisonnement par récurrence et limites de suites', [
 {
  "q": "Démontrer par récurrence que pour tout entier naturel n, 5ⁿ − 1 est divisible par 4.",
  "a": "Initialisation : 5⁰ − 1 = 0, divisible par 4.\nHérédité : si 5ⁿ − 1 = 4k, alors 5ⁿ⁺¹ − 1 = 5 × 5ⁿ − 1 = 5(4k + 1) − 1 = 20k + 4 = 4(5k + 1).\nConclusion : vrai pour tout n."
 },
 {
  "q": "u₀ = 3 et uₙ₊₁ = (uₙ + 4)/2. On pose vₙ = uₙ − 4.\n1) Montrer que (vₙ) est géométrique.\n2) Exprimer uₙ en fonction de n et calculer lim uₙ.\n3) Montrer que (uₙ) est croissante.",
  "a": "1) vₙ₊₁ = (uₙ + 4)/2 − 4 = (uₙ − 4)/2 = vₙ/2 : raison 1/2, v₀ = −1.\n2) uₙ = 4 − (1/2)ⁿ → 4.\n3) uₙ₊₁ − uₙ = −(1/2)ⁿ⁺¹ + (1/2)ⁿ = (1/2)ⁿ⁺¹ > 0."
 },
 {
  "q": "Calculer les limites : a) (2n + 3)/(n − 1) ; b) n − √(n² − n) ; c) (2ⁿ + 3ⁿ)/3ⁿ.",
  "a": "a) (2 + 3/n)/(1 − 1/n) → 2.\nb) n/(n + √(n² − n)) = 1/(1 + √(1 − 1/n)) → 1/2.\nc) (2/3)ⁿ + 1 → 1."
 },
 {
  "q": "1) Calculer la somme des 20 premiers nombres impairs 1 + 3 + … + 39.\n2) Calculer S = 3 + 6 + 12 + … + 1536 (termes d’une suite géométrique).",
  "a": "1) Suite arithmétique de raison 2, 20 termes : S = 20 × (1 + 39)/2 = 400.\n2) Raison 2, premier terme 3 ; 1536 = 3 × 2⁹ : 10 termes. S = 3(2¹⁰ − 1)/(2 − 1) = 3 × 1023 = 3069."
 }
])
_add('Chapitre 11 : Rotations, homothéties et applications', [
 {
  "q": "Dans un repère orthonormé direct, r est la rotation de centre O et d’angle −π/2.\n1) Déterminer l’image de A(2 ; 3) et de B(−1 ; 4).\n2) Vérifier que OA = OA′ et que OA⃗ · OA′⃗ = 0.",
  "a": "1) r(x ; y) = (y ; −x) : A′(3 ; −2) ; B′(4 ; 1).\n2) OA = OA′ = √13 ; OA⃗ · OA′⃗ = 2 × 3 + 3 × (−2) = 0 : l’angle (OA⃗ ; OA′⃗) est bien droit."
 },
 {
  "q": "h est l’homothétie de centre A(1 ; 1) et de rapport −2. Déterminer l’image de B(3 ; 2), puis l’image du cercle de centre B et de rayon 1.",
  "a": "AB′→ = −2AB→ = −2(2 ; 1) = (−4 ; −2) : B′(−3 ; −1).\nL’image du cercle est le cercle de centre B′(−3 ; −1) et de rayon |−2| × 1 = 2."
 },
 {
  "q": "ABC est un triangle équilatéral direct. Quelle est l’image de B par la rotation de centre A et d’angle π/3 ? En déduire la nature de R(A ; π/3) ∘ R(A ; −π/3).",
  "a": "AB = AC et (AB→ ; AC→) = π/3 : la rotation R(A ; π/3) transforme B en C.\nR(A ; π/3) ∘ R(A ; −π/3) est la rotation de centre A d’angle 0 : c’est l’identité."
 },
 {
  "q": "Soit la rotation r de centre Ω(1 ; 0) et d’angle π/3. Déterminer les coordonnées de l’image O′ de l’origine O.",
  "a": "En complexes : z′ = ω + e^(iπ/3)(z − ω) avec ω = 1 et z = 0 : z′ = 1 − (1/2 + i√3/2) = 1/2 − i√3/2. O′(1/2 ; −√3/2). (On vérifie ΩO′ = ΩO = 1.)"
 }
])
_add('Chapitre 12 : Vecteurs et géométrie dans l’espace', [
 {
  "q": "A(2 ; 0 ; 1), B(1 ; 1 ; 0), C(0 ; 2 ; 3).\n1) Montrer que A, B, C ne sont pas alignés.\n2) Montrer que n⃗(1 ; 1 ; 0) est normal au plan (ABC) et donner une équation de ce plan.",
  "a": "1) AB→(−1 ; 1 ; −1) et AC→(−2 ; 2 ; 2) ne sont pas colinéaires (rapports −1/−2 = 1/2 mais −1/2 ≠ 1/2 pour z).\n2) n⃗ · AB→ = −1 + 1 + 0 = 0 et n⃗ · AC→ = −2 + 2 + 0 = 0 : n⃗ est normal. (ABC) : x + y + d = 0 avec A : 2 + d = 0 ⇒ x + y − 2 = 0."
 },
 {
  "q": "Déterminer le point d’intersection de la droite D : x = 1 + 2t, y = −t, z = 3 + t (t ∈ ℝ) et du plan P : x + y + z = 6.",
  "a": "(1 + 2t) + (−t) + (3 + t) = 6 ⇔ 4 + 2t = 6 ⇔ t = 1. Point d’intersection I(3 ; −1 ; 4)."
 },
 {
  "q": "Calculer la distance du point A(1 ; 2 ; 3) au plan P : 2x − y + 2z + 1 = 0.",
  "a": "d = |2 × 1 − 2 + 2 × 3 + 1|/√(4 + 1 + 4) = 7/3."
 },
 {
  "q": "Les vecteurs u⃗(1 ; −2 ; 3) et v⃗(4 ; 5 ; 2) sont-ils orthogonaux ? Donner une représentation paramétrique de la droite passant par A(0 ; 1 ; −1) de vecteur directeur u⃗.",
  "a": "u⃗ · v⃗ = 4 − 10 + 6 = 0 : ils sont orthogonaux.\nDroite : x = t, y = 1 − 2t, z = −1 + 3t (t ∈ ℝ)."
 }
])
_add('Chapitre 13 : Dénombrement', [
 {
  "q": "Une course réunit 8 coureurs.\n1) Combien de podiums (1er, 2e, 3e) possibles ?\n2) Combien de groupes de 3 qualifiés (sans ordre) ?",
  "a": "1) Arrangements : A₈³ = 8 × 7 × 6 = 336.\n2) Combinaisons : C₈³ = 56."
 },
 {
  "q": "Une classe compte 7 garçons et 5 filles. On forme une délégation de 4 élèves.\n1) Combien de délégations comportent 2 garçons et 2 filles ?\n2) Combien comportent au moins 2 filles ?",
  "a": "1) C₇² × C₅² = 21 × 10 = 210.\n2) Total C₁₂⁴ = 495 ; 0 fille : C₇⁴ = 35 ; 1 fille : C₅¹ × C₇³ = 5 × 35 = 175. Au moins 2 filles : 495 − 35 − 175 = 285."
 },
 {
  "q": "Combien de nombres de 3 chiffres (le premier non nul) peut-on former ? Combien ont leurs trois chiffres distincts ? Combien ont au moins deux chiffres égaux ?",
  "a": "Total : 9 × 10 × 10 = 900. Chiffres distincts : 9 × 9 × 8 = 648. Au moins deux chiffres égaux : 900 − 648 = 252."
 },
 {
  "q": "Déterminer le coefficient de x² dans le développement de (2x − 1)⁵.",
  "a": "Terme général C₅ᵏ (2x)ᵏ (−1)⁵⁻ᵏ. Pour k = 2 : C₅² × 2² × (−1)³ = 10 × 4 × (−1) = −40."
 }
])
_add('Chapitre 14 : Échantillonnage et intervalle de fluctuation', [
 {
  "q": "Une pièce est supposée équilibrée (p = 0,5). Sur 100 lancers, on obtient 61 « Pile ».\n1) Donner l’intervalle de fluctuation au seuil 95 %.\n2) Peut-on considérer la pièce équilibrée ?",
  "a": "1) n = 100 ≥ 25, 0,2 ≤ p ≤ 0,8 : I = [0,5 − 1/√100 ; 0,5 + 1/√100] = [0,4 ; 0,6].\n2) f = 0,61 ∉ I : on rejette l’hypothèse au seuil 95 % ; la pièce est probablement truquée (risque d’erreur 5 %)."
 },
 {
  "q": "Dans une ville, 60 % des familles possèdent une voiture. Dans un quartier, sur 150 familles, 81 en possèdent une. Le quartier est-il conforme à la ville au seuil 95 % ?",
  "a": "I = [0,6 − 1/√150 ; 0,6 + 1/√150] ≈ [0,518 ; 0,682]. f = 81/150 = 0,54 ∈ I : on ne rejette pas l’hypothèse ; le quartier est conforme."
 },
 {
  "q": "Quelle taille minimale n d’échantillon faut-il pour que l’intervalle de fluctuation [p − 1/√n ; p + 1/√n] ait une amplitude au plus égale à 0,1 ? Que devient cette taille si l’on veut une amplitude deux fois plus petite ?",
  "a": "Amplitude 2/√n ≤ 0,1 ⇔ √n ≥ 20 ⇔ n ≥ 400. Pour une amplitude 0,05 : √n ≥ 40 ⇔ n ≥ 1600 (il faut 4 fois plus d’observations)."
 },
 {
  "q": "Un fabricant annonce 20 % de pièces de qualité supérieure. Sur 625 pièces contrôlées, 105 sont de qualité supérieure. L’annonce est-elle crédible ?",
  "a": "n = 625, p = 0,2 : 1/√625 = 0,04, I = [0,16 ; 0,24]. f = 105/625 = 0,168 ∈ I : l’annonce est compatible avec l’observation au seuil 95 %."
 }
])
_add('Chapitre 15 : Probabilités', [
 {
  "q": "Une urne contient 4 boules rouges et 6 boules noires. On tire simultanément 2 boules.\n1) Probabilité d’avoir 2 rouges.\n2) Probabilité d’avoir une boule de chaque couleur.\n3) Probabilité d’avoir au moins une rouge.",
  "a": "card Ω = C₁₀² = 45.\n1) C₄²/45 = 6/45 = 2/15.\n2) 4 × 6/45 = 24/45 = 8/15.\n3) 1 − C₆²/45 = 1 − 15/45 = 2/3."
 },
 {
  "q": "Une usine : 30 % des pièces viennent de l’atelier A (2 % défectueuses), 70 % de l’atelier B (5 % défectueuses).\n1) Probabilité qu’une pièce soit défectueuse.\n2) Une pièce est défectueuse : probabilité qu’elle vienne de A.",
  "a": "1) P(D) = 0,3 × 0,02 + 0,7 × 0,05 = 0,006 + 0,035 = 0,041.\n2) P_D(A) = 0,006/0,041 = 6/41 ≈ 0,146."
 },
 {
  "q": "On lance deux pièces équilibrées. On gagne 5 UM si on obtient deux « Pile », 1 UM pour un seul « Pile », et on perd 4 UM si on n’obtient aucun « Pile ». X est le gain.\n1) Loi de X.\n2) Espérance de X. Le jeu est-il favorable ?",
  "a": "1) Ω = {PP ; PF ; FP ; FF} équiprobables : P(X = 5) = 1/4 ; P(X = 1) = 2/4 = 1/2 ; P(X = −4) = 1/4.\n2) E(X) = 5/4 + 1/2 − 1 = 3/4 = 0,75 UM > 0 : le jeu est favorable au joueur."
 },
 {
  "q": "A et B sont deux événements indépendants avec P(A) = 1/2 et P(B) = 1/3. Calculer P(A ∩ B), P(A ∪ B) et P(Ā ∩ B̄).",
  "a": "P(A ∩ B) = (1/2)(1/3) = 1/6. P(A ∪ B) = 1/2 + 1/3 − 1/6 = 2/3. P(Ā ∩ B̄) = 1 − P(A ∪ B) = 1/3 (= (1/2)(2/3))."
 }
])
