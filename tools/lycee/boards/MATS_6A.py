# سبورة كاملة لكل درس من كتاب الرياضيات 6A
BOARDS = {}

def B(t, sit, sections, retenir, apps, first="Situation de départ"):
    L = [{"h": first, "lines": [sit]}] if sit else []
    for h, lines in sections: L.append({"h": h, "lines": lines})
    if retenir: L.append({"h": "À retenir", "lines": retenir})
    for i, (q, a) in enumerate(apps, 1): L.append({"h": f"Application {i}", "lines": [q, "Solution : " + a]})
    BOARDS[t] = L

B("Chapitre 1 : Équations du premier et du second degré",
 "Un terrain rectangulaire a une longueur qui dépasse sa largeur de 5 m et une aire de 84 m². Quelles sont ses dimensions ?",
 [("I. Premier degré", [
   "ax + b = 0 (a ≠ 0) ⇔ x = −b/a : changer un terme de membre = changer son signe.",
   "Équation-produit : A × B = 0 ⇔ A = 0 ou B = 0."]),
  ("II. Second degré : ax² + bx + c = 0 (a ≠ 0)", [
   "Discriminant Δ = b² − 4ac.",
   "Δ > 0 : deux solutions x = (−b − √Δ)/2a et x = (−b + √Δ)/2a.",
   "Δ = 0 : une solution double x = −b/2a.",
   "Δ < 0 : pas de solution réelle.",
   "Racines évidentes : a + b + c = 0 ⇒ 1 et c/a ; a − b + c = 0 ⇒ −1 et −c/a."])],
 ["Δ = b² − 4ac ; x = (−b ± √Δ)/2a.",
  "a + b + c = 0 ⇒ racines 1 et c/a."],
 [("Résoudre la situation de départ.", "x(x + 5) = 84 ⇒ x² + 5x − 84 = 0 ; Δ = 25 + 336 = 361 ; x = (−5 + 19)/2 = 7 : 7 m sur 12 m."),
  ("Résoudre 2x² − 7x + 5 = 0.", "a + b + c = 0 ⇒ x = 1 ou x = 5/2."),
  ("Résoudre x² + x + 1 = 0.", "Δ = 1 − 4 = −3 < 0 : pas de solution.")])

B("Chapitre 1 : Inéquations du premier et du second degré",
 "Pour quelles quantités x le bénéfice B(x) = −x² + 12x − 20 est-il positif ?",
 [("I. Inéquations du premier degré", [
   "On isole x ; diviser par un nombre négatif change le sens.",
   "Signe de ax + b : signe de −a à gauche de −b/a, 0 en −b/a, signe de a à droite.",
   "Intervalles : a ≤ x ≤ b ⇔ x ∈ [a ; b] ; a < x < b ⇔ x ∈ ]a ; b[."]),
  ("II. Signe du trinôme ax² + bx + c", [
   "Δ < 0 : signe de a pour tout x.",
   "Δ = 0 : signe de a, nul en −b/2a.",
   "Δ > 0 : signe de a « à l’extérieur » des racines, signe contraire entre les racines.",
   "Résoudre une inéquation : tableau de signes puis choix des intervalles."])],
 ["Diviser par un négatif : changer le sens.",
  "Trinôme : signe de a à l’extérieur des racines."],
 [("Résoudre la situation de départ.", "racines 2 et 10 ; a < 0 : B(x) ≥ 0 pour x ∈ [2 ; 10]."),
  ("Résoudre −3x + 6 > 0.", "x < 2 : S = ]−∞ ; 2[."),
  ("Résoudre x² − 5x + 6 ≤ 0.", "racines 2 et 3 ; S = [2 ; 3].")])

