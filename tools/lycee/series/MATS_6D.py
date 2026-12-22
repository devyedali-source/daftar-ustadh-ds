# Série d'exercices de fin de chapitre — Mathématiques 6D.
# k = "book" : exercice du manuel (src = page et numéro) ; "extra" : exercice du même type ; "int" : situation d'intégration.
SERIES = {}

SERIES["Chapitre I : Fractions rationnelles et éléments simples"] = [
 {"k": "book", "src": "p. 16, ex. 1", "q": "Vrai ou faux ? a) Si une fonction polynôme est de degré 3, son carré est de degré 9. b) Une fonction polynôme admet toujours une racine. c) P(x) = x⁵ + x⁴ + 7x + 1 n’a pas de racine positive. d) Deux polynômes qui ont les mêmes racines sont égaux. e) Si a est racine de R et de S, R(x) − S(x) est factorisable par x − a.",
  "a": "a) Faux : degré 6 (x³ ↦ x⁶). b) Faux : x² + 1. c) Vrai : pour x ≥ 0, P(x) ≥ 1. d) Faux : x et 2x. e) Vrai : (R − S)(a) = 0."},
 {"k": "book", "src": "p. 16, ex. 2", "q": "P(x) = 2x³ − 14x − 12. a) Calculer P(−1). b) Factoriser P(x) par la division euclidienne. c) Résoudre P(x) = 0.",
  "a": "a) P(−1) = −2 + 14 − 12 = 0.\nb) P(x) = (x + 1)(2x² − 2x − 12) = 2(x + 1)(x − 3)(x + 2).\nc) S = {−2 ; −1 ; 3}."},
 {"k": "book", "src": "p. 16, ex. 3", "q": "Quotient et reste de la division de P(x) par x − a : a) x³ + 5x² − x + 1 par x + 1 ; b) 4x³ − 5x² − 2x + 3 par x − 2 ; c) x⁴ + 5x³ − x + 1 par x − 1.",
  "a": "a) Q = x² + 4x − 5, R = 6. b) Q = 4x² + 3x + 4, R = 11. c) Q = x³ + 6x² + 6x + 5, R = 6. (Chaque reste vaut P(a).)"},
 {"k": "book", "src": "p. 16, ex. 4", "q": "P(x) = x⁵ − 3x⁴ + 4x³ − 12x² + 5x − 15 (Correction : le manuel omet le terme −12x² ; avec P(x) = x⁵ − 3x⁴ + 4x³ + 5x − 15, on trouve P(3) = 108 ≠ 0).\na) Montrer que 3 est une racine de P. b) Déterminer Q tel que P(x) = (x − 3)Q(x).",
  "a": "a) P(3) = 243 − 243 + 108 − 108 + 15 − 15 = 0.\nb) P(x) = x⁴(x − 3) + 4x²(x − 3) + 5(x − 3) = (x − 3)(x⁴ + 4x² + 5) ; Q(x) = x⁴ + 4x² + 5, toujours positif, donc 3 est la seule racine réelle."},
 {"k": "book", "src": "p. 16, ex. 5", "q": "P(x) = 2x³ + 7x² + 2x − 3. a) Calculer P(−3) et déterminer Q tel que P(x) = (x + 3)Q(x). b) Pour |x| ≤ 1, montrer que |2x² + x − 1| ≤ 2 et |x + 3| ≤ 4, puis |P(x)| ≤ 8.",
  "a": "a) P(−3) = 0 ; Q(x) = 2x² + x − 1.\nb) Sur [−1 ; 1], 2x² + x − 1 varie entre −9/8 et 2 ; 2 ≤ x + 3 ≤ 4. Donc |P(x)| ≤ 4 × 2 = 8."},
 {"k": "book", "src": "p. 16, ex. 6", "q": "P(x) = 2x⁴ − ax + b. 1) Montrer que P est divisible par x − 2 ⇔ 2a − b = 2⁵. 2) Avec 2a − b = 32 : a) déterminer Q tel que P = (x − 2)Q ; b) déterminer a pour que Q soit divisible par x + 1.",
  "a": "1) P(2) = 32 − 2a + b = 0 ⇔ 2a − b = 32.\n2) a) Q(x) = 2x³ + 4x² + 8x + 16 − a. b) Q(−1) = 10 − a = 0 ⇔ a = 10 (b = −12)."},
 {"k": "extra", "src": "", "q": "Décomposer en éléments simples : F(x) = (x + 5)/(x² − x − 2).",
  "a": "x² − x − 2 = (x + 1)(x − 2). F(x) = a/(x + 1) + b/(x − 2) avec x + 5 = a(x − 2) + b(x + 1) : x = −1 ⇒ a = −4/3 ; x = 2 ⇒ b = 7/3. F(x) = (−4/3)/(x + 1) + (7/3)/(x − 2)."},
 {"k": "int", "src": "", "q": "Le volume (en m³) d’un bassin en forme de pavé dépend d’un réglage x : V(x) = x³ − 7x² + 14x − 8. On veut savoir pour quels réglages le volume est nul ou positif.\n1) Vérifier que 1 est racine de V et factoriser V(x).\n2) Résoudre V(x) ≥ 0.",
  "a": "1) V(1) = 1 − 7 + 14 − 8 = 0 ; V(x) = (x − 1)(x² − 6x + 8) = (x − 1)(x − 2)(x − 4).\n2) Tableau de signes : V(x) ≥ 0 ⇔ x ∈ [1 ; 2] ∪ [4 ; +∞[."},
]

SERIES["Chapitre II : Exercices (équations, systèmes, matrices)"] = [
 {"k": "book", "src": "p. 44, ex. 13", "q": "Résoudre par la méthode du pivot de Gauss (systèmes triangulaires) :\na) 3x + 2y − 2z = −1 ; −3y + 2z = −4 ; −z = −7.\nb) −4x + 6y + 5z = 1 ; −4y − 3z = 4 ; −2z = 4.\nc) 3x = −6 ; x − 2y = −4 ; x + 3y − 2z = −5.",
  "a": "a) z = 7 ; −3y + 14 = −4 ⇒ y = 6 ; 3x + 12 − 14 = −1 ⇒ x = 1/3.\nb) z = −2 ; −4y + 6 = 4 ⇒ y = 1/2 ; −4x + 3 − 10 = 1 ⇒ x = −2.\nc) x = −2 ; −2 − 2y = −4 ⇒ y = 1 ; −2 + 3 − 2z = −5 ⇒ z = 3."},
 {"k": "book", "src": "p. 44, ex. 14 b", "q": "Résoudre : 4x + 4y − z = 1 ; 3x + y − 2z = 2 ; −2x + 2y + 3z = 5.",
  "a": "Le déterminant vaut 4(3 + 4) − 4(9 − 4) − (6 + 2) = 0. En posant z = 4x + 4y − 1, la 2e équation donne −5x − 7y = 0 et la 3e donne 10x + 14y = 8, soit 0 = 8 après substitution : le système est incompatible, S = ∅."},
 {"k": "book", "src": "p. 44, ex. 14 c", "q": "Résoudre : 3x + 2y − 2z = 2 ; −2x + y + 3z = 1 ; −x + 4y + 4z = 4.",
  "a": "Le déterminant est nul et la 3e équation est la somme de la 1re et du double de la 2e (aussi pour les seconds membres : 2 + 2 = 4) : infinité de solutions. Avec z = t : x = 8t/7, y = 1 − 5t/7, z = t (t ∈ ℝ)."},
 {"k": "book", "src": "p. 44, ex. 17", "q": "Représenter l’ensemble des points dont les coordonnées vérifient −2x + y + 2 ≤ 0 et −3x + 4y − 1 > 0.",
  "a": "−2x + y + 2 ≤ 0 ⇔ y ≤ 2x − 2 (sous la droite, bord compris) ; −3x + 4y − 1 > 0 ⇔ y > (3x + 1)/4 (au-dessus de la droite, bord exclu). Les droites se coupent en (9/5 ; 8/5) : la région est le secteur situé à droite de ce point, entre les deux droites."},
 {"k": "book", "src": "p. 44, ex. 18", "q": "(E) : x⁴ − 8x³ − 5x² − 8x + 1 = 0. 1) Montrer que (E) ⇔ X = x + 1/x et X² − 8X − 7 = 0. 2) Résoudre (E).",
  "a": "1) On divise par x² (0 n’est pas racine) et x² + 1/x² = X² − 2.\n2) X = 4 ± √23 ; seul X = 4 + √23 (|X| ≥ 2) donne des solutions : x = (4 + √23 ± √(35 + 8√23))/2."},
 {"k": "extra", "src": "", "q": "Résoudre par la méthode de Cramer : 2x − y = 7 et 3x + 4y = 5.",
  "a": "Δ = 8 + 3 = 11 ; Δx = 28 + 5 = 33 ; Δy = 10 − 21 = −11. x = 3, y = −1."},
 {"k": "int", "src": "", "q": "Un éleveur possède 50 animaux : des poules, des moutons et des vaches. On compte 140 pattes. Il les a achetés 690 000 UM au total : 1000 UM la poule, 15 000 UM le mouton, 60 000 UM la vache.\n1) Écrire le système.\n2) Combien a-t-il d’animaux de chaque sorte ?",
  "a": "1) p + m + v = 50 ; 2p + 4m + 4v = 140 ; 1000p + 15 000m + 60 000v = 690 000.\n2) Les deux premières donnent 2p + 4(50 − p) = 140 ⇒ p = 30 et m + v = 20. La troisième donne m + 4v = 44, d’où v = 8 et m = 12."},
]

