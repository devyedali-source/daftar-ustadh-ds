# سبورة كاملة لكل درس من كتاب الرياضيات 6C: الدرس كاملًا + تطبيقات بحلولها
BOARDS = {}

BOARDS["Chapitre 1 : Polynômes — degré, égalité, division, racines"] = [
 {"h": "Situation de départ", "lines": ["Sachant que 1 est racine de P(x) = x³ − 6x² + 11x − 6, comment trouver les autres racines ? On factorise P grâce à la division."]},
 {"h": "I. Définitions", "lines": [
  "Polynôme : P(x) = aₙxⁿ + … + a₁x + a₀ (aᵢ réels) ; si aₙ ≠ 0, son degré est n.",
  "Polynôme nul : tous les coefficients sont nuls (pas de degré).",
  "Égalité : deux polynômes sont égaux si et seulement s’ils ont les mêmes coefficients (identification).",
  "deg(P × Q) = deg P + deg Q ; deg(P + Q) ≤ max(deg P, deg Q)."]},
 {"h": "II. Division euclidienne", "lines": [
  "Pour A et B (B ≠ 0), il existe un unique couple (Q ; R) tel que A = B × Q + R avec deg R < deg B (ou R = 0).",
  "On pose la division comme pour les nombres (division suivant les puissances décroissantes).",
  "Schéma de Horner pour diviser par (x − a)."]},
 {"h": "III. Racines et factorisation", "lines": [
  "a est racine de P si P(a) = 0.",
  "a est racine de P ⇔ P(x) est divisible par (x − a) : P(x) = (x − a)Q(x) avec deg Q = deg P − 1.",
  "Un polynôme de degré n a au plus n racines.",
  "Trinôme ax² + bx + c : Δ = b² − 4ac ; si Δ ≥ 0 : ax² + bx + c = a(x − x₁)(x − x₂)."]},
 {"h": "À retenir", "lines": [
  "A = BQ + R, deg R < deg B.",
  "P(a) = 0 ⇔ (x − a) divise P."]},
 {"h": "Application 1", "lines": [
  "Factoriser P(x) = x³ − 6x² + 11x − 6 sachant que P(1) = 0.",
  "Solution : P(x) = (x − 1)(x² − 5x + 6) = (x − 1)(x − 2)(x − 3) : racines 1, 2, 3."]},
 {"h": "Application 2", "lines": [
  "Effectuer la division euclidienne de A(x) = 2x³ + 3x² − x + 5 par B(x) = x + 2.",
  "Solution : A(x) = (x + 2)(2x² − x + 1) + 3 : Q(x) = 2x² − x + 1 ; R = 3 (= A(−2))."]},
 {"h": "Application 3", "lines": [
  "Déterminer a et b pour que P(x) = x³ + ax² + bx − 6 soit divisible par (x − 1) et par (x + 2).",
  "Solution : P(1) = 1 + a + b − 6 = 0 et P(−2) = −8 + 4a − 2b − 6 = 0 ⇒ a + b = 5 et 2a − b = 7 ⇒ a = 4 ; b = 1."]},
]

BOARDS["Chapitre 1 : Fractions rationnelles et éléments simples"] = [
 {"h": "Situation de départ", "lines": ["Pour étudier ou intégrer f(x) = (3x + 1)/((x − 1)(x + 1)), il est plus simple de l’écrire comme somme de deux fractions plus simples."]},
 {"h": "I. Fraction rationnelle", "lines": [
  "F(x) = P(x)/Q(x) avec P et Q polynômes, Q non nul ; domaine : les x tels que Q(x) ≠ 0.",
  "Simplification : on factorise numérateur et dénominateur et on simplifie les facteurs communs (sur le domaine).",
  "Si deg P ≥ deg Q, la division euclidienne donne F(x) = E(x) + R(x)/Q(x) (E : partie entière, deg R < deg Q)."]},
 {"h": "II. Décomposition en éléments simples", "lines": [
  "Si Q(x) = (x − a)(x − b) avec a ≠ b et deg P < 2 : F(x) = α/(x − a) + β/(x − b).",
  "Calcul de α : multiplier par (x − a) puis faire x = a ; de même pour β.",
  "Si Q(x) = (x − a)² : F(x) = α/(x − a) + β/(x − a)².",
  "On peut aussi réduire au même dénominateur et identifier les coefficients."]},
 {"h": "À retenir", "lines": [
  "F = E + R/Q si deg P ≥ deg Q.",
  "Q = (x − a)(x − b) ⇒ F = α/(x − a) + β/(x − b)."]},
 {"h": "Application 1", "lines": [
  "Décomposer F(x) = (3x + 1)/((x − 1)(x + 1)).",
  "Solution : α = (3 + 1)/(1 + 1) = 2 ; β = (−3 + 1)/(−1 − 1) = 1 : F(x) = 2/(x − 1) + 1/(x + 1)."]},
 {"h": "Application 2", "lines": [
  "Écrire F(x) = (x² + 1)/(x − 1) sous la forme ax + b + c/(x − 1).",
  "Solution : x² + 1 = (x − 1)(x + 1) + 2 ⇒ F(x) = x + 1 + 2/(x − 1)."]},
 {"h": "Application 3", "lines": [
  "Simplifier F(x) = (x² − 4)/(x² − x − 2).",
  "Solution : (x − 2)(x + 2)/((x − 2)(x + 1)) = (x + 2)/(x + 1) pour x ≠ 2 et x ≠ −1."]},
]

BOARDS["Chapitre 1 : Exercices (polynômes et fractions)"] = [
 {"h": "Rappels", "lines": [
  "Identification : deux polynômes égaux ont les mêmes coefficients.",
  "a racine de P ⇔ P(x) = (x − a)Q(x).",
  "Décomposition : α/(x − a) + β/(x − b)."]},
 {"h": "Application 1", "lines": [
  "Déterminer a, b, c tels que 2x² + 3x − 1 = a(x − 1)² + b(x − 1) + c.",
  "Solution : a = 2 ; développé : 2x² + (b − 4)x + (2 − b + c) ⇒ b − 4 = 3 ⇒ b = 7 ; 2 − 7 + c = −1 ⇒ c = 4."]},
 {"h": "Application 2", "lines": [
  "Résoudre x³ − 2x² − 5x + 6 = 0.",
  "Solution : 1 est racine ; P(x) = (x − 1)(x² − x − 6) = (x − 1)(x − 3)(x + 2) : S = {−2 ; 1 ; 3}."]},
 {"h": "Application 3", "lines": [
  "Décomposer F(x) = 1/(x(x + 1)) et en déduire S = 1/(1×2) + 1/(2×3) + … + 1/(n(n + 1)).",
  "Solution : F(x) = 1/x − 1/(x + 1) ; les termes se simplifient : S = 1 − 1/(n + 1) = n/(n + 1)."]},
]