B("Chapitre 1 : Systèmes d’équations et d’inéquations",
 "Au marché, 2 kg de tomates et 3 kg d’oignons coûtent 260 MRU ; 1 kg de tomates et 2 kg d’oignons coûtent 150 MRU. Quel est le prix au kilo ?",
 [("I. Systèmes de deux équations", [
   "Substitution : isoler une inconnue et la remplacer dans l’autre équation.",
   "Combinaison : rendre les coefficients d’une inconnue opposés puis additionner.",
   "Cramer : Δ = ab’ − a’b ; x = Δx/Δ ; y = Δy/Δ (Δ ≠ 0).",
   "Graphique : intersection de deux droites."]),
  ("II. Systèmes d’inéquations", [
   "Chaque inéquation ax + by + c ≥ 0 définit un demi-plan (tester un point, souvent O).",
   "La région solution est l’intersection des demi-plans."])],
 ["Δ = ab’ − a’b ; x = Δx/Δ ; y = Δy/Δ.",
  "Inéquations : demi-plans, région commune."],
 [("Résoudre la situation de départ.", "2t + 3o = 260 ; t + 2o = 150 ⇒ t = 150 − 2o ; 300 − 4o + 3o = 260 ⇒ o = 40 ; t = 70 MRU."),
  ("Résoudre par Cramer : x + y = 5 ; 2x − y = 1.", "Δ = −1 − 2 = −3 ; Δx = −5 − 1 = −6 ; Δy = 1 − 10 = −9 ⇒ x = 2 ; y = 3."),
  ("Le point (1 ; 1) est-il solution du système x + y ≤ 4 ; x − y ≥ 0 ?", "1 + 1 = 2 ≤ 4 et 0 ≥ 0 : oui.")])

B("Chapitre 1 : Exercices (équations, inéquations, systèmes)",
 None,
 [("Méthode", [
   "1) Choisir l’inconnue et l’écrire clairement.",
   "2) Traduire l’énoncé en équation, inéquation ou système.",
   "3) Résoudre ; rejeter les solutions sans sens (négatives…).",
   "4) Vérifier et conclure par une phrase."])],
 None,
 [("La somme de deux nombres est 30 et leur produit 221. Quels sont ces nombres ?", "x² − 30x + 221 = 0 ; Δ = 900 − 884 = 16 ⇒ 13 et 17."),
  ("Un commerçant vend un article 1 200 MRU et réalise un bénéfice d’au moins 20 % du prix d’achat. Prix d’achat maximal ?", "1,2a ≤ 1 200 ⇒ a ≤ 1 000 MRU."),
  ("Dans une classe de 35 élèves, il y a 5 filles de plus que de garçons. Combien de filles ?", "g + (g + 5) = 35 ⇒ g = 15 ; 20 filles.")])

B("Chapitre 2 : Généralités, domaine de définition, limites et asymptotes",
 "Que devient f(x) = (2x + 1)/(x − 3) quand x devient très grand ou s’approche de 3 ?",
 [("I. Domaine de définition", [
   "Polynôme : ℝ ; fraction rationnelle : dénominateur ≠ 0 ; racine : radicande ≥ 0."]),
  ("II. Limites", [
   "En ±∞, un polynôme (ou une fraction rationnelle) a la limite de son terme de plus haut degré (ou du quotient de ces termes).",
   "l/0⁺ = ±∞ et l/0⁻ = ∓∞ selon le signe de l (l ≠ 0).",
   "Formes indéterminées : ∞ − ∞ ; 0 × ∞ ; ∞/∞ ; 0/0 : factoriser ou simplifier."]),
  ("III. Asymptotes", [
   "lim (x→a) f(x) = ±∞ : asymptote verticale x = a.",
   "lim (x→±∞) f(x) = b : asymptote horizontale y = b."])],
 ["En ±∞ : terme de plus haut degré.",
  "Asymptote verticale x = a ; horizontale y = b."],
 [("Limites de f(x) = (2x + 1)/(x − 3) en +∞ et en 3⁺.", "en +∞ : 2x/x = 2 ; en 3⁺ : 7/0⁺ = +∞ ; asymptotes y = 2 et x = 3."),
  ("Domaine de g(x) = √(4 − x) et de h(x) = 1/(x² − 1).", "Dg = ]−∞ ; 4] ; Dh = ℝ \\ {−1 ; 1}."),
  ("Calculer lim (x→1) (x² − 1)/(x − 1).", "(x − 1)(x + 1)/(x − 1) = x + 1 → 2.")])