SERIES["Chapitre III : Limites de suites, récurrence et suites adjacentes"] = [
 {"k": "book", "src": "p. 61, ex. 17 et 18", "q": "Limite de : a) (2n + 5)/(3n − 1) ; b) (−3n² + 2n + 1)/(2(n + 1)²) ; c) (10n − 3)/(n² − 2) ; d) (2n² − 1)/(3n + 2) ; e) (3n² − 4)/(n + 1) − 3n.",
  "a": "a) 2/3. b) −3/2. c) 0. d) +∞. e) (3n² − 4 − 3n² − 3n)/(n + 1) = (−3n − 4)/(n + 1) → −3."},
 {"k": "book", "src": "p. 61, ex. 19 et 21", "q": "Limite de : a) √(n + 2)/(n + 2) ; b) (n√n + n)/(n − 2) ; c) cos(2n)/√n ; d) n + 1 − cos n.",
  "a": "a) = 1/√(n + 2) → 0. b) ≈ √n → +∞. c) |cos 2n/√n| ≤ 1/√n → 0 (gendarmes). d) ≥ n → +∞ (comparaison)."},
 {"k": "book", "src": "p. 61, ex. 20", "q": "u₀ = 3 et uₙ₊₁ = (1/3)uₙ − 2 ; vₙ = uₙ + 3.\n1) a) Montrer que (vₙ) est géométrique. b) Exprimer vₙ puis uₙ.\n2) Sₙ = v₀ + … + vₙ et S′ₙ = u₀ + … + uₙ : calculer et donner les limites.",
  "a": "1) a) vₙ₊₁ = uₙ/3 + 1 = (vₙ − 3)/3 + 1 = vₙ/3 : raison 1/3, v₀ = 6. b) vₙ = 6(1/3)ⁿ ; uₙ = 6(1/3)ⁿ − 3.\n2) Sₙ = 6(1 − (1/3)ⁿ⁺¹)/(2/3) = 9(1 − (1/3)ⁿ⁺¹) → 9. S′ₙ = Sₙ − 3(n + 1) → −∞."},
 {"k": "book", "src": "p. 61, ex. 21 (suite monotone)", "q": "u₀ = 1 et uₙ₊₁ = uₙ + 2n + 3. 1) Monotonie. 2) Démontrer par récurrence que uₙ > n². 3) Convergence ?",
  "a": "1) uₙ₊₁ − uₙ = 2n + 3 > 0 : croissante.\n2) u₀ = 1 > 0. Si uₙ > n², alors uₙ₊₁ > n² + 2n + 3 > (n + 1)².\n3) uₙ > n² → +∞ : la suite diverge. (En fait uₙ = (n + 1)².)"},
 {"k": "extra", "src": "", "q": "uₙ = 1 − 1/n et vₙ = 1 + 1/n² (n ≥ 1). Montrer que ces suites sont adjacentes et donner leur limite commune.",
  "a": "(uₙ) est croissante, (vₙ) décroissante et vₙ − uₙ = 1/n² + 1/n → 0 : elles sont adjacentes ; limite commune 1."},
 {"k": "extra", "src": "", "q": "Démontrer par récurrence que pour tout n ≥ 1 : 1 + 3 + 5 + … + (2n − 1) = n².",
  "a": "n = 1 : 1 = 1². Si la somme vaut n² au rang n, au rang n + 1 elle vaut n² + (2n + 1) = (n + 1)². La propriété est vraie pour tout n ≥ 1."},
 {"k": "int", "src": "", "q": "Un patient prend 10 mg d’un médicament chaque matin ; en 24 h le corps élimine 30 % du produit. uₙ est la quantité dans le corps juste après la prise du jour n (u₀ = 10).\n1) Justifier que uₙ₊₁ = 0,7uₙ + 10.\n2) On pose wₙ = uₙ − 100/3 : montrer que (wₙ) est géométrique et exprimer uₙ.\n3) Vers quelle quantité tend uₙ ?",
  "a": "1) Il reste 70 % de la veille, plus la nouvelle prise.\n2) wₙ₊₁ = 0,7uₙ + 10 − 100/3 = 0,7(uₙ − 100/3) = 0,7wₙ ; w₀ = −70/3. uₙ = 100/3 − (70/3)(0,7)ⁿ.\n3) uₙ → 100/3 ≈ 33,3 mg."},
]

SERIES["Chapitre IV : Continuité et théorème des valeurs intermédiaires"] = [
 {"k": "book", "src": "p. 85, ex. 1", "q": "Utiliser les propriétés de comparaison pour calculer : lim (x → +∞) √(x² + cos²x) ; lim (x → +∞) x√(1 + sin²x) ; lim (x → −∞) x√(1 + sin²x).",
  "a": "√(x² + cos²x) ≥ |x| → +∞. Pour x > 0 : x√(1 + sin²x) ≥ x → +∞. Pour x < 0 : x√(1 + sin²x) ≤ x → −∞."},
 {"k": "book", "src": "p. 85, ex. 2", "q": "f(x) = (x + 1)/(√x − 1). Démontrer que pour x > 1, f(x) > √x + 1 ; en déduire la limite de f en +∞.",
  "a": "f(x) − (√x + 1) = [x + 1 − (x − 1)]/(√x − 1) = 2/(√x − 1) > 0. Comme √x + 1 → +∞, f(x) → +∞."},
 {"k": "book", "src": "p. 85, ex. 4 (d, e)", "q": "Limites en x₀ (à gauche et à droite) : d) f(x) = x/(x² − 4) − 1/(x − 2), x₀ = 2 ; e) f(x) = 1/(x(x − 1)) − 1/x, x₀ = 0.",
  "a": "d) f(x) = (x − x − 2)/(x² − 4) = −2/((x − 2)(x + 2)) : +∞ en 2⁻ et −∞ en 2⁺.\ne) f(x) = (1 − (x − 1))/(x(x − 1)) = (2 − x)/(x(x − 1)) : en 0⁺, x(x − 1) < 0 donc −∞ ; en 0⁻, x(x − 1) > 0 donc +∞."},
 {"k": "book", "src": "p. 85, ex. 5 d", "q": "Limite en 4 de f(x) = (x√x − 8)/(4 − x).",
  "a": "x√x − 8 = (√x)³ − 2³ = (√x − 2)(x + 2√x + 4) et 4 − x = (2 − √x)(2 + √x). f(x) = −(x + 2√x + 4)/(2 + √x) → −12/4 = −3."},
 {"k": "book", "src": "p. 85, ex. 6 (c, e)", "q": "Limites en +∞ et −∞ : c) f(x) = (√(3x² + 1) + 5x)/(3x − 1) ; e) f(x) = √(3x² + 1)/√(4x² + 3).",
  "a": "c) √(3x² + 1) ≈ √3|x| : en +∞, (√3 + 5)x/(3x) → (5 + √3)/3 ; en −∞, (−√3 + 5)x/(3x) → (5 − √3)/3.\ne) → √(3/4) = √3/2 en ±∞."},
 {"k": "book", "src": "p. 85, ex. 7", "q": "Calculer en 0 : a) x/sin x ; b) sin x/x + tan x ; c) tan 2x/(3x) ; d) sin 3x/(2x).",
  "a": "a) 1. b) 1 + 0 = 1. c) (2/3) × tan 2x/(2x) → 2/3. d) 3/2."},
 {"k": "extra", "src": "", "q": "Montrer que l’équation cos x = x admet une solution unique α dans [0 ; π/2] et donner un encadrement d’amplitude 0,1.",
  "a": "g(x) = cos x − x est continue et strictement décroissante sur [0 ; π/2] ; g(0) = 1 > 0 et g(π/2) = −π/2 < 0 : solution unique (TVI). g(0,7) ≈ 0,065 > 0 et g(0,8) ≈ −0,103 < 0 : 0,7 < α < 0,8."},
 {"k": "int", "src": "", "q": "La concentration d’un médicament dans le sang t heures après une injection est C(t) = 10t/(t² + 1) (en mg/L).\n1) Justifier qu’il existe un instant de [0 ; 1] où la concentration vaut 4 mg/L, puis le calculer.\n2) Quelle est la limite de C(t) quand t → +∞ ? Interpréter.",
  "a": "1) C est continue sur [0 ; 1], C(0) = 0 et C(1) = 5 : d’après le TVI, C prend la valeur 4. 10t = 4t² + 4 ⇔ 2t² − 5t + 2 = 0 ⇔ t = 1/2 ou t = 2 : dans [0 ; 1], t = 0,5 h.\n2) C(t) ≈ 10/t → 0 : le médicament finit par être éliminé."},
]