BOARDS["Chapitre 2 : Équations et inéquations du premier et du second degré"] = [
 {"h": "Situation de départ", "lines": ["Un rectangle a un périmètre de 20 m et une aire de 21 m². Quelles sont ses dimensions ? On est conduit à une équation du second degré."]},
 {"h": "I. Premier degré", "lines": [
  "ax + b = 0 (a ≠ 0) : x = −b/a.",
  "ax + b a le signe de a à droite de −b/a et le signe contraire à gauche.",
  "Équations-produits : AB = 0 ⇔ A = 0 ou B = 0 ; inéquations : tableau de signes."]},
 {"h": "II. Second degré", "lines": [
  "ax² + bx + c = 0 (a ≠ 0) ; Δ = b² − 4ac.",
  "Δ > 0 : x₁,₂ = (−b ± √Δ)/2a ; Δ = 0 : x₀ = −b/2a ; Δ < 0 : pas de solution réelle.",
  "Somme et produit : x₁ + x₂ = −b/a ; x₁x₂ = c/a.",
  "Forme canonique : a(x + b/2a)² − Δ/4a."]},
 {"h": "III. Signe du trinôme", "lines": [
  "Δ < 0 : signe de a pour tout x.",
  "Δ = 0 : signe de a sauf en x₀ où il est nul.",
  "Δ > 0 : signe de a à l’extérieur des racines, signe contraire entre les racines."]},
 {"h": "À retenir", "lines": [
  "Δ = b² − 4ac ; x = (−b ± √Δ)/2a.",
  "S = −b/a ; P = c/a.",
  "Signe de a à l’extérieur des racines."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : x + y = 10 et xy = 21 ⇒ x et y racines de X² − 10X + 21 = 0 ; Δ = 16 ⇒ X = 7 ou 3 : 7 m sur 3 m."]},
 {"h": "Application 2", "lines": [
  "Résoudre 2x² − 3x − 2 ≤ 0.",
  "Solution : Δ = 9 + 16 = 25 ; racines −1/2 et 2 ; a > 0 : négatif entre les racines : S = [−1/2 ; 2]."]},
 {"h": "Application 3", "lines": [
  "Résoudre (x − 1)/(x + 2) ≥ 0.",
  "Solution : tableau de signes : S = ]−∞ ; −2[ ∪ [1 ; +∞[."]},
]

BOARDS["Chapitre 2 : Systèmes linéaires (2 et 3 inconnues) et inéquations"] = [
 {"h": "Situation de départ", "lines": ["3 cahiers et 2 stylos coûtent 160 MRU ; 2 cahiers et 3 stylos coûtent 140 MRU. Combien coûte chaque article ?"]},
 {"h": "I. Systèmes de deux équations", "lines": [
  "ax + by = c ; a’x + b’y = c’.",
  "Méthodes : substitution, combinaison (addition), déterminant.",
  "Déterminant D = ab’ − a’b : si D ≠ 0, solution unique x = (cb’ − c’b)/D ; y = (ac’ − a’c)/D.",
  "Si D = 0 : aucune solution ou une infinité (droites parallèles ou confondues)."]},
 {"h": "II. Systèmes de trois équations", "lines": [
  "Méthode de Gauss : éliminer x dans les deux dernières équations, puis y dans la troisième ; on obtient un système triangulaire résolu en remontant.",
  "Opérations permises : échanger deux lignes, multiplier une ligne par un réel non nul, ajouter à une ligne un multiple d’une autre."]},
 {"h": "III. Inéquations à deux inconnues", "lines": [
  "La droite ax + by + c = 0 partage le plan en deux demi-plans : ax + by + c > 0 et ax + by + c < 0.",
  "On teste un point (souvent O) pour savoir quel demi-plan convient.",
  "Système d’inéquations : intersection des demi-plans (programmation linéaire)."]},
 {"h": "À retenir", "lines": [
  "D = ab’ − a’b ≠ 0 ⇒ solution unique.",
  "Gauss : système triangulaire.",
  "Inéquation : demi-plan, test d’un point."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : 3x + 2y = 160 ; 2x + 3y = 140 ; D = 9 − 4 = 5 ; x = (480 − 280)/5 = 40 ; y = (420 − 320)/5 = 20 : cahier 40 MRU, stylo 20 MRU."]},
 {"h": "Application 2", "lines": [
  "Résoudre : x + y + z = 6 ; 2x − y + z = 3 ; x + 2y − z = 2.",
  "Solution : L₂ − 2L₁ : −3y − z = −9 ; L₃ − L₁ : y − 2z = −4 ⇒ y = 2z − 4 ; −3(2z − 4) − z = −9 ⇒ z = 3 ; y = 2 ; x = 1."]},
 {"h": "Application 3", "lines": [
  "Représenter l’ensemble des points M(x ; y) tels que x ≥ 0, y ≥ 0 et x + y ≤ 4.",
  "Solution : triangle de sommets O(0 ; 0), (4 ; 0), (0 ; 4) (O vérifie x + y ≤ 4)."]},
]

BOARDS["Chapitre 2 : Matrices, déterminants et méthode de Cramer"] = [
 {"h": "Situation de départ", "lines": ["Un système linéaire s’écrit de façon compacte AX = B. Le déterminant de A dit immédiatement s’il a une solution unique."]},
 {"h": "I. Matrices", "lines": [
  "Matrice (n, m) : tableau de n lignes et m colonnes ; aᵢⱼ ligne i, colonne j.",
  "Somme terme à terme ; produit par un réel ; produit AB : ligne de A × colonne de B.",
  "Matrice identité I ; en général AB ≠ BA."]},
 {"h": "II. Déterminants", "lines": [
  "Ordre 2 : |a b ; c d| = ad − bc.",
  "Ordre 3 : développement suivant une ligne : a₁₁Δ₁₁ − a₁₂Δ₁₂ + a₁₃Δ₁₃ (ou règle de Sarrus)."]},
 {"h": "III. Méthode de Cramer", "lines": [
  "Système AX = B de n équations à n inconnues ; D = det A.",
  "Si D ≠ 0 : solution unique xᵢ = Dᵢ/D où Dᵢ est le déterminant obtenu en remplaçant la colonne i par la colonne des seconds membres.",
  "Inverse d’une matrice d’ordre 2 : A⁻¹ = (1/D)(d −b ; −c a) et X = A⁻¹B."]},
 {"h": "À retenir", "lines": [
  "det(a b ; c d) = ad − bc.",
  "Cramer : xᵢ = Dᵢ/D (D ≠ 0)."]},
 {"h": "Application 1", "lines": [
  "Résoudre par Cramer : 2x + 3y = 8 ; x − y = −1.",
  "Solution : D = −2 − 3 = −5 ; Dₓ = −8 + 3 = −5 ; D_y = −2 − 8 = −10 ⇒ x = 1 ; y = 2."]},
 {"h": "Application 2", "lines": [
  "Calculer det(1 2 0 ; 0 1 3 ; 2 0 1).",
  "Solution : 1(1 × 1 − 3 × 0) − 2(0 × 1 − 3 × 2) + 0 = 1 + 12 = 13."]},
 {"h": "Application 3", "lines": [
  "A = (1 2 ; 3 4), B = (2 0 ; 1 1). Calculer AB.",
  "Solution : AB = (1×2 + 2×1 ; 1×0 + 2×1 / 3×2 + 4×1 ; 3×0 + 4×1) = (4 2 ; 10 4)."]},
]

BOARDS["Chapitre 2 : Exercices (équations, systèmes, matrices)"] = [
 {"h": "Rappels", "lines": [
  "Δ = b² − 4ac ; S = −b/a ; P = c/a.",
  "Gauss ou Cramer pour les systèmes ; det ≠ 0 ⇒ solution unique."]},
 {"h": "Application 1", "lines": [
  "Résoudre x⁴ − 5x² + 4 = 0.",
  "Solution : X = x² : X² − 5X + 4 = 0 ⇒ X = 1 ou 4 ⇒ x ∈ {−2 ; −1 ; 1 ; 2}."]},
 {"h": "Application 2", "lines": [
  "Pour quelles valeurs de m l’équation x² + mx + 1 = 0 a-t-elle deux solutions distinctes ?",
  "Solution : Δ = m² − 4 > 0 ⇔ m < −2 ou m > 2."]},
 {"h": "Application 3", "lines": [
  "Trois amis achètent des fruits : 2 kg de mangues, 1 kg d’oranges et 1 kg de bananes coûtent 210 MRU ; 1, 2, 1 kg : 180 MRU ; 1, 1, 2 kg : 170 MRU. Prix au kilo ?",
  "Solution : 2m + o + b = 210 ; m + 2o + b = 180 ; m + o + 2b = 170. Somme : 4(m + o + b) = 560 ⇒ m + o + b = 140 ⇒ m = 70, o = 40, b = 30 MRU."]},
]

BOARDS["Chapitre 3 : Généralités sur les fonctions et symétries"] = [
 {"h": "Situation de départ", "lines": ["La courbe de f(x) = (x² + 3x + 1)/(x + 2) semble symétrique par rapport à un point. Comment le démontrer par le calcul ?"]},
 {"h": "I. Généralités", "lines": [
  "Domaine de définition D_f : ensemble des x pour lesquels f(x) existe (dénominateur ≠ 0, radicande ≥ 0).",
  "f est majorée sur I s’il existe M tel que f(x) ≤ M ; minorée si f(x) ≥ m ; bornée si les deux.",
  "f croissante sur I : a < b ⇒ f(a) ≤ f(b) ; décroissante : a < b ⇒ f(a) ≥ f(b).",
  "Composée : (g ∘ f)(x) = g(f(x))."]},
 {"h": "II. Parité", "lines": [
  "D_f symétrique par rapport à 0.",
  "f paire : f(−x) = f(x) ⇒ courbe symétrique par rapport à l’axe (Oy).",
  "f impaire : f(−x) = −f(x) ⇒ courbe symétrique par rapport à l’origine O."]},
 {"h": "III. Éléments de symétrie", "lines": [
  "Axe x = a : pour tout x tel que 2a − x ∈ D_f, f(2a − x) = f(x).",
  "Centre Ω(a ; b) : pour tout x tel que 2a − x ∈ D_f, f(2a − x) + f(x) = 2b.",
  "Autre méthode : changement de repère X = x − a, Y = y − b ; la nouvelle fonction est paire (axe) ou impaire (centre)."]},
 {"h": "À retenir", "lines": [
  "Axe x = a : f(2a − x) = f(x).",
  "Centre Ω(a ; b) : f(2a − x) + f(x) = 2b."]},
 {"h": "Application 1", "lines": [
  "Étudier la parité de f(x) = x³ − 3x et de g(x) = x² + |x|.",
  "Solution : f(−x) = −x³ + 3x = −f(x) : f impaire ; g(−x) = g(x) : g paire."]},
 {"h": "Application 2", "lines": [
  "Montrer que x = 1 est un axe de symétrie de la courbe de f(x) = x² − 2x + 3.",
  "Solution : f(2 − x) = (2 − x)² − 2(2 − x) + 3 = x² − 2x + 3 = f(x)."]},
 {"h": "Application 3", "lines": [
  "Montrer que Ω(−2 ; −1) est centre de symétrie de f(x) = (x² + 3x + 1)/(x + 2).",
  "Solution : f(x) = x + 1 − 1/(x + 2) ; f(−4 − x) = −3 − x + 1/(x + 2) ; f(−4 − x) + f(x) = −2 = 2 × (−1)."]},
]

BOARDS["Chapitre 3 : Limites"] = [
 {"h": "Situation de départ", "lines": ["Que deviennent les valeurs de f(x) = (2x + 1)/(x − 1) quand x devient très grand, ou quand x s’approche de 1 ? C’est la notion de limite."]},
 {"h": "I. Limites de référence", "lines": [
  "En +∞ : x, x², √x, xⁿ → +∞ ; 1/x, 1/xⁿ, 1/√x → 0.",
  "En 0⁺ : 1/x → +∞ ; en 0⁻ : 1/x → −∞.",
  "Polynôme en ±∞ : limite de son monôme de plus haut degré.",
  "Fraction rationnelle en ±∞ : limite du quotient des monômes de plus haut degré."]},
 {"h": "II. Opérations et formes indéterminées", "lines": [
  "On applique les règles sur somme, produit et quotient.",
  "Formes indéterminées : ∞ − ∞ ; 0 × ∞ ; ∞/∞ ; 0/0.",
  "Pour lever : factoriser, simplifier, utiliser la quantité conjuguée."]},
 {"h": "III. Limites trigonométriques", "lines": [
  "lim (x→0) sin x / x = 1.",
  "lim (x→0) (1 − cos x)/x² = 1/2 ; lim (x→0) tan x / x = 1."]},
 {"h": "IV. Comparaison et asymptotes", "lines": [
  "Si f(x) ≥ g(x) et g → +∞, alors f → +∞.",
  "Gendarmes : g ≤ f ≤ h et g, h → L ⇒ f → L.",
  "lim (x→a) f = ±∞ : asymptote verticale x = a.",
  "lim (x→±∞) f = b : asymptote horizontale y = b.",
  "lim (x→±∞) [f(x) − (ax + b)] = 0 : asymptote oblique y = ax + b."]},
 {"h": "À retenir", "lines": [
  "Polynôme / fraction en ±∞ : termes de plus haut degré.",
  "sin x / x → 1 en 0.",
  "Asymptotes : verticale, horizontale, oblique."]},
 {"h": "Application 1", "lines": [
  "Calculer les limites de f(x) = (2x + 1)/(x − 1) en +∞, en 1⁺ et en 1⁻.",
  "Solution : en +∞ : 2x/x = 2 ; en 1⁺ : 3/0⁺ = +∞ ; en 1⁻ : 3/0⁻ = −∞. Asymptotes y = 2 et x = 1."]},
 {"h": "Application 2", "lines": [
  "Calculer lim (x→2) (x² − 4)/(x − 2) et lim (x→+∞) (√(x + 1) − √x).",
  "Solution : (x − 2)(x + 2)/(x − 2) = x + 2 → 4 ; √(x + 1) − √x = 1/(√(x + 1) + √x) → 0."]},
 {"h": "Application 3", "lines": [
  "Calculer lim (x→0) sin 3x / x et lim (x→+∞) (sin x)/x.",
  "Solution : sin 3x / x = 3 × sin 3x/3x → 3 ; −1/x ≤ sin x / x ≤ 1/x (x > 0) ⇒ limite 0 (gendarmes)."]},
]

BOARDS["Chapitre 3 : Continuité et théorème des valeurs intermédiaires"] = [
 {"h": "Situation de départ", "lines": ["L’équation x³ + x − 1 = 0 n’a pas de solution évidente. Peut-on prouver qu’elle a une solution et la localiser ?"]},
 {"h": "I. Continuité", "lines": [
  "f est continue en a si lim (x→a) f(x) = f(a).",
  "Continuité à gauche / à droite : limites à gauche / à droite égales à f(a).",
  "Polynômes, fractions rationnelles, sin, cos, √ sont continues sur leur domaine ; sommes, produits, quotients, composées de fonctions continues sont continues.",
  "Prolongement par continuité : si f n’est pas définie en a mais lim (x→a) f(x) = L, on pose g(a) = L."]},
 {"h": "II. Théorème des valeurs intermédiaires", "lines": [
  "Si f est continue sur [a ; b], tout réel k compris entre f(a) et f(b) a au moins un antécédent c ∈ [a ; b].",
  "Corollaire : f continue et strictement monotone sur [a ; b] avec f(a) × f(b) < 0 ⇒ l’équation f(x) = 0 a une unique solution dans ]a ; b[.",
  "Dichotomie : on coupe l’intervalle en deux pour encadrer la solution."]},
 {"h": "III. Bijection", "lines": [
  "Si f est continue et strictement monotone sur I, f réalise une bijection de I sur J = f(I).",
  "Sa réciproque f⁻¹ : J → I est continue, de même sens de variation ; les courbes de f et f⁻¹ sont symétriques par rapport à y = x."]},
 {"h": "À retenir", "lines": [
  "Continue en a : lim f = f(a).",
  "Continue + strictement monotone + f(a)f(b) < 0 ⇒ solution unique."]},
 {"h": "Application 1", "lines": [
  "Montrer que x³ + x − 1 = 0 a une unique solution α dans [0 ; 1] et donner un encadrement d’amplitude 0,1.",
  "Solution : f′(x) = 3x² + 1 > 0 ; f(0) = −1 < 0, f(1) = 1 > 0 ⇒ unique α ; f(0,6) = −0,184 et f(0,7) = 0,043 ⇒ 0,6 < α < 0,7."]},
 {"h": "Application 2", "lines": [
  "f(x) = (x² − 1)/(x − 1) est-elle prolongeable par continuité en 1 ?",
  "Solution : f(x) = x + 1 pour x ≠ 1 → 2 ; oui : prolongement g(1) = 2."]},
 {"h": "Application 3", "lines": [
  "f(x) = x² + 1 sur I = [0 ; +∞[. Montrer que f est une bijection de I sur un intervalle J à préciser, et donner f⁻¹.",
  "Solution : f continue, strictement croissante, f(0) = 1, limite +∞ : J = [1 ; +∞[ ; y = x² + 1 ⇒ x = √(y − 1) : f⁻¹(x) = √(x − 1)."]},
]

BOARDS["Chapitre 4 : Barycentre d’un système de points pondérés"] = [
 {"h": "Situation de départ", "lines": ["Une barre porte une masse de 2 kg en A et de 3 kg en B. Où placer l’appui pour qu’elle soit en équilibre ? Ce point est le barycentre."]},
 {"h": "I. Barycentre de deux points", "lines": [
  "Si α + β ≠ 0, il existe un unique point G tel que αGA→ + βGB→ = 0→ : G = bar{(A ; α), (B ; β)}.",
  "AG→ = β/(α + β) AB→ ; G est sur la droite (AB).",
  "Si α = β : G est le milieu de [AB] (isobarycentre).",
  "Coordonnées : x_G = (αx_A + βx_B)/(α + β) ; y_G = (αy_A + βy_B)/(α + β)."]},
 {"h": "II. Barycentre de n points", "lines": [
  "Si Σαᵢ ≠ 0 : G unique tel que Σ αᵢGAᵢ→ = 0→.",
  "Pour tout point M : Σ αᵢMAᵢ→ = (Σαᵢ) MG→ (réduction).",
  "Homogénéité : on peut multiplier tous les coefficients par un même réel non nul.",
  "Associativité : on peut remplacer des points par leur barycentre partiel affecté de la somme de leurs coefficients.",
  "Isobarycentre de ABC : centre de gravité du triangle."]},
 {"h": "III. Fonction de Leibniz et lignes de niveau", "lines": [
  "f(M) = Σ αᵢMAᵢ→ ; si Σαᵢ ≠ 0, f(M) = (Σαᵢ)MG→ ; si Σαᵢ = 0, f est un vecteur constant.",
  "‖αMA→ + βMB→‖ = k : cercle de centre G.",
  "‖Σ αᵢMAᵢ→‖ = ‖Σ βⱼMBⱼ→‖ : médiatrice ou cercle selon les cas."]},
 {"h": "À retenir", "lines": [
  "αGA→ + βGB→ = 0→ ; AG→ = β/(α + β) AB→.",
  "Σ αᵢMAᵢ→ = (Σαᵢ)MG→.",
  "Associativité des barycentres partiels."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ avec AB = 1 m.",
  "Solution : G = bar{(A ; 2), (B ; 3)} : AG→ = 3/5 AB→ ⇒ AG = 0,6 m."]},
 {"h": "Application 2", "lines": [
  "A(1 ; 2), B(3 ; 0), C(−1 ; 4). Coordonnées de G = bar{(A ; 2), (B ; 1), (C ; 1)}.",
  "Solution : x_G = (2 + 3 − 1)/4 = 1 ; y_G = (4 + 0 + 4)/4 = 2 : G(1 ; 2)."]},
 {"h": "Application 3", "lines": [
  "A et B distincts. Déterminer l’ensemble des points M tels que ‖MA→ + 3MB→‖ = 8.",
  "Solution : G = bar{(A ; 1), (B ; 3)} : 4MG = 8 ⇒ MG = 2 : cercle de centre G et de rayon 2."]},
]

BOARDS["Chapitre 5 : Dérivabilité en un point, tangente et demi-tangentes"] = [
 {"h": "Situation de départ", "lines": ["Une voiture parcourt d(t) = t² mètres en t secondes. Quelle est sa vitesse exactement à t = 3 s ? On calcule une limite de taux de variation."]},
 {"h": "I. Nombre dérivé", "lines": [
  "Taux de variation entre a et a + h : (f(a + h) − f(a))/h.",
  "f est dérivable en a si ce taux a une limite finie quand h → 0 : c’est f′(a).",
  "Écriture équivalente : f′(a) = lim (x→a) (f(x) − f(a))/(x − a)."]},
 {"h": "II. Tangente", "lines": [
  "Si f est dérivable en a, la courbe admet en A(a ; f(a)) une tangente de coefficient directeur f′(a) :",
  "y = f′(a)(x − a) + f(a).",
  "Approximation affine : f(a + h) ≈ f(a) + h f′(a) pour h petit."]},
 {"h": "III. Dérivabilité à gauche, à droite", "lines": [
  "Limite du taux à droite (h → 0⁺) : f′d(a) ; à gauche : f′g(a).",
  "f dérivable en a ⇔ f′g(a) = f′d(a).",
  "Si f′g(a) ≠ f′d(a) : point anguleux, deux demi-tangentes.",
  "Si le taux tend vers ±∞ : demi-tangente verticale.",
  "Dérivable en a ⇒ continue en a (la réciproque est fausse : |x| en 0)."]},
 {"h": "À retenir", "lines": [
  "f′(a) = lim (f(a + h) − f(a))/h.",
  "Tangente : y = f′(a)(x − a) + f(a).",
  "Point anguleux : f′g ≠ f′d."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : (d(3 + h) − d(3))/h = (6h + h²)/h = 6 + h → 6 : vitesse 6 m/s."]},
 {"h": "Application 2", "lines": [
  "Équation de la tangente à la courbe de f(x) = x² − 3x au point d’abscisse 1.",
  "Solution : f(1) = −2 ; f′(x) = 2x − 3 ⇒ f′(1) = −1 : y = −(x − 1) − 2 = −x − 1."]},
 {"h": "Application 3", "lines": [
  "Étudier la dérivabilité de f(x) = |x − 2| en 2 et de g(x) = √x en 0.",
  "Solution : taux de f : |h|/h = 1 à droite, −1 à gauche ⇒ point anguleux. g : √h/h = 1/√h → +∞ ⇒ non dérivable, demi-tangente verticale."]},
]

BOARDS["Chapitre 5 : Dérivées, variations et applications"] = [
 {"h": "Situation de départ", "lines": ["Avec une plaque carrée de 12 cm, on fabrique une boîte en coupant un carré de côté x à chaque coin. Pour quelle valeur de x le volume est-il maximal ?"]},
 {"h": "I. Dérivées usuelles", "lines": [
  "(k)′ = 0 ; (x)′ = 1 ; (xⁿ)′ = nxⁿ⁻¹ ; (1/x)′ = −1/x² ; (√x)′ = 1/(2√x).",
  "(sin x)′ = cos x ; (cos x)′ = −sin x ; (tan x)′ = 1 + tan²x."]},
 {"h": "II. Opérations", "lines": [
  "(u + v)′ = u′ + v′ ; (ku)′ = ku′ ; (uv)′ = u′v + uv′.",
  "(1/v)′ = −v′/v² ; (u/v)′ = (u′v − uv′)/v².",
  "(uⁿ)′ = nu′uⁿ⁻¹ ; (√u)′ = u′/(2√u).",
  "(f(ax + b))′ = a f′(ax + b) ; (v ∘ u)′ = u′ × (v′ ∘ u)."]},
 {"h": "III. Sens de variation et extremums", "lines": [
  "f′ > 0 sur I (sauf en des points isolés) ⇒ f strictement croissante ; f′ < 0 ⇒ décroissante ; f′ = 0 ⇒ constante.",
  "Si f′ s’annule en a en changeant de signe, f(a) est un extremum local.",
  "Inégalité des accroissements finis : si m ≤ f′ ≤ M sur [a ; b], alors m(b − a) ≤ f(b) − f(a) ≤ M(b − a)."]},
 {"h": "À retenir", "lines": [
  "(u/v)′ = (u′v − uv′)/v².",
  "Signe de f′ ⇒ variations ; changement de signe ⇒ extremum."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ : V(x) = x(12 − 2x)², 0 < x < 6.",
  "Solution : V′(x) = (12 − 2x)² − 4x(12 − 2x) = (12 − 2x)(12 − 6x) ; V′ > 0 sur ]0 ; 2[, < 0 sur ]2 ; 6[ : maximum pour x = 2 cm, V = 128 cm³."]},
 {"h": "Application 2", "lines": [
  "Dériver f(x) = (2x − 1)/(x + 3) et g(x) = √(x² + 1).",
  "Solution : f′(x) = (2(x + 3) − (2x − 1))/(x + 3)² = 7/(x + 3)² ; g′(x) = 2x/(2√(x² + 1)) = x/√(x² + 1)."]},
 {"h": "Application 3", "lines": [
  "Montrer que pour tout x ≥ 0 : sin x ≤ x.",
  "Solution : h(x) = x − sin x ; h′(x) = 1 − cos x ≥ 0 ⇒ h croissante, h(0) = 0 ⇒ h(x) ≥ 0."]},
]

BOARDS["Chapitre 5 : Primitives"] = [
 {"h": "Situation de départ", "lines": ["On connaît la vitesse v(t) = 2t + 1 d’un mobile. Comment retrouver sa position x(t) ? On cherche une fonction dont la dérivée est v."]},
 {"h": "I. Définition", "lines": [
  "F est une primitive de f sur I si F est dérivable sur I et F′ = f.",
  "Toute fonction continue sur un intervalle admet des primitives.",
  "Si F est une primitive, les autres sont F + C (C constante).",
  "Il existe une seule primitive qui prend la valeur y₀ en x₀."]},
 {"h": "II. Primitives usuelles", "lines": [
  "k → kx ; xⁿ → xⁿ⁺¹/(n + 1) (n ≠ −1) ; 1/x² → −1/x ; 1/√x → 2√x.",
  "cos x → sin x ; sin x → −cos x ; 1 + tan²x → tan x.",
  "cos(ax + b) → (1/a)sin(ax + b) ; sin(ax + b) → −(1/a)cos(ax + b)."]},
 {"h": "III. Formes composées", "lines": [
  "u′uⁿ → uⁿ⁺¹/(n + 1) ; u′/u² → −1/u ; u′/√u → 2√u.",
  "u′ × (v′ ∘ u) → v ∘ u."]},
 {"h": "À retenir", "lines": [
  "F′ = f ; primitives : F + C.",
  "u′uⁿ → uⁿ⁺¹/(n + 1) ; u′/√u → 2√u."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ sachant que x(0) = 3.",
  "Solution : x(t) = t² + t + C ; x(0) = 3 ⇒ C = 3 : x(t) = t² + t + 3."]},
 {"h": "Application 2", "lines": [
  "Primitives de f(x) = 3x² − 4x + 5 et de g(x) = 2x(x² + 1)³.",
  "Solution : F(x) = x³ − 2x² + 5x + C ; g = u′u³ avec u = x² + 1 : G(x) = (x² + 1)⁴/4 + C."]},
 {"h": "Application 3", "lines": [
  "Primitives de h(x) = cos 2x + 1/(x + 1)² sur ]−1 ; +∞[.",
  "Solution : H(x) = (1/2)sin 2x − 1/(x + 1) + C."]},
]

BOARDS["Chapitre 6 : Angles orientés de vecteurs"] = [
 {"h": "Situation de départ", "lines": ["Quatre points A, B, C, D sont-ils sur un même cercle ? Les angles orientés donnent un critère simple de cocyclicité."]},
 {"h": "I. Angle orienté de deux vecteurs", "lines": [
  "Pour u→ et v→ non nuls, l’angle orienté (u→ ; v→) a une infinité de mesures : si θ en est une, les autres sont θ + 2kπ (k ∈ ℤ).",
  "Mesure principale : celle qui appartient à ]−π ; π].",
  "Relation de Chasles : (u→ ; v→) + (v→ ; w→) = (u→ ; w→) [2π].",
  "(v→ ; u→) = −(u→ ; v→) ; (−u→ ; v→) = (u→ ; v→) + π ; (ku→ ; k’v→) = (u→ ; v→) si kk’ > 0, + π si kk’ < 0."]},
 {"h": "II. Applications", "lines": [
  "u→ et v→ colinéaires ⇔ (u→ ; v→) = 0 [π].",
  "A, B, C alignés ⇔ (AB→ ; AC→) = 0 [π].",
  "u→ ⊥ v→ ⇔ (u→ ; v→) = π/2 [π]."]},
 {"h": "III. Angle inscrit et cocyclicité", "lines": [
  "Angle inscrit : si A, B, M sont sur un cercle de centre O : (OA→ ; OB→) = 2(MA→ ; MB→) [2π].",
  "Angle de la tangente : si (T) est tangente en A : (AT→ ; AB→) = (MA→ ; MB→) [π].",
  "A, B, C, D distincts (non alignés trois à trois) sont cocycliques ⇔ (CA→ ; CB→) = (DA→ ; DB→) [π]."]},
 {"h": "À retenir", "lines": [
  "Chasles : (u→ ; v→) + (v→ ; w→) = (u→ ; w→) [2π].",
  "Angle au centre = 2 × angle inscrit.",
  "Cocycliques ⇔ (CA→ ; CB→) = (DA→ ; DB→) [π]."]},
 {"h": "Application 1", "lines": [
  "Donner la mesure principale de 29π/6 et de −17π/4.",
  "Solution : 29π/6 = 5π − π/6 = 4π + 5π/6 ⇒ 5π/6 ; −17π/4 = −4π − π/4 ⇒ −π/4."]},
 {"h": "Application 2", "lines": [
  "ABC équilatéral direct. Donner une mesure de (AB→ ; AC→), (BA→ ; AC→) et (CA→ ; BC→).",
  "Solution : π/3 ; (BA→ ; AC→) = π + π/3 = 4π/3 ≡ −2π/3 ; (CA→ ; BC→) = (CA→ ; CB→) + π = π/3 + π = 4π/3 ≡ −2π/3."]},
 {"h": "Application 3", "lines": [
  "ABC est un triangle, H le pied de la hauteur issue de A et K le pied de la hauteur issue de B. Montrer que A, B, H, K sont cocycliques.",
  "Solution : AHB et AKB sont rectangles en H et en K ⇒ H et K sont sur le cercle de diamètre [AB]."]},
]

BOARDS["Chapitre 7 : Cercle trigonométrique et angles associés"] = [
 {"h": "Situation de départ", "lines": ["Sans calculatrice, combien vaut cos(5π/6) ? Le cercle trigonométrique permet de ramener tout angle à un angle connu."]},
 {"h": "I. Cercle trigonométrique", "lines": [
  "Cercle de centre O, de rayon 1, orienté dans le sens direct (contraire des aiguilles d’une montre) ; périmètre 2π.",
  "À tout réel x correspond un point M du cercle ; x et x + 2kπ ont le même point image.",
  "cos x = abscisse de M ; sin x = ordonnée de M ; tan x = sin x / cos x (cos x ≠ 0).",
  "cos²x + sin²x = 1 ; −1 ≤ cos x ≤ 1 ; −1 ≤ sin x ≤ 1 ; 1 + tan²x = 1/cos²x."]},
 {"h": "II. Valeurs remarquables", "lines": [
  "x : 0 ; π/6 ; π/4 ; π/3 ; π/2.",
  "cos : 1 ; √3/2 ; √2/2 ; 1/2 ; 0.",
  "sin : 0 ; 1/2 ; √2/2 ; √3/2 ; 1.",
  "tan : 0 ; √3/3 ; 1 ; √3 ; non défini."]},
 {"h": "III. Angles associés", "lines": [
  "cos(−x) = cos x ; sin(−x) = −sin x.",
  "cos(π − x) = −cos x ; sin(π − x) = sin x.",
  "cos(π + x) = −cos x ; sin(π + x) = −sin x.",
  "cos(π/2 − x) = sin x ; sin(π/2 − x) = cos x ; cos(π/2 + x) = −sin x ; sin(π/2 + x) = cos x."]},
 {"h": "À retenir", "lines": [
  "cos²x + sin²x = 1.",
  "Angles associés : lire la symétrie sur le cercle."]},
 {"h": "Application 1", "lines": [
  "Calculer cos(5π/6), sin(7π/6) et tan(3π/4).",
  "Solution : cos(π − π/6) = −√3/2 ; sin(π + π/6) = −1/2 ; tan(π − π/4) = −1."]},
 {"h": "Application 2", "lines": [
  "x ∈ ]π/2 ; π[ et sin x = 3/5. Calculer cos x et tan x.",
  "Solution : cos²x = 1 − 9/25 = 16/25 ; cos x < 0 ⇒ cos x = −4/5 ; tan x = −3/4."]},
 {"h": "Application 3", "lines": [
  "Simplifier A = cos(π − x) + sin(π/2 + x) + cos(π + x).",
  "Solution : A = −cos x + cos x − cos x = −cos x."]},
]

BOARDS["Chapitre 7 : Formules trigonométriques et équations"] = [
 {"h": "Situation de départ", "lines": ["Comment calculer cos(π/12) exactement ? On écrit π/12 = π/3 − π/4 et on utilise les formules d’addition."]},
 {"h": "I. Formules d’addition", "lines": [
  "cos(a + b) = cos a cos b − sin a sin b ; cos(a − b) = cos a cos b + sin a sin b.",
  "sin(a + b) = sin a cos b + cos a sin b ; sin(a − b) = sin a cos b − cos a sin b.",
  "tan(a + b) = (tan a + tan b)/(1 − tan a tan b)."]},
 {"h": "II. Duplication et linéarisation", "lines": [
  "cos 2a = cos²a − sin²a = 2cos²a − 1 = 1 − 2sin²a ; sin 2a = 2 sin a cos a.",
  "cos²a = (1 + cos 2a)/2 ; sin²a = (1 − cos 2a)/2.",
  "Transformation : a cos x + b sin x = r cos(x − φ) avec r = √(a² + b²), cos φ = a/r, sin φ = b/r."]},
 {"h": "III. Équations et inéquations", "lines": [
  "cos x = cos a ⇔ x = a + 2kπ ou x = −a + 2kπ.",
  "sin x = sin a ⇔ x = a + 2kπ ou x = π − a + 2kπ.",
  "tan x = tan a ⇔ x = a + kπ.",
  "Inéquations : on lit les solutions sur le cercle trigonométrique."]},
 {"h": "À retenir", "lines": [
  "cos(a − b) = cos a cos b + sin a sin b.",
  "cos 2a = 2cos²a − 1 ; sin 2a = 2 sin a cos a.",
  "cos x = cos a ⇔ x = ±a + 2kπ."]},
 {"h": "Application 1", "lines": [
  "Calculer cos(π/12).",
  "Solution : cos(π/3 − π/4) = (1/2)(√2/2) + (√3/2)(√2/2) = (√2 + √6)/4."]},
 {"h": "Application 2", "lines": [
  "Résoudre dans ]−π ; π] : 2cos x − 1 = 0, puis 2cos x − 1 > 0.",
  "Solution : cos x = 1/2 = cos(π/3) ⇒ x = π/3 ou −π/3 ; cos x > 1/2 ⇔ x ∈ ]−π/3 ; π/3[."]},
 {"h": "Application 3", "lines": [
  "Résoudre dans ℝ : cos x + √3 sin x = 1.",
  "Solution : r = 2 ; 2cos(x − π/3) = 1 ⇒ x − π/3 = ±π/3 + 2kπ ⇒ x = 2π/3 + 2kπ ou x = 2kπ."]},
]

BOARDS["Chapitre 8 : Produit scalaire et applications"] = [
 {"h": "Situation de départ", "lines": ["Dans un triangle, on connaît deux côtés et l’angle entre eux. Comment calculer le troisième côté ? Le produit scalaire donne la formule d’Al-Kashi."]},
 {"h": "I. Définitions", "lines": [
  "u→ · v→ = ‖u→‖ × ‖v→‖ × cos(u→ ; v→).",
  "Projection : AB→ · AC→ = AB→ · AH→ où H est le projeté orthogonal de C sur (AB).",
  "Repère orthonormé : u→(x ; y) · v→(x’ ; y’) = xx’ + yy’ ; ‖u→‖² = x² + y².",
  "u→ ⊥ v→ ⇔ u→ · v→ = 0."]},
 {"h": "II. Propriétés", "lines": [
  "Symétrique, bilinéaire ; (u→ + v→)² = u² + 2u→ · v→ + v².",
  "u→ · v→ = (1/2)(‖u→ + v→‖² − ‖u→‖² − ‖v→‖²)."]},
 {"h": "III. Relations dans le triangle", "lines": [
  "Al-Kashi : a² = b² + c² − 2bc cos Â.",
  "Médiane : AB² + AC² = 2AI² + BC²/2 (I milieu de [BC]).",
  "Aire : S = (1/2) bc sin Â ; loi des sinus : a/sin Â = b/sin B̂ = c/sin Ĉ = 2R."]},
 {"h": "IV. Droites et cercles", "lines": [
  "n→(a ; b) normal à (D) ⇔ (D) : ax + by + c = 0.",
  "Distance de A(x₀ ; y₀) à (D) : |ax₀ + by₀ + c|/√(a² + b²).",
  "Cercle de centre Ω(a ; b), rayon R : (x − a)² + (y − b)² = R².",
  "M sur le cercle de diamètre [AB] ⇔ MA→ · MB→ = 0."]},
 {"h": "À retenir", "lines": [
  "u→ · v→ = xx’ + yy’ = ‖u→‖‖v→‖cos θ.",
  "a² = b² + c² − 2bc cos Â.",
  "d(A ; D) = |ax₀ + by₀ + c|/√(a² + b²)."]},
 {"h": "Application 1", "lines": [
  "Triangle ABC : AB = 5, AC = 8, Â = 60°. Calculer BC.",
  "Solution : BC² = 25 + 64 − 2 × 5 × 8 × 1/2 = 49 ⇒ BC = 7."]},
 {"h": "Application 2", "lines": [
  "A(1 ; 2), B(4 ; 3), C(2 ; 5). Calculer AB→ · AC→ ; le triangle est-il rectangle en A ?",
  "Solution : AB→(3 ; 1), AC→(1 ; 3) : 3 + 3 = 6 ≠ 0 : non rectangle en A."]},
 {"h": "Application 3", "lines": [
  "Distance de A(2 ; −1) à (D) : 3x + 4y − 7 = 0, puis équation du cercle de centre A tangent à (D).",
  "Solution : |6 − 4 − 7|/5 = 1 ; cercle : (x − 2)² + (y + 1)² = 1."]},
]

BOARDS["Chapitre 9 : Étude et représentation de fonctions"] = [
 {"h": "Situation de départ", "lines": ["Pour tracer précisément la courbe de f(x) = (x² + x + 1)/(x + 1), il faut suivre un plan d’étude complet."]},
 {"h": "I. Plan d’étude", "lines": [
  "1) Domaine de définition ; parité, périodicité éventuelles (réduire l’intervalle d’étude).",
  "2) Limites aux bornes du domaine ; asymptotes.",
  "3) Dérivée, signe de f′, tableau de variations.",
  "4) Points particuliers : intersections avec les axes, tangentes remarquables, centre ou axe de symétrie.",
  "5) Position de la courbe par rapport aux asymptotes : signe de f(x) − (ax + b).",
  "6) Tracé : asymptotes, tangentes, points, puis la courbe."]},
 {"h": "II. Courbes déduites", "lines": [
  "y = f(x) + b : translation de vecteur b j→ ; y = f(x − a) : translation de vecteur a i→.",
  "y = −f(x) : symétrie par rapport à (Ox) ; y = f(−x) : symétrie par rapport à (Oy).",
  "y = |f(x)| : on garde la partie au-dessus de (Ox) et on symétrise la partie au-dessous."]},
 {"h": "III. Fonctions trigonométriques", "lines": [
  "Si f est périodique de période T, on l’étudie sur un intervalle de longueur T puis on translate.",
  "Ex : f(x) = sin 2x : période π ; impaire ⇒ étude sur [0 ; π/2]."]},
 {"h": "À retenir", "lines": [
  "Domaine → limites → dérivée → variations → asymptotes → tracé.",
  "Position : signe de f(x) − (ax + b)."]},
 {"h": "Application 1", "lines": [
  "Étudier f(x) = (x² + x + 1)/(x + 1) : asymptotes et variations.",
  "Solution : f(x) = x + 1/(x + 1) ; asymptotes x = −1 et y = x ; f′(x) = x(x + 2)/(x + 1)² ; maximum f(−2) = −3, minimum f(0) = 1."]},
 {"h": "Application 2", "lines": [
  "Étudier f(x) = x³ − 3x + 1 (variations, nombre de solutions de f(x) = 0).",
  "Solution : f′ = 3(x − 1)(x + 1) ; f(−1) = 3 max ; f(1) = −1 min ; limites −∞ et +∞ ⇒ trois solutions."]},
 {"h": "Application 3", "lines": [
  "Déduire de la courbe de g(x) = x² − 4 celle de h(x) = |x² − 4|.",
  "Solution : on garde la parabole pour |x| ≥ 2 et on symétrise par rapport à (Ox) la partie entre −2 et 2 (sommet (0 ; 4))."]},
]

BOARDS["Chapitre 10 : Suites — généralités, arithmétiques et géométriques"] = [
 {"h": "Situation de départ", "lines": ["Un capital de 100 000 MRU est placé à 5 % par an (intérêts composés). Quel sera le capital après n années ?"]},
 {"h": "I. Généralités", "lines": [
  "Une suite (uₙ) associe à chaque entier n un réel uₙ.",
  "Définition explicite : uₙ = f(n) ; par récurrence : u₀ donné et uₙ₊₁ = f(uₙ).",
  "Croissante : uₙ₊₁ − uₙ ≥ 0 ; décroissante : uₙ₊₁ − uₙ ≤ 0 (ou comparer uₙ₊₁/uₙ à 1 si uₙ > 0).",
  "Majorée, minorée, bornée comme pour les fonctions."]},
 {"h": "II. Suite arithmétique", "lines": [
  "uₙ₊₁ = uₙ + r (r : raison).",
  "uₙ = u₀ + nr = u_p + (n − p)r.",
  "Somme de termes consécutifs : S = (nombre de termes) × (premier + dernier)/2.",
  "1 + 2 + … + n = n(n + 1)/2."]},
 {"h": "III. Suite géométrique", "lines": [
  "uₙ₊₁ = q × uₙ (q : raison).",
  "uₙ = u₀ × qⁿ = u_p × qⁿ⁻ᵖ.",
  "Somme : S = (premier terme) × (1 − q^(nombre de termes))/(1 − q) si q ≠ 1.",
  "1 + q + … + qⁿ = (1 − qⁿ⁺¹)/(1 − q)."]},
 {"h": "À retenir", "lines": [
  "Arithmétique : uₙ = u₀ + nr ; S = N(premier + dernier)/2.",
  "Géométrique : uₙ = u₀qⁿ ; S = premier × (1 − q^N)/(1 − q)."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : Cₙ₊₁ = 1,05 Cₙ : géométrique de raison 1,05 ; Cₙ = 100 000 × 1,05ⁿ ; C₃ ≈ 115 762,5 MRU."]},
 {"h": "Application 2", "lines": [
  "(uₙ) arithmétique avec u₃ = 7 et u₈ = 22. Calculer r, u₀ et S = u₀ + … + u₁₀.",
  "Solution : 5r = 15 ⇒ r = 3 ; u₀ = 7 − 9 = −2 ; u₁₀ = 28 ; S = 11 × (−2 + 28)/2 = 143."]},
 {"h": "Application 3", "lines": [
  "Étudier le sens de variation de uₙ = n² − 4n.",
  "Solution : uₙ₊₁ − uₙ = 2n − 3 ≥ 0 pour n ≥ 2 : (uₙ) croissante à partir de n = 2 (u₀ = 0, u₁ = −3, u₂ = −4)."]},
]

BOARDS["Chapitre 10 : Raisonnement par récurrence et limites de suites"] = [
 {"h": "Situation de départ", "lines": ["Comment démontrer que 1 + 3 + 5 + … + (2n − 1) = n² pour tout entier n ≥ 1, sans vérifier une infinité de cas ?"]},
 {"h": "I. Raisonnement par récurrence", "lines": [
  "Pour démontrer qu’une propriété P(n) est vraie pour tout n ≥ n₀ :",
  "1) Initialisation : P(n₀) est vraie.",
  "2) Hérédité : si P(n) est vraie pour un n ≥ n₀, alors P(n + 1) est vraie.",
  "3) Conclusion : P(n) est vraie pour tout n ≥ n₀."]},
 {"h": "II. Limites de suites", "lines": [
  "(uₙ) converge vers L si uₙ se rapproche autant qu’on veut de L ; sinon elle diverge.",
  "Si uₙ = f(n) et lim (x→+∞) f = L, alors lim uₙ = L.",
  "qⁿ : → 0 si −1 < q < 1 ; → +∞ si q > 1 ; = 1 si q = 1 ; pas de limite si q ≤ −1.",
  "Théorèmes de comparaison et des gendarmes comme pour les fonctions."]},
 {"h": "III. Suites monotones et adjacentes", "lines": [
  "Toute suite croissante et majorée converge ; décroissante et minorée converge.",
  "Si uₙ₊₁ = f(uₙ) converge vers L et f continue, alors L = f(L).",
  "(uₙ) croissante, (vₙ) décroissante et lim (vₙ − uₙ) = 0 : suites adjacentes, elles convergent vers la même limite."]},
 {"h": "À retenir", "lines": [
  "Récurrence : initialisation + hérédité.",
  "|q| < 1 ⇒ qⁿ → 0.",
  "Croissante + majorée ⇒ convergente ; limite : L = f(L)."]},
 {"h": "Application 1", "lines": [
  "Démontrer que 1 + 3 + … + (2n − 1) = n² pour n ≥ 1.",
  "Solution : n = 1 : 1 = 1². Si vrai au rang n : n² + (2n + 1) = (n + 1)². Donc vrai pour tout n ≥ 1."]},
 {"h": "Application 2", "lines": [
  "u₀ = 1 et uₙ₊₁ = √(uₙ + 2). Montrer que 0 < uₙ < 2, que (uₙ) est croissante, puis trouver sa limite.",
  "Solution : récurrence : 0 < uₙ < 2 ⇒ √2 < uₙ₊₁ < 2 ; uₙ₊₁² − uₙ² = (2 − uₙ)(1 + uₙ) > 0 ⇒ croissante ; convergente ; L = √(L + 2) ⇒ L = 2."]},
 {"h": "Application 3", "lines": [
  "Limites de uₙ = (3n + 1)/(n + 2), vₙ = (2/3)ⁿ et wₙ = 3ⁿ − 2ⁿ.",
  "Solution : uₙ → 3 ; vₙ → 0 ; wₙ = 3ⁿ(1 − (2/3)ⁿ) → +∞."]},
]

BOARDS["Chapitre 11 : Isométries du plan"] = [
 {"h": "Situation de départ", "lines": ["Quelles transformations du plan déplacent une figure sans la déformer ? Ce sont les isométries."]},
 {"h": "I. Définition et propriétés", "lines": [
  "Une isométrie est une transformation du plan qui conserve les distances : M’N’ = MN.",
  "Exemples : translations, rotations, symétries centrales, réflexions (symétries axiales).",
  "Une isométrie est une bijection ; sa réciproque et la composée de deux isométries sont des isométries.",
  "Elle conserve : alignement, parallélisme, orthogonalité, angles géométriques, milieux et barycentres, longueurs et aires.",
  "Si deux triangles ABC et A’B’C’ ont des côtés égaux, il existe une unique isométrie qui envoie A, B, C sur A’, B’, C’."]},
 {"h": "II. Translations", "lines": [
  "t_u→ : MM’→ = u→.",
  "f est une translation ⇔ pour tous M, N : M’N’→ = MN→.",
  "t_u→ ∘ t_v→ = t_(u→ + v→) (commutative) ; réciproque de t_u→ : t_−u→."]},
 {"h": "III. Symétries", "lines": [
  "Symétrie centrale s_O : OM’→ = −OM→ ; caractérisation : M’N’→ = −MN→.",
  "Réflexion s_Δ : Δ est la médiatrice de [MM’] (M ∉ Δ) ; s_Δ ∘ s_Δ = Id.",
  "s_Δ’ ∘ s_Δ : si Δ // Δ’, translation de vecteur 2u→ (u→ : vecteur de Δ vers Δ’, orthogonal) ; si Δ et Δ’ se coupent en O, rotation de centre O et d’angle 2(Δ ; Δ’).",
  "s_B ∘ s_A = translation de vecteur 2AB→."]},
 {"h": "À retenir", "lines": [
  "Isométrie : conserve les distances.",
  "t_u→ ∘ t_v→ = t_(u→ + v→) ; s_B ∘ s_A = t_2AB→.",
  "Deux réflexions : translation (axes parallèles) ou rotation (axes sécants)."]},
 {"h": "Application 1", "lines": [
  "A et B deux points. Déterminer s_B ∘ s_A.",
  "Solution : AM₁→ = −AM→ et BM’→ = −BM₁→ ⇒ MM’→ = 2AB→ : translation de vecteur 2AB→."]},
 {"h": "Application 2", "lines": [
  "Δ et Δ’ deux droites parallèles distantes de 3 cm. Nature de s_Δ’ ∘ s_Δ ?",
  "Solution : translation de vecteur 2u→ orthogonal aux droites, de norme 6 cm, orienté de Δ vers Δ’."]},
 {"h": "Application 3", "lines": [
  "Δ et Δ’ sécantes en O avec (Δ ; Δ’) = π/6. Nature de s_Δ’ ∘ s_Δ ?",
  "Solution : rotation de centre O et d’angle 2 × π/6 = π/3."]},
]

BOARDS["Chapitre 11 : Rotations, homothéties et applications"] = [
 {"h": "Situation de départ", "lines": ["Sur un triangle ABC, on construit extérieurement des triangles équilatéraux. Une rotation de 60° permet de démontrer des égalités de longueurs sans calcul."]},
 {"h": "I. Rotation", "lines": [
  "Rotation r de centre O et d’angle θ : r(O) = O ; pour M ≠ O : OM’ = OM et (OM→ ; OM’→) = θ [2π].",
  "C’est une isométrie ; elle conserve les angles orientés.",
  "Pour M, N d’images M’, N’ : M’N’ = MN et (MN→ ; M’N’→) = θ.",
  "Composée de deux rotations de même centre : rotation d’angle θ + θ’ ; réciproque : angle −θ."]},
 {"h": "II. Homothétie", "lines": [
  "Homothétie h de centre Ω et de rapport k ≠ 0 : ΩM’→ = kΩM→.",
  "M’N’→ = kMN→ : les longueurs sont multipliées par |k|, les aires par k².",
  "Elle conserve alignement, parallélisme, angles, barycentres ; l’image d’une droite est une droite parallèle.",
  "h(Ω ; k) ∘ h(Ω ; k’) = h(Ω ; kk’) ; k = −1 : symétrie centrale."]},
 {"h": "III. Applications", "lines": [
  "Démontrer un alignement, un parallélisme ou une égalité de longueurs en utilisant l’image d’une figure.",
  "Lieux géométriques : si M décrit une figure F, son image M’ = f(M) décrit f(F).",
  "Constructions : chercher un point comme intersection d’une figure et de l’image d’une autre."]},
 {"h": "À retenir", "lines": [
  "Rotation : OM’ = OM ; (OM→ ; OM’→) = θ.",
  "Homothétie : ΩM’→ = kΩM→ ; M’N’→ = kMN→."]},
 {"h": "Application 1", "lines": [
  "ABC triangle ; ABD et ACE équilatéraux construits à l’extérieur. Montrer que DC = BE.",
  "Solution : la rotation de centre A et d’angle 60° (sens convenable) envoie D sur B et C sur E ⇒ DC = BE."]},
 {"h": "Application 2", "lines": [
  "Dans un triangle ABC, I et J milieux de [AB] et [AC]. Montrer que (IJ) // (BC) et IJ = BC/2 par une homothétie.",
  "Solution : h(A ; 1/2) envoie B sur I et C sur J ⇒ IJ→ = (1/2)BC→."]},
 {"h": "Application 3", "lines": [
  "Un point M décrit un cercle C de centre O et de rayon 2. Quel est l’ensemble des points M’ tels que AM’→ = 3AM→ ?",
  "Solution : M’ = h(A ; 3)(M) : cercle de centre O’ = h(O) (AO’→ = 3AO→) et de rayon 6."]},
]

BOARDS["Chapitre 12 : Vecteurs et géométrie dans l’espace"] = [
 {"h": "Situation de départ", "lines": ["Dans un cube ABCDEFGH, les points A, C et G définissent-ils un plan contenant E ? Les vecteurs de l’espace permettent d’y répondre par le calcul."]},
 {"h": "I. Vecteurs de l’espace", "lines": [
  "Mêmes règles que dans le plan : égalité, somme (Chasles), produit par un réel.",
  "u→ et v→ colinéaires ⇔ v→ = ku→.",
  "Trois vecteurs sont coplanaires si l’un s’écrit comme combinaison des deux autres : w→ = au→ + bv→.",
  "Plan défini par un point A et deux vecteurs non colinéaires u→, v→ : M ∈ P ⇔ AM→ = au→ + bv→."]},
 {"h": "II. Repère et coordonnées", "lines": [
  "Repère (O ; i→, j→, k→) : M(x ; y ; z) ⇔ OM→ = xi→ + yj→ + zk→.",
  "AB→(x_B − x_A ; y_B − y_A ; z_B − z_A) ; milieu : moyenne des coordonnées.",
  "En repère orthonormé : AB = √((x_B − x_A)² + (y_B − y_A)² + (z_B − z_A)²).",
  "u→ · v→ = xx’ + yy’ + zz’ ; u→ ⊥ v→ ⇔ u→ · v→ = 0."]},
 {"h": "III. Droites et plans", "lines": [
  "Droite passant par A(x₀ ; y₀ ; z₀) de vecteur u→(a ; b ; c) : x = x₀ + at ; y = y₀ + bt ; z = z₀ + ct (t ∈ ℝ).",
  "Plan de vecteur normal n→(a ; b ; c) : ax + by + cz + d = 0.",
  "Positions relatives : droites parallèles, sécantes ou non coplanaires ; droite et plan parallèles ou sécants."]},
 {"h": "À retenir", "lines": [
  "Coplanaires : w→ = au→ + bv→.",
  "Représentation paramétrique d’une droite.",
  "Plan : ax + by + cz + d = 0, n→(a ; b ; c) normal."]},
 {"h": "Application 1", "lines": [
  "A(1 ; 0 ; 2), B(3 ; 1 ; 0), C(0 ; 2 ; 1). Calculer AB→, AC→ et la longueur AB ; A, B, C sont-ils alignés ?",
  "Solution : AB→(2 ; 1 ; −2), AC→(−1 ; 2 ; −1) non colinéaires ⇒ non alignés ; AB = √(4 + 1 + 4) = 3."]},
 {"h": "Application 2", "lines": [
  "Représentation paramétrique de la droite (AB) avec A(1 ; 0 ; 2), B(3 ; 1 ; 0). Le point M(5 ; 2 ; −2) est-il sur (AB) ?",
  "Solution : x = 1 + 2t ; y = t ; z = 2 − 2t ; t = 2 donne (5 ; 2 ; −2) : oui."]},
 {"h": "Application 3", "lines": [
  "Les vecteurs u→(1 ; 2 ; 0), v→(0 ; 1 ; 1), w→(2 ; 5 ; 1) sont-ils coplanaires ?",
  "Solution : w→ = 2u→ + v→ = (2 ; 5 ; 1) : oui, coplanaires."]},
]

BOARDS["Chapitre 13 : Dénombrement"] = [
 {"h": "Situation de départ", "lines": ["Une classe de 30 élèves doit élire un bureau : un président, un secrétaire et un trésorier. Combien de bureaux possibles ? Et si l’on choisit seulement 3 délégués sans fonction ?"]},
 {"h": "I. Ensembles", "lines": [
  "card(A ∪ B) = card A + card B − card(A ∩ B).",
  "card(Ā) = card E − card A.",
  "Produit cartésien : card(A × B) = card A × card B (principe multiplicatif)."]},
 {"h": "II. Listes et arrangements", "lines": [
  "p-liste (avec répétition) d’un ensemble à n éléments : nᵖ.",
  "Arrangement (sans répétition, ordre compte) : Aₙᵖ = n!/(n − p)! = n(n − 1)…(n − p + 1).",
  "Permutation : n! (avec 0! = 1)."]},
 {"h": "III. Combinaisons", "lines": [
  "Combinaison (sans ordre, sans répétition) : Cₙᵖ = n!/(p!(n − p)!).",
  "Cₙᵖ = Cₙⁿ⁻ᵖ ; Cₙᵖ + Cₙᵖ⁺¹ = Cₙ₊₁ᵖ⁺¹ (triangle de Pascal).",
  "Nombre de parties d’un ensemble à n éléments : 2ⁿ.",
  "Binôme de Newton : (a + b)ⁿ = Σ Cₙᵏ aⁿ⁻ᵏ bᵏ."]},
 {"h": "À retenir", "lines": [
  "Ordre + répétition : nᵖ ; ordre sans répétition : Aₙᵖ ; sans ordre : Cₙᵖ.",
  "Cₙᵖ = n!/(p!(n − p)!)."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : bureau : A₃₀³ = 30 × 29 × 28 = 24 360 ; 3 délégués : C₃₀³ = 24 360/6 = 4 060."]},
 {"h": "Application 2", "lines": [
  "Combien de codes de 4 chiffres ? Combien de codes à 4 chiffres tous différents ?",
  "Solution : 10⁴ = 10 000 ; A₁₀⁴ = 10 × 9 × 8 × 7 = 5 040."]},
 {"h": "Application 3", "lines": [
  "Développer (x + 2)⁴.",
  "Solution : x⁴ + 4 × 2x³ + 6 × 4x² + 4 × 8x + 16 = x⁴ + 8x³ + 24x² + 32x + 16."]},
]

BOARDS["Chapitre 14 : Échantillonnage et intervalle de fluctuation"] = [
 {"h": "Situation de départ", "lines": ["On lance 600 fois un dé et on obtient 130 fois le 4. Le dé est-il truqué ? On compare la fréquence observée à la probabilité théorique 1/6."]},
 {"h": "I. Échantillon", "lines": [
  "Un échantillon de taille n est formé des résultats de n répétitions indépendantes d’une même expérience.",
  "p : proportion théorique du caractère dans la population ; f : fréquence observée dans l’échantillon.",
  "La fréquence f varie d’un échantillon à l’autre : c’est la fluctuation d’échantillonnage."]},
 {"h": "II. Intervalle de fluctuation", "lines": [
  "Si n ≥ 25 et 0,2 ≤ p ≤ 0,8 : I = [p − 1/√n ; p + 1/√n] contient f avec une probabilité d’au moins 0,95.",
  "Prise de décision : si f ∈ I, on accepte l’hypothèse p (au seuil de 95 %) ; sinon on la rejette (risque d’erreur 5 %)."]},
 {"h": "III. Intervalle de confiance", "lines": [
  "Si p est inconnue : [f − 1/√n ; f + 1/√n] est un intervalle de confiance de p au niveau 95 %.",
  "Pour une précision de ±e, il faut n ≥ 1/e²."]},
 {"h": "À retenir", "lines": [
  "Fluctuation : [p − 1/√n ; p + 1/√n].",
  "Confiance : [f − 1/√n ; f + 1/√n]."]},
 {"h": "Application 1", "lines": [
  "Une ville compte 52 % de femmes. Dans un échantillon de 100 personnes, on trouve 40 femmes. L’échantillon est-il représentatif ?",
  "Solution : I = [0,52 − 0,1 ; 0,52 + 0,1] = [0,42 ; 0,62] ; f = 0,40 ∉ I : non représentatif au seuil de 95 %."]},
 {"h": "Application 2", "lines": [
  "Avant une élection, un sondage sur 400 personnes donne 54 % pour le candidat A. Peut-il espérer être élu ?",
  "Solution : intervalle de confiance [0,54 − 0,05 ; 0,54 + 0,05] = [0,49 ; 0,59] : contient des valeurs < 0,5 ; on ne peut pas conclure."]},
 {"h": "Application 3", "lines": [
  "Quelle taille d’échantillon faut-il pour estimer une proportion à ±2 % près ?",
  "Solution : 1/√n ≤ 0,02 ⇒ √n ≥ 50 ⇒ n ≥ 2 500."]},
]

BOARDS["Chapitre 15 : Probabilités"] = [
 {"h": "Situation de départ", "lines": ["Une urne contient 3 boules rouges et 2 vertes. On tire 2 boules simultanément. Quelle est la probabilité d’obtenir deux boules de même couleur ?"]},
 {"h": "I. Vocabulaire", "lines": [
  "Univers Ω : ensemble des issues ; événement : partie de Ω.",
  "A ∩ B : A et B ; A ∪ B : A ou B ; Ā : contraire de A.",
  "A et B incompatibles : A ∩ B = ∅."]},
 {"h": "II. Probabilité", "lines": [
  "0 ≤ P(A) ≤ 1 ; P(Ω) = 1 ; P(∅) = 0.",
  "P(Ā) = 1 − P(A) ; P(A ∪ B) = P(A) + P(B) − P(A ∩ B).",
  "Équiprobabilité : P(A) = card A / card Ω (cas favorables / cas possibles)."]},
 {"h": "III. Variable aléatoire", "lines": [
  "X associe un nombre à chaque issue ; loi de X : valeurs xᵢ et probabilités pᵢ (Σpᵢ = 1).",
  "Espérance : E(X) = Σ xᵢpᵢ.",
  "Variance : V(X) = Σ xᵢ²pᵢ − E(X)² ; écart-type σ = √V(X)."]},
 {"h": "IV. Probabilité conditionnelle", "lines": [
  "P_B(A) = P(A ∩ B)/P(B) (P(B) ≠ 0) ; P(A ∩ B) = P(B) × P_B(A).",
  "Arbre pondéré : on multiplie le long d’un chemin, on additionne les chemins.",
  "A et B indépendants ⇔ P(A ∩ B) = P(A) × P(B)."]},
 {"h": "À retenir", "lines": [
  "P(A) = cas favorables / cas possibles.",
  "E(X) = Σ xᵢpᵢ.",
  "P(A ∩ B) = P(B) × P_B(A)."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : card Ω = C₅² = 10 ; même couleur : C₃² + C₂² = 3 + 1 = 4 ⇒ P = 4/10 = 2/5."]},
 {"h": "Application 2", "lines": [
  "Un jeu : on lance un dé ; on gagne 6 MRU si on obtient 6, 2 MRU si on obtient 4 ou 5, on perd 2 MRU sinon. Loi de X et E(X).",
  "Solution : P(X = 6) = 1/6 ; P(X = 2) = 2/6 ; P(X = −2) = 3/6 ; E(X) = (6 + 4 − 6)/6 = 2/3 MRU."]},
 {"h": "Application 3", "lines": [
  "60 % des élèves sont des filles ; 30 % des filles et 20 % des garçons portent des lunettes. Probabilité qu’un élève choisi au hasard porte des lunettes ?",
  "Solution : P(L) = 0,6 × 0,3 + 0,4 × 0,2 = 0,18 + 0,08 = 0,26."]},
]


# ── رسوم الكتاب في القسم الذي يشرحها (مراجعة مختص الرياضيات) ──
_EXTRA = set()


def _fig(t, h, page, rect, caption):
    secs = BOARDS[t]
    i = next(k for k, s in enumerate(secs) if s["h"].startswith(h))
    f = {"page": page, "rect": rect, "caption": caption}
    if not secs[i].get("fig"):
        secs[i]["fig"] = f
        return
    j = i + 1
    while j < len(secs) and id(secs[j]) in _EXTRA:
        j += 1
    secs.insert(j, {"h": caption, "lines": [], "fig": f})
    _EXTRA.add(id(secs[j]))


_fig('Chapitre 1 : Polynômes — degré, égalité, division, racines', 'II. Division', 9, [0.573, 0.772, 0.866, 0.895], 'Division euclidienne de x³ − 4x² + x + 6 par x − 2')
_fig('Chapitre 1 : Polynômes — degré, égalité, division, racines', 'II. Division', 10, [0.059, 0.43, 0.503, 0.533], 'Tableau de Hörner (division par x − 1)')
_fig('Chapitre 2 : Équations et inéquations du premier et du second degré', 'I. Premier degré', 17, [0.488, 0.25, 0.89, 0.321], 'Signe de ax + b')
_fig('Chapitre 2 : Systèmes linéaires (2 et 3 inconnues) et inéquations', 'I. Systèmes de deux', 18, [0.075, 0.265, 0.336, 0.357], 'Interprétation graphique : deux droites sécantes en A')
_fig('Chapitre 3 : Généralités sur les fonctions et symétries', 'III. Éléments de symétrie', 32, [0.061, 0.135, 0.402, 0.368], 'Centre de symétrie A(α ; β) d’une courbe')
_fig('Chapitre 3 : Limites', 'I. Limites de référence', 34, [0.503, 0.243, 0.943, 0.401], 'Courbes de x ↦ 1/x et x ↦ 1/x²')
_fig('Chapitre 3 : Limites', 'IV. Comparaison', 38, [0.047, 0.048, 0.493, 0.297], 'Asymptotes verticales et horizontales')
_fig('Chapitre 3 : Limites', 'IV. Comparaison', 39, [0.525, 0.075, 0.938, 0.336], 'Branches infinies : démarche')
_fig('Chapitre 3 : Continuité et théorème des valeurs intermédiaires', 'II. Théorème', 45, [0.082, 0.617, 0.459, 0.803], 'Théorème des valeurs intermédiaires : f([a ; b])')
_fig('Chapitre 3 : Continuité et théorème des valeurs intermédiaires', 'III. Bijection', 45, [0.503, 0.514, 0.937, 0.711], 'Fonction injective, surjective, bijective')
_fig('Chapitre 3 : Continuité et théorème des valeurs intermédiaires', 'III. Bijection', 46, [0.055, 0.038, 0.453, 0.229], 'Courbes de f et f⁻¹ symétriques par rapport à y = x')
_fig('Chapitre 4 : Barycentre d’un système de points pondérés', 'I. Barycentre de deux', 51, [0.067, 0.585, 0.439, 0.634], 'Barycentre G de deux points A et B')
_fig('Chapitre 4 : Barycentre d’un système de points pondérés', 'II. Barycentre de n', 52, [0.128, 0.066, 0.413, 0.188], 'Centre de gravité G du triangle ABC')
_fig('Chapitre 5 : Dérivabilité en un point, tangente et demi-tangentes', 'II. Tangente', 59, [0.733, 0.27, 0.943, 0.447], 'Tangente (T) à la courbe au point d’abscisse x₀')
_fig('Chapitre 5 : Dérivabilité en un point, tangente et demi-tangentes', 'III. Dérivabilité', 62, [0.059, 0.046, 0.502, 0.327], 'Demi-tangentes de 𝒞g aux points d’abscisses 1 et 5')
_fig('Chapitre 5 : Dérivées, variations et applications', 'III. Sens de variation', 66, [0.498, 0.516, 0.887, 0.674], 'Tableau de variation : maximum local 1 et minimum local −3')
_fig('Chapitre 5 : Dérivées, variations et applications', 'III. Sens de variation', 67, [0.168, 0.289, 0.386, 0.47], 'Extremums locaux et tangentes horizontales')
_fig('Chapitre 6 : Angles orientés de vecteurs', 'I. Angle orienté', 79, [0.334, 0.592, 0.478, 0.676], 'Angle orienté (u⃗ ; v⃗)')
_fig('Chapitre 6 : Angles orientés de vecteurs', 'III. Angle inscrit', 82, [0.778, 0.339, 0.945, 0.48], 'Angle inscrit et angle au centre')
_fig('Chapitre 6 : Angles orientés de vecteurs', 'III. Angle inscrit', 81, [0.343, 0.673, 0.501, 0.781], 'Points cocycliques')
_fig('Chapitre 7 : Cercle trigonométrique et angles associés', 'I. Cercle', 89, [0.223, 0.126, 0.509, 0.302], 'Cercle trigonométrique orienté')
_fig('Chapitre 7 : Cercle trigonométrique et angles associés', 'II. Valeurs', 90, [0.146, 0.237, 0.392, 0.426], 'Valeurs remarquables de cos et sin')
_fig('Chapitre 7 : Cercle trigonométrique et angles associés', 'III. Angles associés', 90, [0.09, 0.48, 0.448, 0.84], 'Angles associés : π − α, π + α, −α, π/2 − α')
_fig('Chapitre 7 : Formules trigonométriques et équations', 'I. Formules', 90, [0.536, 0.536, 0.926, 0.799], 'Points M(a) et N(b) du cercle trigonométrique')
_fig('Chapitre 7 : Formules trigonométriques et équations', 'III. Équations', 97, [0.739, 0.765, 0.951, 0.925], 'Solutions d’une équation trigonométrique sur le cercle')
_fig('Chapitre 8 : Produit scalaire et applications', 'I. Définitions', 102, [0.296, 0.116, 0.502, 0.245], 'Projection orthogonale et produit scalaire')
_fig('Chapitre 8 : Produit scalaire et applications', 'III. Relations', 103, [0.552, 0.748, 0.909, 0.886], 'Triangle rectangle et hauteur')
_fig('Chapitre 9 : Étude et représentation de fonctions', 'I. Plan', 114, [0.057, 0.764, 0.484, 0.867], 'Tableau de variation d’une fonction polynôme')
_fig('Chapitre 9 : Étude et représentation de fonctions', 'I. Plan', 114, [0.518, 0.042, 0.892, 0.306], 'Courbe correspondante')
_fig('Chapitre 9 : Étude et représentation de fonctions', 'II. Courbes déduites', 115, [0.639, 0.431, 0.834, 0.624], 'Courbe de |f| déduite de celle de f')
_fig('Chapitre 9 : Étude et représentation de fonctions', 'II. Courbes déduites', 116, [0.058, 0.288, 0.344, 0.483], 'Courbe de x ↦ f(x + a) + b : translation')
_fig('Chapitre 9 : Étude et représentation de fonctions', 'III. Fonctions trigonométriques', 123, [0.064, 0.538, 0.494, 0.624], 'Tableau de variation de sin sur [0 ; π]')
_fig('Chapitre 9 : Étude et représentation de fonctions', 'III. Fonctions trigonométriques', 123, [0.064, 0.643, 0.503, 0.87], 'Courbe de la fonction sinus')
_fig('Chapitre 9 : Étude et représentation de fonctions', 'III. Fonctions trigonométriques', 124, [0.056, 0.057, 0.475, 0.275], 'Courbe de la fonction tangente')
_fig('Chapitre 10 : Suites — généralités, arithmétiques et géométriques', 'I. Généralités', 131, [0.514, 0.231, 0.733, 0.432], 'Représentation d’une suite uₙ = f(n)')
_fig('Chapitre 10 : Suites — généralités, arithmétiques et géométriques', 'I. Généralités', 132, [0.058, 0.052, 0.363, 0.248], 'Représentation d’une suite récurrente uₙ₊₁ = f(uₙ)')
_fig('Chapitre 10 : Raisonnement par récurrence et limites de suites', 'II. Limites', 149, [0.655, 0.492, 0.977, 0.685], 'Suite récurrente convergente vers le point fixe')
_fig('Chapitre 11 : Isométries du plan', 'II. Translations', 160, [0.546, 0.486, 0.92, 0.687], 'Translation de vecteur u⃗ + v⃗')
_fig('Chapitre 11 : Isométries du plan', 'III. Symétries', 161, [0.167, 0.51, 0.373, 0.651], 'Symétrie orthogonale d’axe Δ')
_fig('Chapitre 11 : Rotations, homothéties et applications', 'I. Rotation', 163, [0.127, 0.662, 0.411, 0.857], 'Rotation : composée de deux symétries d’axes sécants')
_fig('Chapitre 12 : Vecteurs et géométrie dans l’espace', 'I. Vecteurs', 172, [0.533, 0.121, 0.861, 0.314], 'Vecteurs de l’espace')
_fig('Chapitre 12 : Vecteurs et géométrie dans l’espace', 'II. Repère', 174, [0.567, 0.518, 0.841, 0.723], 'Coordonnées d’un point dans un repère de l’espace')
_fig('Chapitre 12 : Vecteurs et géométrie dans l’espace', 'III. Droites et plans', 181, [0.452, 0.545, 0.867, 0.658], 'Positions relatives de deux droites de l’espace')
_fig('Chapitre 13 : Dénombrement', 'I. Ensembles', 192, [0.577, 0.264, 0.873, 0.402], 'Diagramme de Venn')
_fig('Chapitre 13 : Dénombrement', 'III. Combinaisons', 198, [0.066, 0.055, 0.465, 0.426], 'Triangle de Pascal')
_fig('Chapitre 14 : Échantillonnage et intervalle de fluctuation', 'I. Échantillon', 203, [0.521, 0.305, 0.942, 0.542], 'Fréquences observées sur des échantillons')
_fig('Chapitre 14 : Échantillonnage et intervalle de fluctuation', 'II. Intervalle de fluctuation', 202, [0.515, 0.667, 0.942, 0.771], 'Intervalle de fluctuation au seuil de 95 %')
_fig('Chapitre 15 : Probabilités', 'IV. Probabilité conditionnelle', 208, [0.152, 0.408, 0.399, 0.581], 'Arbre pondéré')