B("Chapitre 2 : Branches infinies",
 "Quand x → +∞, la courbe de f(x) = x + 1/x se rapproche d’une droite. Laquelle, et comment le prouver ?",
 [("I. Asymptote oblique", [
   "Si lim f(x)/x = a ≠ 0 et lim (f(x) − ax) = b (finis) : la droite y = ax + b est asymptote oblique.",
   "Équivalent : lim [f(x) − (ax + b)] = 0.",
   "Position : signe de f(x) − (ax + b)."]),
  ("II. Branches paraboliques", [
   "lim f(x)/x = 0 : branche parabolique de direction (Ox) (ex. √x).",
   "lim f(x)/x = ±∞ : branche parabolique de direction (Oy) (ex. x²).",
   "lim f(x)/x = a et lim (f(x) − ax) = ±∞ : branche parabolique de direction y = ax."])],
 ["Oblique : f(x) − (ax + b) → 0.",
  "f(x)/x → 0 : direction (Ox) ; → ±∞ : direction (Oy)."],
 [("Montrer que y = x est asymptote à f(x) = x + 1/x en +∞ ; position ?", "f(x) − x = 1/x → 0 ; 1/x > 0 : courbe au-dessus pour x > 0."),
  ("Nature de la branche infinie de f(x) = x² + 1 en +∞.", "f(x)/x = x + 1/x → +∞ : branche parabolique de direction (Oy)."),
  ("f(x) = (x² + 2x)/(x + 1). Trouver l’asymptote oblique.", "f(x) = x + 1 − 1/(x + 1) ⇒ y = x + 1.")])

B("Chapitre 2 : Dérivation, sens de variation et tangente",
 "Comment savoir, sans tracer la courbe, où une fonction croît et où elle décroît ?",
 [("I. Dérivées usuelles", [
   "(k)’ = 0 ; (x)’ = 1 ; (xⁿ)’ = nxⁿ⁻¹ ; (1/x)’ = −1/x² ; (√x)’ = 1/(2√x)."]),
  ("II. Opérations", [
   "(u + v)’ = u’ + v’ ; (ku)’ = ku’ ; (uv)’ = u’v + uv’ ; (u/v)’ = (u’v − uv’)/v²."]),
  ("III. Applications", [
   "f’ > 0 sur I ⇒ f croissante ; f’ < 0 ⇒ f décroissante.",
   "f’ s’annule en changeant de signe : extremum.",
   "Tangente en x₀ : y = f’(x₀)(x − x₀) + f(x₀)."])],
 ["(xⁿ)’ = nxⁿ⁻¹ ; (u/v)’ = (u’v − uv’)/v².",
  "Signe de f’ ⇒ variations.",
  "Tangente : y = f’(x₀)(x − x₀) + f(x₀)."],
 [("Dériver f(x) = 2x³ − 3x² + 5.", "f’(x) = 6x² − 6x = 6x(x − 1)."),
  ("Variations de f précédente.", "f’ > 0 sur ]−∞ ; 0[ et ]1 ; +∞[, < 0 sur ]0 ; 1[ : maximum f(0) = 5, minimum f(1) = 4."),
  ("Tangente à g(x) = x² au point d’abscisse 2.", "g(2) = 4 ; g’(2) = 4 : y = 4(x − 2) + 4 = 4x − 4.")])