SERIES["Chapitre V : Dérivées, variations et propriétés des fonctions dérivables"] = [
 {"k": "book", "src": "p. 105, ex. 1 (b, d)", "q": "Calculer le nombre dérivé en x₀ : b) f(x) = (2x − 3)/(x − 2), x₀ = −1/2 ; d) f(x) = √(2x + 5), x₀ = −1/2.",
  "a": "b) f′(x) = [2(x − 2) − (2x − 3)]/(x − 2)² = −1/(x − 2)² ; f′(−1/2) = −1/(25/4) = −4/25.\nd) f′(x) = 1/√(2x + 5) ; f′(−1/2) = 1/2."},
 {"k": "book", "src": "p. 105, ex. 2 (b, c)", "q": "Équation de la tangente au point d’abscisse x₀ : b) f(x) = (x³ + 1)/x, x₀ = 1/3 ; c) f(x) = (2 − 3x)/(x − 2), x₀ = 0.",
  "a": "b) f(1/3) = 28/9 ; f′(x) = (2x³ − 1)/x², f′(1/3) = −25/3 : y = −(25/3)x + 53/9.\nc) f(0) = −1 ; f′(x) = 4/(x − 2)², f′(0) = 1 : y = x − 1."},
 {"k": "book", "src": "p. 105, ex. 3 et 4", "q": "1) f(x) = x√x : dérivabilité en 0 et demi-tangente. 2) f(x) = x|x − 3| : f est-elle dérivable en 3 ?",
  "a": "1) (f(h) − f(0))/h = √h → 0 : dérivable à droite en 0, demi-tangente horizontale (y = 0).\n2) Nombre dérivé à droite 3, à gauche −3 : non dérivable en 3 (point anguleux)."},
 {"k": "book", "src": "p. 105, ex. 5", "q": "f(x) = x²/2 − 1 si x < 1 ; f(x) = (x − 2)/(x + 1) si x ≥ 1. Continuité et dérivabilité en 1.",
  "a": "Les deux expressions valent −1/2 en 1 : f est continue. Nombres dérivés : 1 à gauche, 3/4 à droite : f n’est pas dérivable en 1."},
 {"k": "book", "src": "p. 105, ex. 6 et 7", "q": "Dériver : a) (5x − 4)(1 − x/2) ; b) (x² + x)cos²x ; c) (3x − 7)/(2 − 5x).",
  "a": "a) f(x) = −(5/2)x² + 7x − 4 ⇒ f′(x) = −5x + 7.\nb) f′(x) = (2x + 1)cos²x − (x² + x) × 2 sin x cos x = (2x + 1)cos²x − (x² + x)sin 2x.\nc) f′(x) = [3(2 − 5x) + 5(3x − 7)]/(2 − 5x)² = −29/(2 − 5x)²."},
 {"k": "extra", "src": "", "q": "f(x) = x³ − 3x + 1. Étudier les variations de f et en déduire le nombre de solutions de f(x) = 0.",
  "a": "f′(x) = 3(x − 1)(x + 1) : f croissante sur ]−∞ ; −1], décroissante sur [−1 ; 1], croissante sur [1 ; +∞[. f(−1) = 3 > 0 et f(1) = −1 < 0, avec des limites −∞ et +∞ : l’équation a trois solutions (une sur chaque intervalle)."},
 {"k": "int", "src": "", "q": "Le bénéfice d’une coopérative qui produit x tonnes (0 ≤ x ≤ 10) est B(x) = −2x³ + 30x² − 96x (en milliers d’UM).\n1) Calculer B′(x) et étudier les variations de B.\n2) Quelle production donne le bénéfice maximal ? Quel est ce bénéfice ?",
  "a": "1) B′(x) = −6x² + 60x − 96 = −6(x − 2)(x − 8) : B décroît sur [0 ; 2], croît sur [2 ; 8], décroît sur [8 ; 10].\n2) B(0) = 0, B(8) = −1024 + 1920 − 768 = 128, B(10) = 40. Le maximum est 128 000 UM pour 8 tonnes."},
]

SERIES["Chapitre VI : Étude et représentation de fonctions"] = [
 {"k": "book", "src": "p. 128, ex. 2 c", "q": "Étudier et représenter f(x) = x − 2 − 2/(x + 3).",
  "a": "D = ℝ ∖ {−3}. f′(x) = 1 + 2/(x + 3)² > 0 : croissante sur ]−∞ ; −3[ et ]−3 ; +∞[. Limites : −∞ en −∞, +∞ en −3⁻, −∞ en −3⁺, +∞ en +∞. Asymptotes : x = −3 et la droite y = x − 2 (f(x) − (x − 2) = −2/(x + 3) → 0) ; la courbe est au-dessus de cette droite pour x < −3 et au-dessous pour x > −3."},
 {"k": "book", "src": "p. 128, ex. 3", "q": "Étudier f(x) = cos 2x et construire sa courbe.",
  "a": "f est paire et de période π : on l’étudie sur [0 ; π/2]. f′(x) = −2 sin 2x ≤ 0 : f décroît de f(0) = 1 à f(π/2) = −1, avec f(π/4) = 0. On complète par symétrie par rapport à (Oy) puis par translations de vecteur πi⃗."},
 {"k": "book", "src": "p. 128, ex. 4", "q": "Déterminer a, b, c pour que la courbe de y = (ax + b)/(x + c) ait le centre de symétrie Ω(−1 ; 2) et une tangente parallèle à y = −x au point d’abscisse 1.",
  "a": "Centre (−c ; a) : c = 1, a = 2. f′(x) = (2 − b)/(x + 1)² ; f′(1) = −1 ⇒ b = 6. f(x) = (2x + 6)/(x + 1)."},
 {"k": "book", "src": "p. 128, ex. 5", "q": "f(x) = x/2 − 1 + 2/x sur [1 ; +∞[. Limite en +∞, variations, position par rapport à Δ : y = x/2 − 1.",
  "a": "Limite +∞. f′(x) = (x² − 4)/(2x²) : décroissante sur [1 ; 2], croissante sur [2 ; +∞[ ; f(1) = 3/2, minimum f(2) = 1. f(x) − (x/2 − 1) = 2/x > 0 : courbe au-dessus de Δ, asymptote en +∞."},
 {"k": "book", "src": "p. 128, ex. 6", "q": "f(x) = (2x − 1)/(2x² − 2x + 5) sur [−3 ; 4[ (Correction : le manuel écrit x(2x − 1) au numérateur ; avec cette écriture A(1/2 ; 0) n’est pas centre de symétrie).\n1) Sens de variation de f. 2) Montrer que A(1/2 ; 0) est centre de symétrie de la courbe.",
  "a": "1) f′(x) = [2(2x² − 2x + 5) − (2x − 1)(4x − 2)]/D² = −4(x − 2)(x + 1)/D² : f décroît sur [−3 ; −1], croît sur [−1 ; 2], décroît sur [2 ; 4[. f(−1) = −1/3 ; f(2) = 1/3.\n2) Le dénominateur ne change pas quand on remplace x par 1 − x, et le numérateur change de signe : f(1 − x) = −f(x), donc f(1 − x) + f(x) = 0 = 2 × 0."},
 {"k": "extra", "src": "", "q": "f(x) = (x² + 1)/x. Montrer que f(x) = x + 1/x, en déduire les asymptotes et les variations sur ]0 ; +∞[.",
  "a": "Asymptotes : x = 0 et y = x. f′(x) = 1 − 1/x² : décroissante sur ]0 ; 1], croissante sur [1 ; +∞[ ; minimum f(1) = 2."},
 {"k": "int", "src": "", "q": "On lance une balle verticalement. Sa hauteur (en m) après t secondes est h(t) = −5t² + 20t + 1,5.\n1) Étudier les variations de h et donner la hauteur maximale.\n2) Au bout de combien de temps la balle touche-t-elle le sol ?",
  "a": "1) h′(t) = −10t + 20 : h croît sur [0 ; 2] et décroît ensuite ; hauteur maximale h(2) = 21,5 m.\n2) −5t² + 20t + 1,5 = 0 ⇔ t = (20 + √430)/10 ≈ 4,07 s."},
]

SERIES["Chapitre VII : Formules trigonométriques, équations et inéquations"] = [
 {"k": "book", "src": "p. 145, ex. 2", "q": "Démontrer que pour tout réel α : a) cos α + cos(α + 2π/3) + cos(α + 4π/3) = 0 ; b) sin α + sin(α + 2π/3) + sin(α + 4π/3) = 0 (Correction : le manuel écrit « −sin α » au début ; la somme vaudrait alors −2 sin α).",
  "a": "a) cos(α + 2π/3) + cos(α + 4π/3) = 2cos(α + π)cos(π/3) = −cos α : la somme est nulle.\nb) sin(α + 2π/3) + sin(α + 4π/3) = 2sin(α + π)cos(π/3) = −sin α : la somme est nulle."},
 {"k": "book", "src": "p. 145, ex. 3", "q": "Calculer en fonction de cos x et sin x : C = sin(π/2 − x) + cos(3π/2 − x) + cos(x − π/2) + cos(x − 3π/2) ; D = sin(π/2 + x) + 2sin(x + 3π/2) + sin(x + 5π/2).",
  "a": "C = cos x − sin x + sin x − sin x = cos x − sin x.\nD = cos x − 2cos x + cos x = 0."},
 {"k": "book", "src": "p. 145, ex. 4", "q": "Démontrer que pour tout réel x : sin x = sin(π/3 + x) − sin(π/3 − x) et cos x = cos(π/3 + x) + cos(π/3 − x).",
  "a": "sin(π/3 + x) − sin(π/3 − x) = 2cos(π/3)sin x = sin x. cos(π/3 + x) + cos(π/3 − x) = 2cos(π/3)cos x = cos x."},
 {"k": "book", "src": "p. 145, ex. 9", "q": "Démontrer que pour tous réels a, b, c : sin a sin(b − c) + sin b sin(c − a) + sin c sin(a − b) = 0.",
  "a": "En développant chaque sin(… − …) : sin a sin b cos c − sin a cos b sin c + sin b sin c cos a − sin b cos c sin a + sin c sin a cos b − sin c cos a sin b. Les termes s’annulent deux à deux : la somme est nulle."},
 {"k": "book", "src": "p. 145, ex. 11 et 12", "q": "1) Résoudre sin(3x + π/3) = sin(2π/3 − x).\n2) Réels x de [0 ; 2π[ puis de [−π ; π[ tels que cos x = 1/2.",
  "a": "1) 3x + π/3 = 2π/3 − x + 2kπ ⇒ x = π/12 + kπ/2 ; ou 3x + π/3 = π/3 + x + 2kπ ⇒ x = kπ.\n2) [0 ; 2π[ : π/3 et 5π/3. [−π ; π[ : −π/3 et π/3."},
 {"k": "book", "src": "p. 145, ex. 8", "q": "En remarquant que π/12 = π/3 − π/4, calculer cos(π/12), sin(π/12) et tan(π/12).",
  "a": "cos(π/12) = (√6 + √2)/4 ; sin(π/12) = (√6 − √2)/4 ; tan(π/12) = 2 − √3."},
 {"k": "extra", "src": "", "q": "Résoudre dans [0 ; 2π[ l’inéquation 2cos x − 1 ≥ 0.",
  "a": "cos x ≥ 1/2 ⇔ x ∈ [0 ; π/3] ∪ [5π/3 ; 2π[ (lecture sur le cercle trigonométrique)."},
 {"k": "int", "src": "", "q": "La tension du secteur est u(t) = 220√2 sin(100πt) (en volts, t en secondes).\n1) Quelle est la tension maximale ? À quel instant de [0 ; 0,01] est-elle atteinte ?\n2) À quels instants de [0 ; 0,01] la tension vaut-elle 220 V ?",
  "a": "1) 220√2 ≈ 311 V, pour sin(100πt) = 1 ⇔ t = 0,005 s.\n2) sin(100πt) = √2/2 ⇔ 100πt = π/4 ou 3π/4 ⇔ t = 0,0025 s ou t = 0,0075 s."},
]

SERIES["Chapitre VIII : Dénombrement"] = [
 {"k": "book", "src": "p. 158, ex. 1 et 2", "q": "1) Numéros de 6 chiffres : capacité du réseau ?\n2) Un livreur doit livrer 5 personnes A, B, C, D, E. Nombre de trajets si : a) l’ordre est arbitraire ; b) il livre A en premier ; c) il livre A avant B et C.",
  "a": "1) 10⁶ = 1 000 000.\n2) a) 5! = 120. b) 4! = 24. c) Parmi A, B, C, A est le premier dans un tiers des cas : 120/3 = 40."},
 {"k": "book", "src": "p. 158, ex. 3", "q": "Dans un jeu de dominos, chaque pièce porte deux symboles parmi : blanc, 1, 2, 3, 4, 5, 6 (les doubles existent). Combien de pièces compte le jeu ?",
  "a": "Paires de symboles différents : C(7 ; 2) = 21 ; doubles : 7. Total 28 pièces."},
 {"k": "book", "src": "p. 158, ex. 4", "q": "Sondage auprès de 100 clients sur trois produits A, B, C : 20 aiment les trois ; 25 aiment B et C ; 35 aiment A et C ; 30 aiment A et B ; 40 n’aiment pas B, 45 n’aiment pas C et 45 n’aiment pas A.\nNombre de clients : a) satisfaits d’au moins un produit ; b) satisfaits de deux produits exactement ; c) n’appréciant aucun produit.",
  "a": "Diagramme : les trois 20 ; A et B seulement 10 ; B et C seulement 5 ; A et C seulement 15 ; A seul 55 − 45 = 10 ; B seul 60 − 35 = 25 ; C seul 55 − 40 = 15.\na) 20 + 10 + 5 + 15 + 10 + 25 + 15 = 100. b) 10 + 5 + 15 = 30. c) 0."},
 {"k": "book", "src": "p. 158, ex. 5", "q": "Une urne contient 4 boules numérotées 1 à 4 ; on en tire trois successivement sans remise. 1) Nombre de tirages ? 2) Valeurs possibles de la somme s et nombre de tirages pour chacune.",
  "a": "1) 4 × 3 × 2 = 24.\n2) Ensembles {1 ; 2 ; 3}, {1 ; 2 ; 4}, {1 ; 3 ; 4}, {2 ; 3 ; 4} : s = 6, 7, 8 ou 9, chacune obtenue par 3! = 6 tirages."},
 {"k": "book", "src": "p. 158, ex. 6 et 7", "q": "Un automobiliste traverse 4 carrefours à feux (rouge R, orange O ou vert V). Un « trajet » est une suite de 4 lettres. a) Nombre de trajets ? b) Il s’arrête si le feu est rouge ou orange : combien de trajets avec au moins un arrêt ? c) Combien de trajets où les deux premiers feux sont rouges ?",
  "a": "a) 3⁴ = 81. b) Seul VVVV ne comporte aucun arrêt : 81 − 1 = 80. c) 3 × 3 = 9."},
 {"k": "extra", "src": "", "q": "Développer (a + b)⁵ à l’aide du triangle de Pascal.",
  "a": "Coefficients 1, 5, 10, 10, 5, 1 : (a + b)⁵ = a⁵ + 5a⁴b + 10a³b² + 10a²b³ + 5ab⁴ + b⁵."},
 {"k": "int", "src": "", "q": "Un QCM comporte 10 questions, chacune avec 4 réponses dont une seule est juste.\n1) De combien de façons peut-on remplir la grille ?\n2) Combien de grilles ont exactement 7 bonnes réponses ?",
  "a": "1) 4¹⁰ = 1 048 576.\n2) On choisit les 7 questions justes (C(10 ; 7) = 120) et une mauvaise réponse parmi 3 pour chacune des 3 autres : 120 × 27 = 3240."},
]