B("Chapitre 2 : Fonction homographique",
 "Le coût moyen de fabrication de x objets est C(x) = (2x + 100)/x. Comment évolue-t-il quand on produit beaucoup ?",
 [("I. Définition", [
   "f(x) = (ax + b)/(cx + d) avec c ≠ 0 et ad − bc ≠ 0.",
   "Df = ℝ \\ {−d/c}."]),
  ("II. Forme réduite et asymptotes", [
   "On écrit f(x) = A + B/(x − α) (division ou identification), α = −d/c, A = a/c.",
   "Asymptotes : x = α (verticale) et y = A (horizontale) ; centre de symétrie Ω(α ; A)."]),
  ("III. Variations", [
   "f’(x) = (ad − bc)/(cx + d)².",
   "ad − bc > 0 (B < 0) : croissante sur chaque intervalle ; ad − bc < 0 (B > 0) : décroissante.",
   "Courbe : hyperbole."])],
 ["f(x) = A + B/(x − α).",
  "Asymptotes x = α et y = A ; centre Ω(α ; A).",
  "Signe de ad − bc ⇒ variations."],
 [("Étudier C(x) = (2x + 100)/x pour x > 0.", "C(x) = 2 + 100/x : décroissante ; tend vers 2 quand x → +∞ (asymptote y = 2)."),
  ("Forme réduite de f(x) = (3x − 1)/(x − 2).", "f(x) = 3 + 5/(x − 2) ; asymptotes x = 2 et y = 3."),
  ("Sens de variation de f précédente.", "ad − bc = −6 + 1 = −5 < 0 : décroissante sur ]−∞ ; 2[ et sur ]2 ; +∞[.")])

B("Chapitre 2 : Exercices (fonctions numériques)",
 None,
 [("Méthode d’étude", [
   "Domaine → limites et asymptotes → dérivée → signe → tableau de variations → courbe.",
   "Optimisation : l’extremum est atteint là où f’ s’annule en changeant de signe.",
   "Vérifier la cohérence de la réponse avec le problème."])],
 None,
 [("Avec 40 m de grillage, on clôture un enclos rectangulaire. Dimensions pour une aire maximale ?", "A(x) = x(20 − x) ; A’(x) = 20 − 2x = 0 ⇒ x = 10 : carré de 10 m (100 m²)."),
  ("Étudier f(x) = x² − 4x + 3 : variations et extremum.", "f’ = 2x − 4 ; décroissante sur ]−∞ ; 2], croissante après ; minimum f(2) = −1."),
  ("Le bénéfice est B(x) = −2x² + 80x − 600. Pour quelle production est-il maximal ?", "B’ = −4x + 80 = 0 ⇒ x = 20 ; B(20) = 200.")])

B("Chapitre 3 : Généralités sur les suites",
 "On empile des cubes : 1 au sommet, puis 3, puis 5… Combien de cubes à la 10ᵉ rangée ? On décrit cette liste par une suite.",
 [("I. Définitions", [
   "Une suite (Uₙ) associe à chaque entier n un nombre Uₙ.",
   "Explicite : Uₙ = f(n) ; par récurrence : U₀ donné et Uₙ₊₁ = g(Uₙ)."]),
  ("II. Sens de variation", [
   "Croissante : Uₙ₊₁ − Uₙ ≥ 0 ; décroissante : Uₙ₊₁ − Uₙ ≤ 0.",
   "Termes positifs : comparer Uₙ₊₁/Uₙ à 1."]),
  ("III. Suites bornées", [
   "Majorée : Uₙ ≤ M ; minorée : Uₙ ≥ m ; bornée : les deux."])],
 ["Explicite Uₙ = f(n) ; récurrente Uₙ₊₁ = g(Uₙ).",
  "Signe de Uₙ₊₁ − Uₙ ⇒ variation."],
 [("Uₙ = 2n + 1 (rangée n + 1). Nombre de cubes à la 10ᵉ rangée ?", "U₉ = 19 cubes."),
  ("U₀ = 2 et Uₙ₊₁ = 3Uₙ − 1. Calculer U₁, U₂, U₃.", "5 ; 14 ; 41."),
  ("Étudier la variation de Uₙ = 1/(n + 1).", "Uₙ₊₁ − Uₙ = −1/((n + 1)(n + 2)) < 0 : décroissante.")])