SERIES["Chapitre IX : Probabilités"] = [
 {"k": "book", "src": "p. 166, ex. 1", "q": "Dans un jeu de 52 cartes, on tire successivement sans remise 4 cartes.\n1) Nombre de cas possibles. 2) Nombre de cas : a) même couleur (rouge ou noire) ; b) un roi exactement ; c) même hauteur ; d) au moins une dame ; e) au plus un valet. 3) Probabilités.",
  "a": "1) 52 × 51 × 50 × 49 = 6 497 400.\n2) a) 2 × 26 × 25 × 24 × 23 = 717 600. b) 4 positions × 4 rois × 48 × 47 × 46 = 1 660 416. c) 13 × 4! = 312. d) 6 497 400 − 48 × 47 × 46 × 45 = 1 827 480. e) 4 669 920 + 1 660 416 = 6 330 336.\n3) a) ≈ 0,110 ; b) ≈ 0,256 ; c) ≈ 0,000 05 ; d) ≈ 0,281 ; e) ≈ 0,974."},
 {"k": "book", "src": "p. 166, ex. 2", "q": "On lance deux dés équilibrés. Probabilité d’un double ?",
  "a": "6 doubles sur 36 issues : 1/6."},
 {"k": "book", "src": "p. 166, ex. 3", "q": "Classe de 20 élèves (8 filles, 12 garçons) ; on forme une équipe de 5. Nombre de cas et probabilité : a) même sexe ; b) exactement un garçon ; c) exactement deux filles ; d) au moins un garçon ; e) l’équipe contient Ahmed et Fatma.",
  "a": "C(20 ; 5) = 15 504.\na) C(8 ; 5) + C(12 ; 5) = 848 (p ≈ 0,055). b) 12 × C(8 ; 4) = 840 (≈ 0,054). c) C(8 ; 2) × C(12 ; 3) = 6160 (≈ 0,397). d) 15 504 − 56 = 15 448 (≈ 0,996). e) C(18 ; 3) = 816 (≈ 0,053)."},
 {"k": "book", "src": "p. 166, ex. 4", "q": "Une urne contient 7 jetons numérotés 1 à 7 ; on tire successivement sans remise 3 jetons. Nombre de tirages ; probabilité que les jetons soient tous pairs, tous impairs.",
  "a": "7 × 6 × 5 = 210. Tous pairs (2, 4, 6) : 3 × 2 × 1 = 6, p = 1/35. Tous impairs (1, 3, 5, 7) : 4 × 3 × 2 = 24, p = 4/35."},
 {"k": "book", "src": "p. 166, ex. 5 et 6", "q": "1) 10 personnes s’installent sur 10 chaises : nombre de dispositions ?\n2) Classe de 29 élèves (7 filles) : commission de 3 membres. a) Avec trois fonctions différentes ; b) sans fonction. c) Dans le cas b), combien de commissions ont exactement deux garçons ?",
  "a": "1) 10! = 3 628 800.\n2) a) A(29 ; 3) = 21 924. b) C(29 ; 3) = 3654. c) C(22 ; 2) × 7 = 231 × 7 = 1617."},
 {"k": "extra", "src": "", "q": "A et B sont deux événements avec p(A) = 0,5, p(B) = 0,4 et p(A ∩ B) = 0,2. Calculer p(A ∪ B) et p_B(A). A et B sont-ils indépendants ?",
  "a": "p(A ∪ B) = 0,5 + 0,4 − 0,2 = 0,7. p_B(A) = 0,2/0,4 = 0,5 = p(A) : A et B sont indépendants."},
 {"k": "int", "src": "", "q": "Une maladie touche 2 % d’une population. Un test est positif chez 95 % des malades et chez 3 % des personnes saines.\n1) Quelle est la probabilité qu’un test soit positif ?\n2) Une personne a un test positif : quelle est la probabilité qu’elle soit malade ? Commenter.",
  "a": "1) p(T) = 0,02 × 0,95 + 0,98 × 0,03 = 0,019 + 0,0294 = 0,0484.\n2) p_T(M) = 0,019/0,0484 ≈ 0,39 : moins de 4 chances sur 10 ; un test positif doit être confirmé par un autre examen."},
]

SERIES["Chapitre X : Statistique — échantillonnage"] = [
 {"k": "book", "src": "p. 171, méthode", "q": "Avant les élections, un candidat A commande un sondage auprès de 250 personnes : 138 déclarent voter pour lui. 1) Peut-il espérer être élu ? 2) Un second sondage auprès de 1000 personnes donne 538 voix pour lui. Conclusion ?",
  "a": "1) f = 0,552 ; intervalle de confiance [f − 1/√250 ; f + 1/√250] ≈ [0,49 ; 0,62] : il contient des valeurs inférieures à 0,5, l’élection n’est pas assurée.\n2) f = 0,538 ; [0,538 − 1/√1000 ; 0,538 + 1/√1000] ≈ [0,51 ; 0,57] : toutes les valeurs dépassent 0,5, il peut espérer être élu."},
 {"k": "book", "src": "p. 171", "q": "Une urne contient une proportion p = 0,5 de billes noires. Donner l’intervalle de fluctuation au seuil de 95 % pour des échantillons de taille n = 100.",
  "a": "[0,5 − 1/√100 ; 0,5 + 1/√100] = [0,4 ; 0,6]."},
 {"k": "extra", "src": "", "q": "Dans une région, 30 % des foyers ont une connexion internet. Sur 400 foyers interrogés dans une ville, 148 sont connectés. La ville est-elle conforme à la région ?",
  "a": "I = [0,3 − 0,05 ; 0,3 + 0,05] = [0,25 ; 0,35] ; f = 148/400 = 0,37 ∉ I : au risque de 5 %, la ville n’est pas conforme (plus connectée)."},
 {"k": "extra", "src": "", "q": "Sur 400 lycéens interrogés, 248 possèdent un smartphone. Donner un intervalle de confiance au niveau 0,95 de la proportion de lycéens qui en possèdent un.",
  "a": "f = 0,62 ; [0,62 − 1/√400 ; 0,62 + 1/√400] = [0,57 ; 0,67]."},
 {"k": "extra", "src": "", "q": "Quelle taille d’échantillon faut-il pour que l’intervalle de confiance ait une amplitude inférieure ou égale à 0,04 ?",
  "a": "Amplitude 2/√n ≤ 0,04 ⇔ √n ≥ 50 ⇔ n ≥ 2500."},
 {"k": "int", "src": "", "q": "Un fabricant affirme que 80 % de ses ampoules durent plus de 1000 heures.\n1) Sur 100 ampoules testées, 71 durent plus de 1000 h. Peut-on rejeter l’affirmation ?\n2) Sur 400 ampoules, 284 durent plus de 1000 h (même fréquence). Et maintenant ?",
  "a": "1) I = [0,8 − 0,1 ; 0,8 + 0,1] = [0,7 ; 0,9] ; f = 0,71 ∈ I : on ne peut pas rejeter.\n2) I = [0,75 ; 0,85] ; f = 0,71 ∉ I : on rejette l’affirmation au risque de 5 %. Un échantillon plus grand donne une décision plus précise."},
]