B("Chapitre 3 : Suites arithmétiques",
 "Un employé gagne 30 000 MRU par mois la première année, puis son salaire augmente de 1 500 MRU chaque année. Quel salaire la 10ᵉ année ?",
 [("I. Définition", [
   "Uₙ₊₁ = Uₙ + r (r : raison constante).",
   "Terme général : Uₙ = U₀ + nr = Uₚ + (n − p)r.",
   "r > 0 : croissante ; r < 0 : décroissante.",
   "a, b, c consécutifs : 2b = a + c."]),
  ("II. Somme de termes", [
   "S = (nombre de termes) × (premier + dernier)/2.",
   "1 + 2 + … + n = n(n + 1)/2."])],
 ["Uₙ = U₀ + nr.",
  "S = N × (premier + dernier)/2."],
 [("Résoudre la situation de départ (U₁ = 30 000).", "U₁₀ = 30 000 + 9 × 1 500 = 43 500 MRU."),
  ("Somme des salaires sur 10 ans.", "S = 10 × (30 000 + 43 500)/2 = 367 500 MRU."),
  ("U₄ = 11 et U₉ = 26. Calculer r et U₀.", "5r = 15 ⇒ r = 3 ; U₀ = 11 − 12 = −1.")])

B("Chapitre 3 : Suites géométriques",
 "On place 100 000 MRU à 6 % par an avec intérêts composés. Quel capital après 5 ans ?",
 [("I. Définition", [
   "Uₙ₊₁ = q × Uₙ (q : raison).",
   "Uₙ = U₀ × qⁿ = Uₚ × qⁿ⁻ᵖ.",
   "U₀ > 0 : q > 1 croissante ; 0 < q < 1 décroissante.",
   "Augmentation de t % : raison q = 1 + t/100."]),
  ("II. Somme de termes", [
   "S = premier terme × (1 − q^(nombre de termes))/(1 − q) (q ≠ 1)."]),
  ("III. Suite auxiliaire", [
   "Pour Uₙ₊₁ = aUₙ + b, on pose Vₙ = Uₙ − l avec l = al + b : (Vₙ) est géométrique de raison a."])],
 ["Uₙ = U₀qⁿ.",
  "S = premier × (1 − q^N)/(1 − q).",
  "+t % : q = 1 + t/100."],
 [("Résoudre la situation de départ.", "C₅ = 100 000 × 1,06⁵ ≈ 133 823 MRU."),
  ("U₀ = 3, q = 2. Calculer U₅ et U₀ + … + U₅.", "U₅ = 96 ; S = 3(1 − 2⁶)/(1 − 2) = 189."),
  ("Uₙ₊₁ = 0,5Uₙ + 4, U₀ = 2. Montrer que Vₙ = Uₙ − 8 est géométrique.", "Vₙ₊₁ = 0,5Uₙ + 4 − 8 = 0,5(Uₙ − 8) = 0,5Vₙ : raison 0,5.")])

B("Chapitre 3 : Limites et convergence des suites",
 "Dans la suite précédente, Uₙ se rapproche-t-elle d’une valeur quand n devient très grand ?",
 [("I. Limites de référence", [
   "nᵏ → +∞ ; √n → +∞ ; 1/nᵏ → 0 ; 1/√n → 0.",
   "qⁿ : → 0 si −1 < q < 1 ; → +∞ si q > 1."]),
  ("II. Convergence", [
   "Convergente : limite réelle ; divergente : sinon.",
   "Forme indéterminée : factoriser par le terme dominant.",
   "Gendarmes : Vₙ ≤ Uₙ ≤ Wₙ et Vₙ, Wₙ → l ⇒ Uₙ → l."])],
 ["|q| < 1 ⇒ qⁿ → 0.",
  "Factoriser par le terme dominant.",
  "Théorème des gendarmes."],
 [("Limite de Uₙ = 8 − 6 × 0,5ⁿ.", "0,5ⁿ → 0 ⇒ Uₙ → 8."),
  ("Limite de Uₙ = (3n² + 1)/(n² + 2).", "Uₙ → 3."),
  ("Limite de Uₙ = (−1)ⁿ/n.", "−1/n ≤ Uₙ ≤ 1/n ⇒ Uₙ → 0 (gendarmes).")])