# extras-mats-v2 : 4 exercices supplémentaires par série (mêmes thèmes, solutions vérifiées par calcul)
def _add(t, items):
    L = SERIES[t]
    i = max(k for k, e in enumerate(L) if e['k'] != 'int') + 1
    L[i:i] = [{'k': 'extra', 'src': '', 'q': e['q'], 'a': e['a']} for e in items]


_add('Chapitre I : Fractions rationnelles et éléments simples', [
 {
  "q": "P(x) = x³ − 2x² − 5x + 6.\n1) Vérifier que 1 est racine de P.\n2) Factoriser P(x) en produit de facteurs du premier degré.\n3) Résoudre l’inéquation P(x) > 0.",
  "a": "1) P(1) = 1 − 2 − 5 + 6 = 0.\n2) Hörner avec 1 : P(x) = (x − 1)(x² − x − 6) = (x − 1)(x − 3)(x + 2).\n3) Tableau de signes : P(x) > 0 ⇔ x ∈ ]−2 ; 1[ ∪ ]3 ; +∞[."
 },
 {
  "q": "Effectuer la division euclidienne de A(x) = 2x³ − 3x² + 4x − 1 par B(x) = x² − x + 1.",
  "a": "2x³ − 3x² + 4x − 1 = (x² − x + 1)(2x) − x² + 2x − 1 ; puis −x² + 2x − 1 = (x² − x + 1)(−1) + x.\nQuotient Q(x) = 2x − 1 ; reste R(x) = x (deg R = 1 < 2).\nVérification : (x² − x + 1)(2x − 1) + x = 2x³ − 3x² + 3x − 1 + x."
 },
 {
  "q": "Décomposer en éléments simples F(x) = (3x − 1)/((x − 1)(x + 1)²), sous la forme a/(x − 1) + b/(x + 1) + c/(x + 1)².",
  "a": "3x − 1 = a(x + 1)² + b(x − 1)(x + 1) + c(x − 1).\nx = 1 : 2 = 4a ⇒ a = 1/2. x = −1 : −4 = −2c ⇒ c = 2. Coefficient de x² : 0 = a + b ⇒ b = −1/2.\nF(x) = (1/2)/(x − 1) − (1/2)/(x + 1) + 2/(x + 1)²."
 },
 {
  "q": "F(x) = (x³ + 2x² − x + 1)/(x² − 1).\n1) Déterminer la partie entière E(x) de F (division euclidienne).\n2) Décomposer la partie restante en éléments simples.",
  "a": "1) x³ + 2x² − x + 1 = (x² − 1)(x + 2) + 3 : E(x) = x + 2 et F(x) = x + 2 + 3/(x² − 1).\n2) 3/((x − 1)(x + 1)) = α/(x − 1) + β/(x + 1) : α = 3/2 (x = 1), β = −3/2 (x = −1).\nF(x) = x + 2 + (3/2)/(x − 1) − (3/2)/(x + 1)."
 }
])
_add('Chapitre II : Exercices (équations, systèmes, matrices)', [
 {
  "q": "Résoudre par la méthode de Gauss : x + 2y + z = 8 ; 2x − y + z = 3 ; x + y − z = 0.",
  "a": "L₂ ← L₂ − 2L₁ : −5y − z = −13 ; L₃ ← L₃ − L₁ : −y − 2z = −8.\nDe la dernière : y = 8 − 2z ; alors −5(8 − 2z) − z = −13 ⇔ 9z = 27 ⇔ z = 3 ; y = 2 ; x = 8 − 4 − 3 = 1.\nS = {(1 ; 2 ; 3)}."
 },
 {
  "q": "A = (2 1 ; 5 3) (matrice 2 × 2).\n1) Calculer det A et A⁻¹.\n2) En déduire la solution du système 2x + y = 4 ; 5x + 3y = 9.",
  "a": "1) det A = 2 × 3 − 1 × 5 = 1 ≠ 0. A⁻¹ = (1/1)(3 −1 ; −5 2) = (3 −1 ; −5 2).\n2) X = A⁻¹B : x = 3 × 4 − 1 × 9 = 3 ; y = −5 × 4 + 2 × 9 = −2. S = {(3 ; −2)}."
 },
 {
  "q": "Calculer le déterminant de M = (2 1 0 ; 1 3 −1 ; 0 2 1) par développement suivant la première ligne. Le système MX = B a-t-il une solution unique ?",
  "a": "det M = 2 × |3 −1 ; 2 1| − 1 × |1 −1 ; 0 1| + 0 = 2 × (3 + 2) − 1 × (1 − 0) = 10 − 1 = 9.\ndet M ≠ 0 : pour tout second membre B, le système a une solution unique (Cramer)."
 },
 {
  "q": "Un client achète 7 sacs de céréales : des sacs de type A à 200 UM et des sacs de type B à 300 UM. Il paie 1700 UM.\n1) Écrire un système de deux équations.\n2) Combien a-t-il acheté de sacs de chaque type ?",
  "a": "1) a + b = 7 ; 200a + 300b = 1700.\n2) a = 7 − b ⇒ 1400 − 200b + 300b = 1700 ⇒ 100b = 300 ⇒ b = 3, a = 4. Il achète 4 sacs A et 3 sacs B."
 }
])
_add('Chapitre III : Limites de suites, récurrence et suites adjacentes', [
 {
  "q": "u₀ = 1 et uₙ₊₁ = (2/3)uₙ + 1. On pose vₙ = uₙ − 3.\n1) Montrer que (vₙ) est géométrique.\n2) Exprimer uₙ en fonction de n, puis donner lim uₙ.",
  "a": "1) vₙ₊₁ = (2/3)uₙ + 1 − 3 = (2/3)(uₙ − 3) = (2/3)vₙ : raison 2/3, v₀ = −2.\n2) vₙ = −2(2/3)ⁿ ; uₙ = 3 − 2(2/3)ⁿ. Comme 0 < 2/3 < 1, lim uₙ = 3."
 },
 {
  "q": "Calculer les limites : a) uₙ = √(n² + n) − n ; b) vₙ = (3ⁿ − 2ⁿ)/(3ⁿ + 2ⁿ).",
  "a": "a) uₙ = n/(√(n² + n) + n) = 1/(√(1 + 1/n) + 1) → 1/2.\nb) On divise par 3ⁿ : vₙ = (1 − (2/3)ⁿ)/(1 + (2/3)ⁿ) → 1 car (2/3)ⁿ → 0."
 },
 {
  "q": "Démontrer par récurrence que pour tout n ≥ 1 : 1² + 2² + … + n² = n(n + 1)(2n + 1)/6.",
  "a": "Initialisation : n = 1 : 1 = 1 × 2 × 3/6.\nHérédité : si la formule est vraie au rang n, alors 1² + … + n² + (n + 1)² = n(n + 1)(2n + 1)/6 + (n + 1)² = (n + 1)[n(2n + 1) + 6(n + 1)]/6 = (n + 1)(2n² + 7n + 6)/6 = (n + 1)(n + 2)(2n + 3)/6, c’est la formule au rang n + 1.\nConclusion : vraie pour tout n ≥ 1."
 },
 {
  "q": "u₀ = 0 et uₙ₊₁ = √(uₙ + 6).\n1) Montrer par récurrence que 0 ≤ uₙ ≤ 3.\n2) Montrer que (uₙ) est croissante.\n3) En déduire qu’elle converge et calculer sa limite.",
  "a": "1) u₀ = 0 ∈ [0 ; 3]. Si 0 ≤ uₙ ≤ 3, alors 6 ≤ uₙ + 6 ≤ 9 et √6 ≤ uₙ₊₁ ≤ 3.\n2) uₙ₊₁ − uₙ = (uₙ + 6 − uₙ²)/(√(uₙ + 6) + uₙ) = (3 − uₙ)(uₙ + 2)/(…) ≥ 0.\n3) Croissante et majorée par 3 : elle converge vers l avec l = √(l + 6), l ≥ 0 ⇔ l² − l − 6 = 0 ⇔ l = 3 (−2 exclu)."
 }
])
_add('Chapitre IV : Continuité et théorème des valeurs intermédiaires', [
 {
  "q": "Montrer que l’équation x³ + x − 3 = 0 a une solution unique α dans ℝ, puis donner un encadrement de α d’amplitude 0,1.",
  "a": "f(x) = x³ + x − 3 : f′(x) = 3x² + 1 > 0, f est continue et strictement croissante sur ℝ ; lim (−∞) f = −∞ et lim (+∞) f = +∞ : f réalise une bijection de ℝ sur ℝ, l’équation a une unique solution α.\nf(1,2) = 1,728 + 1,2 − 3 = −0,072 < 0 ; f(1,3) = 2,197 + 1,3 − 3 = 0,497 > 0 : 1,2 < α < 1,3."
 },
 {
  "q": "Calculer : a) lim (x → 3) (x² − 9)/(x − 3) ; b) lim (x → 2) (x − √(x + 2))/(x − 2) ; c) lim (x → 0) (1 − cos x)/x².",
  "a": "a) (x − 3)(x + 3)/(x − 3) = x + 3 → 6.\nb) Conjuguée : (x² − x − 2)/((x − 2)(x + √(x + 2))) = (x + 1)/(x + √(x + 2)) → 3/4.\nc) 1 − cos x = 2sin²(x/2) : (1 − cos x)/x² = (1/2)(sin(x/2)/(x/2))² → 1/2."
 },
 {
  "q": "f(x) = (x² − 1)/(x − 1) si x ≠ 1 et f(1) = m.\n1) Pour quelle valeur de m la fonction f est-elle continue en 1 ?\n2) g(x) = |x|/x pour x ≠ 0 : g admet-elle un prolongement par continuité en 0 ?",
  "a": "1) Pour x ≠ 1, f(x) = x + 1 → 2 quand x → 1. f est continue en 1 ⇔ m = 2.\n2) g(x) = 1 pour x > 0 et −1 pour x < 0 : les limites à droite et à gauche sont différentes, g n’a pas de prolongement par continuité en 0."
 },
 {
  "q": "Calculer lim (x → +∞) x sin(1/x) et lim (x → +∞) (2x + sin x)/x (on utilisera un encadrement pour la seconde).",
  "a": "1) On pose X = 1/x → 0⁺ : x sin(1/x) = sin X / X → 1.\n2) −1 ≤ sin x ≤ 1 donc (2x − 1)/x ≤ (2x + sin x)/x ≤ (2x + 1)/x pour x > 0 ; les deux bornes tendent vers 2 : la limite est 2 (gendarmes)."
 }
])
_add('Chapitre V : Dérivées, variations et propriétés des fonctions dérivables', [
 {
  "q": "f(x) = (x² + 3)/(x − 1).\n1) Calculer f′(x).\n2) Dresser le tableau de variations de f.",
  "a": "1) f′(x) = (2x(x − 1) − (x² + 3))/(x − 1)² = (x² − 2x − 3)/(x − 1)² = (x − 3)(x + 1)/(x − 1)².\n2) f croissante sur ]−∞ ; −1], décroissante sur [−1 ; 1[ et ]1 ; 3], croissante sur [3 ; +∞[. Maximum local f(−1) = −2 ; minimum local f(3) = 6."
 },
 {
  "q": "Calculer la dérivée de : a) f(x) = √(x² + 1) ; b) g(x) = sin(2x)cos x ; c) h(x) = (3x − 1)⁵.",
  "a": "a) f′(x) = 2x/(2√(x² + 1)) = x/√(x² + 1).\nb) g′(x) = 2cos(2x)cos x − sin(2x)sin x.\nc) h′(x) = 5 × 3(3x − 1)⁴ = 15(3x − 1)⁴."
 },
 {
  "q": "f(x) = x⁴ − 4x³.\n1) Étudier les variations de f.\n2) Montrer que pour tout réel x, x⁴ − 4x³ ≥ −27.",
  "a": "1) f′(x) = 4x³ − 12x² = 4x²(x − 3) : f′ ≤ 0 sur ]−∞ ; 3] (nulle en 0 sans changer de signe), f′ ≥ 0 sur [3 ; +∞[. f décroissante puis croissante ; minimum f(3) = 81 − 108 = −27.\n2) −27 est le minimum de f sur ℝ : x⁴ − 4x³ ≥ −27."
 },
 {
  "q": "On découpe aux quatre coins d’une plaque carrée de 20 cm de côté des carrés de côté x, puis on plie pour obtenir une boîte sans couvercle.\n1) Montrer que le volume est V(x) = x(20 − 2x)² avec 0 < x < 10.\n2) Pour quelle valeur de x le volume est-il maximal ?",
  "a": "1) La base est un carré de côté 20 − 2x et la hauteur est x : V(x) = x(20 − 2x)².\n2) V′(x) = (20 − 2x)² − 4x(20 − 2x) = (20 − 2x)(20 − 6x). Sur ]0 ; 10[, V′ > 0 pour x < 10/3 et V′ < 0 après. Le volume est maximal pour x = 10/3 cm : V = (10/3)(40/3)² = 16000/27 ≈ 592,6 cm³."
 }
])
_add('Chapitre VI : Étude et représentation de fonctions', [
 {
  "q": "f(x) = (2x − 1)/(x + 1).\n1) Écrire f(x) = a + b/(x + 1).\n2) Donner les asymptotes et le centre de symétrie de la courbe.\n3) Étudier les variations de f.",
  "a": "1) 2x − 1 = 2(x + 1) − 3 : f(x) = 2 − 3/(x + 1).\n2) Asymptote verticale x = −1 ; asymptote horizontale y = 2 ; centre de symétrie Ω(−1 ; 2) (intersection des asymptotes d’une homographique).\n3) f′(x) = 3/(x + 1)² > 0 : f est croissante sur ]−∞ ; −1[ et sur ]−1 ; +∞[."
 },
 {
  "q": "f(x) = x³ − 3x².\n1) Étudier les variations de f.\n2) Montrer que le point I(1 ; −2) est centre de symétrie de la courbe.",
  "a": "1) f′(x) = 3x² − 6x = 3x(x − 2) : croissante sur ]−∞ ; 0], décroissante sur [0 ; 2], croissante sur [2 ; +∞[. Maximum f(0) = 0, minimum f(2) = −4.\n2) f(2 − x) + f(x) = (2 − x)³ − 3(2 − x)² + x³ − 3x² = (8 − 12x + 6x² − x³) − (12 − 12x + 3x²) + x³ − 3x² = −4 = 2 × (−2). Donc I(1 ; −2) est centre de symétrie."
 },
 {
  "q": "f(x) = x + 1 + 1/(x − 1).\n1) Montrer que la droite Δ : y = x + 1 est asymptote et préciser la position de la courbe par rapport à Δ.\n2) Étudier les variations de f.",
  "a": "1) f(x) − (x + 1) = 1/(x − 1) → 0 en ±∞ : Δ asymptote oblique. Courbe au-dessus de Δ pour x > 1, au-dessous pour x < 1. Asymptote verticale x = 1.\n2) f′(x) = 1 − 1/(x − 1)² = x(x − 2)/(x − 1)² : croissante sur ]−∞ ; 0], décroissante sur [0 ; 1[ et ]1 ; 2], croissante sur [2 ; +∞[. Maximum local f(0) = 0, minimum local f(2) = 4."
 },
 {
  "q": "f(x) = sin x + cos x.\n1) Montrer que f(x) = √2 sin(x + π/4).\n2) En déduire la période, le maximum et le minimum de f.",
  "a": "1) √2 sin(x + π/4) = √2(sin x cos(π/4) + cos x sin(π/4)) = √2 × (√2/2)(sin x + cos x) = sin x + cos x.\n2) Période 2π. Maximum √2 (pour x = π/4 + 2kπ), minimum −√2 (pour x = 5π/4 + 2kπ)."
 }
])
_add('Chapitre VII : Formules trigonométriques, équations et inéquations', [
 {
  "q": "En utilisant cos 2a = 2cos²a − 1, calculer la valeur exacte de cos(π/8) et de sin(π/8).",
  "a": "cos(π/4) = 2cos²(π/8) − 1 ⇒ cos²(π/8) = (1 + √2/2)/2 = (2 + √2)/4. Comme cos(π/8) > 0 : cos(π/8) = √(2 + √2)/2.\nDe même sin²(π/8) = (1 − cos(π/4))/2 = (2 − √2)/4 et sin(π/8) = √(2 − √2)/2."
 },
 {
  "q": "Résoudre dans [0 ; 2π[ : 2cos²x − 3cos x + 1 = 0.",
  "a": "On pose X = cos x : 2X² − 3X + 1 = 0 ⇔ X = 1 ou X = 1/2.\ncos x = 1 ⇔ x = 0 ; cos x = 1/2 ⇔ x = π/3 ou x = 5π/3.\nS = {0 ; π/3 ; 5π/3}."
 },
 {
  "q": "1) Montrer que √3 cos x − sin x = 2cos(x + π/6).\n2) Résoudre dans ℝ : √3 cos x − sin x = √2.",
  "a": "1) 2cos(x + π/6) = 2(cos x × √3/2 − sin x × 1/2) = √3 cos x − sin x.\n2) cos(x + π/6) = √2/2 = cos(π/4) ⇔ x + π/6 = π/4 + 2kπ ou x + π/6 = −π/4 + 2kπ ⇔ x = π/12 + 2kπ ou x = −5π/12 + 2kπ (k ∈ ℤ)."
 },
 {
  "q": "1) Montrer que sin 3x = 3sin x − 4sin³x (écrire 3x = 2x + x).\n2) En déduire la résolution de sin 3x = 2 sin x dans [0 ; π].",
  "a": "1) sin 3x = sin 2x cos x + cos 2x sin x = 2sin x cos²x + (1 − 2sin²x)sin x = 2sin x(1 − sin²x) + sin x − 2sin³x = 3sin x − 4sin³x.\n2) 3sin x − 4sin³x = 2sin x ⇔ sin x(1 − 4sin²x) = 0 ⇔ sin x = 0 ou sin x = ±1/2. Dans [0 ; π] (où sin x ≥ 0) : x = 0, π, π/6, 5π/6. S = {0 ; π/6 ; 5π/6 ; π}."
 }
])
_add('Chapitre VIII : Dénombrement', [
 {
  "q": "Un comité de 3 personnes est choisi parmi 6 hommes et 4 femmes.\n1) Combien de comités possibles ?\n2) Combien comportent exactement une femme ?\n3) Combien comportent au moins une femme ?",
  "a": "1) C₁₀³ = 120.\n2) C₄¹ × C₆² = 4 × 15 = 60.\n3) Contraire « aucune femme » : C₆³ = 20 ; donc 120 − 20 = 100."
 },
 {
  "q": "Des plaques d’immatriculation comportent 2 lettres (parmi 26) suivies de 3 chiffres.\n1) Combien de plaques possibles ?\n2) Combien si les lettres sont distinctes et les chiffres aussi ?",
  "a": "1) 26² × 10³ = 676 × 1000 = 676 000 (2-liste et 3-liste).\n2) A₂₆² × A₁₀³ = 650 × 720 = 468 000."
 },
 {
  "q": "On lance une pièce 8 fois et on note la suite des résultats (P ou F).\n1) Combien de suites possibles ?\n2) Combien de suites comportent exactement 3 « Pile » ?\n3) Combien comportent au plus un « Pile » ?",
  "a": "1) 2⁸ = 256.\n2) On choisit la place des 3 « Pile » : C₈³ = 56.\n3) C₈⁰ + C₈¹ = 1 + 8 = 9."
 },
 {
  "q": "Développer (2x − 1)⁴ à l’aide de la formule du binôme.",
  "a": "(2x − 1)⁴ = Σ C₄ᵏ(2x)ᵏ(−1)⁴⁻ᵏ = (2x)⁴ − 4(2x)³ + 6(2x)² − 4(2x) + 1 = 16x⁴ − 32x³ + 24x² − 8x + 1."
 }
])
_add('Chapitre IX : Probabilités', [
 {
  "q": "Une urne contient 5 boules rouges et 4 vertes. On tire simultanément 2 boules.\n1) Probabilité d’obtenir 2 boules rouges ; 2 boules vertes.\n2) Probabilité d’obtenir deux boules de couleurs différentes.",
  "a": "card Ω = C₉² = 36.\n1) P(RR) = C₅²/36 = 10/36 = 5/18 ; P(VV) = C₄²/36 = 6/36 = 1/6.\n2) P = C₅¹ × C₄¹/36 = 20/36 = 5/9 (on vérifie 10 + 6 + 20 = 36)."
 },
 {
  "q": "Une roue de loterie est partagée en 4 secteurs égaux : un secteur fait gagner 4 UM, deux secteurs font gagner 1 UM et le dernier fait perdre 2 UM. On fait tourner la roue ; X est le gain.\n1) Donner la loi de X.\n2) Calculer E(X) et V(X).",
  "a": "1) X prend les valeurs −2 ; 1 ; 4 avec P(X = −2) = 1/4, P(X = 1) = 1/2, P(X = 4) = 1/4 (somme 1).\n2) E(X) = −2/4 + 1/2 + 4/4 = 1. E(X²) = 4/4 + 1/2 + 16/4 = 11/2 ; V(X) = 11/2 − 1 = 9/2, σ = 3/√2 ≈ 2,12."
 },
 {
  "q": "Une usine a deux machines : M₁ fabrique 60 % des pièces (dont 5 % défectueuses), M₂ fabrique 40 % (dont 10 % défectueuses). On prend une pièce au hasard.\n1) Construire l’arbre pondéré.\n2) Calculer la probabilité que la pièce soit défectueuse.\n3) La pièce est défectueuse : probabilité qu’elle vienne de M₂ ?",
  "a": "1) Branches : M₁ (0,6) puis D (0,05) / D̄ (0,95) ; M₂ (0,4) puis D (0,1) / D̄ (0,9).\n2) P(D) = 0,6 × 0,05 + 0,4 × 0,1 = 0,03 + 0,04 = 0,07.\n3) P_D(M₂) = 0,04/0,07 = 4/7 ≈ 0,571."
 },
 {
  "q": "On lance un dé équilibré 4 fois de suite. Probabilité d’obtenir au moins un 6 ?",
  "a": "Événement contraire : aucun 6 lors des 4 lancers (indépendants) : (5/6)⁴ = 625/1296.\nP(au moins un 6) = 1 − 625/1296 = 671/1296 ≈ 0,518."
 }
])
_add('Chapitre X : Statistique — échantillonnage', [
 {
  "q": "Dans une ville, 25 % des habitants ont plus de 60 ans. Dans un quartier, on interroge 300 habitants : 63 ont plus de 60 ans.\n1) Calculer la fréquence observée.\n2) Le quartier est-il représentatif de la ville (seuil 95 %) ?",
  "a": "1) f = 63/300 = 0,21.\n2) n = 300 ≥ 25 et 0,2 ≤ p = 0,25 ≤ 0,8 : I = [0,25 − 1/√300 ; 0,25 + 1/√300] ≈ [0,192 ; 0,308]. f = 0,21 ∈ I : on ne rejette pas l’hypothèse, le quartier peut être considéré comme représentatif."
 },
 {
  "q": "Un sondage auprès de 2500 personnes donne 52 % d’opinions favorables. Donner un intervalle de confiance au niveau 95 % de la proportion p. Peut-on affirmer que la majorité est favorable ?",
  "a": "1/√2500 = 1/50 = 0,02 : I = [0,52 − 0,02 ; 0,52 + 0,02] = [0,50 ; 0,54].\nToutes les valeurs de l’intervalle sont ≥ 0,50 ; la borne inférieure vaut exactement 0,50 : on ne peut pas affirmer avec certitude (au niveau 95 %) que p > 0,5, mais c’est très probable."
 },
 {
  "q": "Sur 400 élèves interrogés, 232 pratiquent un sport. Donner un intervalle de confiance au niveau 0,95 de la proportion des élèves sportifs.",
  "a": "f = 232/400 = 0,58 ; n = 400, 1/√400 = 0,05.\nI = [0,58 − 0,05 ; 0,58 + 0,05] = [0,53 ; 0,63]."
 },
 {
  "q": "On veut estimer une proportion avec un intervalle de confiance d’amplitude au plus 0,08 (au niveau 95 %). Quelle taille d’échantillon minimale faut-il ?",
  "a": "Amplitude de [f − 1/√n ; f + 1/√n] : 2/√n ≤ 0,08 ⇔ √n ≥ 25 ⇔ n ≥ 625. Il faut au moins 625 personnes."
 }
])