B("Chapitre 3 : Exercices (suites numériques)",
 None,
 [("Reconnaître le modèle", [
   "Augmentation d’une quantité fixe ⇒ suite arithmétique.",
   "Augmentation de t % ⇒ suite géométrique de raison 1 + t/100.",
   "Uₙ₊₁ = aUₙ + b ⇒ suite auxiliaire Vₙ = Uₙ − l."])],
 None,
 [("Une ville de 50 000 habitants augmente de 3 % par an. Population dans 10 ans ?", "50 000 × 1,03¹⁰ ≈ 67 196 habitants."),
  ("Un loyer mensuel de 20 000 MRU augmente de 500 MRU chaque année. Total payé en 6 ans ?", "loyers mensuels de 20 000 à 22 500 ; somme = 6 × (20 000 + 22 500)/2 = 127 500 ; × 12 mois = 1 530 000 MRU."),
  ("Un lac contient 1 000 poissons ; chaque année 20 % disparaissent et on en ajoute 100. Écrire Uₙ₊₁ et trouver la limite.", "Uₙ₊₁ = 0,8Uₙ + 100 ; l = 0,8l + 100 ⇒ l = 500.")])

B("Chapitre 4 : Ensembles, expérience aléatoire et événements",
 "On lance un dé. Comment décrire tous les résultats possibles et des événements comme « obtenir un nombre pair » ?",
 [("I. Ensembles", [
   "card(A) : nombre d’éléments de A.",
   "A ∩ B : éléments communs (« et ») ; A ∪ B : éléments de A ou de B (« ou ») ; Ā : complémentaire (« non »).",
   "card(A ∪ B) = card A + card B − card(A ∩ B)."]),
  ("II. Expérience aléatoire", [
   "Univers Ω : ensemble des issues possibles.",
   "Événement : partie de Ω ; élémentaire : une seule issue.",
   "Impossible : ∅ ; certain : Ω.",
   "Incompatibles : A ∩ B = ∅ ; contraire Ā."])],
 ["Ω : toutes les issues ; événement : partie de Ω.",
  "card(A ∪ B) = card A + card B − card(A ∩ B)."],
 [("Lancer d’un dé : écrire Ω, A « pair », B « supérieur à 4 ».", "Ω = {1, …, 6} ; A = {2 ; 4 ; 6} ; B = {5 ; 6}."),
  ("Écrire A ∩ B, A ∪ B, Ā.", "A ∩ B = {6} ; A ∪ B = {2 ; 4 ; 5 ; 6} ; Ā = {1 ; 3 ; 5}."),
  ("Dans une classe de 30, 18 font du football, 12 du basket, 5 les deux. Combien ne font aucun des deux ?", "card(F ∪ B) = 18 + 12 − 5 = 25 ⇒ 5 élèves.")])

B("Chapitre 4 : Probabilités et équiprobabilité",
 "Dans un sac il y a 3 boules rouges et 5 blanches. Quelle est la chance de tirer une rouge ?",
 [("I. Probabilité", [
   "0 ≤ P(A) ≤ 1 ; P(∅) = 0 ; P(Ω) = 1.",
   "Équiprobabilité : P(A) = nombre de cas favorables / nombre de cas possibles."]),
  ("II. Propriétés", [
   "P(Ā) = 1 − P(A).",
   "P(A ∪ B) = P(A) + P(B) − P(A ∩ B).",
   "Incompatibles : P(A ∪ B) = P(A) + P(B)."])],
 ["P(A) = favorables / possibles.",
  "P(Ā) = 1 − P(A).",
  "P(A ∪ B) = P(A) + P(B) − P(A ∩ B)."],
 [("Résoudre la situation de départ.", "P(R) = 3/8."),
  ("Lancer d’un dé : P(A) et P(A ∪ B) avec A « pair », B « > 4 ».", "P(A) = 1/2 ; P(A ∪ B) = 1/2 + 1/3 − 1/6 = 2/3."),
  ("P(A) = 0,35. Calculer P(Ā).", "0,65.")])

B("Chapitre 4 : Exercices (dénombrement et probabilités)",
 None,
 [("Outils", [
   "Arbre : on multiplie les nombres de choix à chaque étape.",
   "Diagramme de Venn : partir de l’intersection.",
   "Tableau à double entrée : lire les effectifs, diviser par le total."])],
 None,
 [("On lance deux pièces. Probabilité d’obtenir au moins une face ?", "Ω = {PP, PF, FP, FF} ; P = 3/4."),
  ("Un code de 3 chiffres (0 à 9). Combien de codes ? Probabilité de trouver le bon au hasard ?", "10³ = 1 000 ; P = 1/1 000."),
  ("Tableau : 20 garçons (12 externes), 15 filles (9 externes). Probabilité qu’un élève choisi soit une fille externe ?", "9/35.")])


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


_fig('Chapitre 1 : Systèmes d’équations et d’inéquations', 'I. Systèmes de deux', 20, [0.655, 0.095, 0.903, 0.432], 'Résolution graphique : les droites D1 et D2 se coupent en M(2 ; 6)')
_fig('Chapitre 1 : Systèmes d’équations et d’inéquations', 'II. Systèmes d’inéquations', 20, [0.341, 0.652, 0.837, 0.908], 'Région solution d’un système d’inéquations')
_fig('Chapitre 2 : Branches infinies', 'I. Asymptote oblique', 32, [0.127, 0.534, 0.867, 0.934], 'f(x) = x + 1/x et son asymptote oblique y = x')
_fig('Chapitre 2 : Branches infinies', 'II. Branches', 33, [0.11, 0.421, 0.888, 0.814], 'Branche parabolique de direction (Ox) : f(x) = √x')
_fig('Chapitre 2 : Branches infinies', 'II. Branches', 34, [0.141, 0.43, 0.881, 0.822], 'Branche parabolique de direction (Oy) : f(x) = x²')
_fig('Chapitre 2 : Fonction homographique', 'II. Forme réduite', 38, [0.05, 0.14, 0.88, 0.43], 'Courbes de la fonction homographique : B < 0 et B > 0')
_fig('Chapitre 2 : Fonction homographique', 'III. Variations', 37, [0.123, 0.786, 0.894, 0.892], 'Tableaux de variation suivant le signe de B')
_fig('Chapitre 2 : Fonction homographique', 'III. Variations', 41, [0.134, 0.243, 0.883, 0.653], 'Exemple : courbe de f(x) = (2x − 3)/(x + 1) et ses asymptotes')


# ── أسطر ناقصة مقارنة بخلاصة الكتاب (مراجعة مختص الرياضيات) ──
def _addl(t, h, lines):
    s = next(s for s in BOARDS[t] if s["h"].startswith(h) and s.get("lines"))
    s["lines"] = s["lines"] + lines


_addl("Chapitre 1 : Équations du premier et du second degré", "II. Second degré", ["Somme des racines S = −b/a ; produit P = c/a ; deux nombres de somme S et de produit P sont solutions de X² − SX + P = 0."])
_addl("Chapitre 2 : Fonction homographique", "II. Forme réduite", ["B = (bc − ad)/c² (B ≠ 0)."])
_addl("Chapitre 3 : Suites arithmétiques", "II. Somme", ["U₀ + U₁ + … + Uₙ = (n + 1)(U₀ + Uₙ)/2.", "Somme des n premiers nombres impairs : 1 + 3 + … + (2n − 1) = n² (ex. 1 + 3 + … + 99 = 2500)."])
_addl("Chapitre 3 : Suites géométriques", "I. Définition", ["Pour U₀ < 0, c’est l’inverse : q > 1 décroissante, 0 < q < 1 croissante."])
_addl("Chapitre 3 : Suites géométriques", "II. Somme", ["1 + q + … + qⁿ = (1 − qⁿ⁺¹)/(1 − q) ; U₀ + … + Uₙ = U₀(1 − qⁿ⁺¹)/(1 − q)."])
_addl("Chapitre 3 : Généralités sur les suites", "II. Sens", ["Constante : Uₙ₊₁ = Uₙ pour tout n."])
