# سبورة كاملة لكل درس من كتاب الرياضيات 5C
BOARDS = {}

BOARDS["Chapitre 1 : Calcul dans ℝ"] = [
 {"h": "Situation de départ", "lines": ["Le nombre 1/(√3 − 1) est-il plus grand ou plus petit que 1,5 ? Pour comparer, on apprend à transformer les écritures et à manipuler l’ordre."]},
 {"h": "I. Ensembles de nombres", "lines": [
  "ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ.",
  "ℚ : nombres de la forme a/b (a ∈ ℤ, b ∈ ℕ*) ; √2, π sont irrationnels."]},
 {"h": "II. Puissances et racines carrées", "lines": [
  "aⁿ × aᵐ = aⁿ⁺ᵐ ; aⁿ/aᵐ = aⁿ⁻ᵐ ; (aⁿ)ᵐ = aⁿᵐ ; (ab)ⁿ = aⁿbⁿ ; a⁻ⁿ = 1/aⁿ.",
  "√(ab) = √a × √b (a, b ≥ 0) ; √(a/b) = √a/√b (b > 0) ; √(a²) = |a|.",
  "Expression conjuguée : 1/(√a − √b) = (√a + √b)/(a − b)."]},
 {"h": "III. Intervalles et ordre", "lines": [
  "[a ; b] : a ≤ x ≤ b ; ]a ; b[ : a < x < b ; [a ; +∞[ : x ≥ a.",
  "a ≤ b ⇒ a + c ≤ b + c ; si c > 0 : ac ≤ bc ; si c < 0 : ac ≥ bc.",
  "0 < a ≤ b ⇒ 1/a ≥ 1/b et a² ≤ b² et √a ≤ √b."]},
 {"h": "IV. Valeur absolue", "lines": [
  "|x| = x si x ≥ 0 ; |x| = −x si x < 0 ; |x − a| est la distance de x à a.",
  "|x − a| ≤ r ⇔ a − r ≤ x ≤ a + r ⇔ x ∈ [a − r ; a + r].",
  "|ab| = |a| × |b| ; |a + b| ≤ |a| + |b|.",
  "Encadrement et valeur approchée : si a ≤ x ≤ b, alors (a + b)/2 est une valeur approchée de x à (b − a)/2 près."]},
 {"h": "À retenir", "lines": [
  "√(a²) = |a| ; multiplier par le conjugué.",
  "Multiplier par un négatif change le sens de l’inégalité.",
  "|x − a| ≤ r ⇔ x ∈ [a − r ; a + r]."]},
 {"h": "Application 1", "lines": [
  "Écrire sans radical au dénominateur A = 1/(√3 − 1), puis comparer A à 1,5.",
  "Solution : A = (√3 + 1)/2 ≈ 1,366 < 1,5."]},
 {"h": "Application 2", "lines": [
  "Simplifier B = √50 − 3√8 + √18.",
  "Solution : 5√2 − 6√2 + 3√2 = 2√2."]},
 {"h": "Application 3", "lines": [
  "Résoudre |2x − 3| ≤ 5.",
  "Solution : −5 ≤ 2x − 3 ≤ 5 ⇔ −1 ≤ x ≤ 4 : S = [−1 ; 4]."]},
]

BOARDS["Chapitre 2 : Polynômes"] = [
 {"h": "Situation de départ", "lines": ["Comment écrire x⁴ + 4 comme produit de deux polynômes du second degré ? On utilise les identités et la factorisation."]},
 {"h": "I. Définitions", "lines": [
  "Polynôme : P(x) = aₙxⁿ + … + a₁x + a₀ ; si aₙ ≠ 0, deg P = n.",
  "Deux polynômes sont égaux ⇔ ils ont les mêmes coefficients.",
  "Somme, produit : deg(PQ) = deg P + deg Q."]},
 {"h": "II. Racines et factorisation", "lines": [
  "a est racine de P si P(a) = 0.",
  "P(a) = 0 ⇔ P(x) = (x − a)Q(x) ; on trouve Q par identification ou par division.",
  "Identités : a² − b² = (a − b)(a + b) ; a³ − b³ = (a − b)(a² + ab + b²) ; a³ + b³ = (a + b)(a² − ab + b²)."]},
 {"h": "III. Trinôme du second degré", "lines": [
  "Forme canonique : ax² + bx + c = a[(x + b/2a)² − Δ/4a²], Δ = b² − 4ac.",
  "Δ > 0 : deux racines (−b ± √Δ)/2a ; Δ = 0 : racine double −b/2a ; Δ < 0 : pas de racine.",
  "Signe : celui de a à l’extérieur des racines."]},
 {"h": "À retenir", "lines": [
  "P(a) = 0 ⇔ (x − a) divise P.",
  "Δ = b² − 4ac ; forme canonique."]},
 {"h": "Application 1", "lines": [
  "Factoriser x⁴ + 4.",
  "Solution : x⁴ + 4x² + 4 − 4x² = (x² + 2)² − (2x)² = (x² − 2x + 2)(x² + 2x + 2)."]},
 {"h": "Application 2", "lines": [
  "P(x) = x³ − 7x + 6. Vérifier que P(1) = 0 et factoriser P.",
  "Solution : P(1) = 0 ; P(x) = (x − 1)(x² + x − 6) = (x − 1)(x − 2)(x + 3)."]},
 {"h": "Application 3", "lines": [
  "Déterminer a, b, c pour que x³ − 1 = (x − 1)(ax² + bx + c).",
  "Solution : développer : ax³ + (b − a)x² + (c − b)x − c ⇒ a = 1 ; b = 1 ; c = 1."]},
]

BOARDS["Chapitre 2 (suite) : Courbes algébriques du second degré"] = [
 {"h": "Situation de départ", "lines": ["Quelle est la nature de la courbe d’équation x² + y² − 2x + 4y − 20 = 0 ? On transforme l’équation pour reconnaître une courbe connue."]},
 {"h": "I. Définition", "lines": [
  "Courbe algébrique du second degré (conique) : ensemble des M(x ; y) tels que ax² + by² + cx + dy + e = 0 (a ou b non nul).",
  "Coniques dégénérées : vide, un point, une droite, deux droites.",
  "Coniques propres : cercle, parabole, ellipse, hyperbole."]},
 {"h": "II. Reconnaître la courbe", "lines": [
  "On fait apparaître des carrés (forme canonique) en x et en y.",
  "(x − x₀)² + (y − y₀)² = r² : cercle de centre Ω(x₀ ; y₀), de rayon r.",
  "(y − y₀)² = 2p(x − x₀) ou (x − x₀)² = 2p(y − y₀) : parabole de sommet Ω(x₀ ; y₀).",
  "(x − x₀)²/α² + (y − y₀)²/β² = 1 : ellipse de centre Ω.",
  "(x − x₀)²/α² − (y − y₀)²/β² = ±1 : hyperbole de centre Ω.",
  "Changement de repère : X = x − x₀ ; Y = y − y₀ (nouvelle origine Ω)."]},
 {"h": "À retenir", "lines": [
  "Compléter les carrés puis comparer aux formes de référence.",
  "Cercle : (x − x₀)² + (y − y₀)² = r²."]},
 {"h": "Application 1", "lines": [
  "Nature de x² + y² − 2x + 4y − 20 = 0.",
  "Solution : (x − 1)² + (y + 2)² = 25 : cercle de centre Ω(1 ; −2), de rayon 5."]},
 {"h": "Application 2", "lines": [
  "Nature de 2y² + 12y − x + 19 = 0.",
  "Solution : 2(y + 3)² − 18 − x + 19 = 0 ⇒ (y + 3)² = (1/2)(x − 1) : parabole de sommet Ω(1 ; −3)."]},
 {"h": "Application 3", "lines": [
  "Nature de 4x² − y² = 0 et de x² + y² + 1 = 0.",
  "Solution : (2x − y)(2x + y) = 0 : deux droites y = 2x et y = −2x ; x² + y² = −1 : ensemble vide."]},
]

BOARDS["Chapitre 3 : Calcul vectoriel"] = [
 {"h": "Situation de départ", "lines": ["Comment montrer que trois points sont alignés ou que deux droites sont parallèles sans mesurer ? On utilise les vecteurs."]},
 {"h": "I. Vecteurs", "lines": [
  "Vecteur AB→ : direction, sens, longueur.",
  "Relation de Chasles : AB→ + BC→ = AC→.",
  "Règle du parallélogramme : ABDC parallélogramme ⇔ AB→ + AC→ = AD→.",
  "Produit par un réel k : même direction, sens selon le signe de k, longueur |k| × AB."]},
 {"h": "II. Colinéarité", "lines": [
  "u→ et v→ colinéaires ⇔ il existe k tel que v→ = ku→.",
  "A, B, C alignés ⇔ AB→ et AC→ colinéaires.",
  "(AB) // (CD) ⇔ AB→ et CD→ colinéaires.",
  "I milieu de [AB] ⇔ IA→ + IB→ = 0→ ⇔ MA→ + MB→ = 2MI→ pour tout M."]},
 {"h": "III. Coordonnées", "lines": [
  "Dans un repère : AB→(x_B − x_A ; y_B − y_A).",
  "u→(x ; y) et v→(x’ ; y’) colinéaires ⇔ det(u→ ; v→) = xy’ − x’y = 0.",
  "Base : deux vecteurs non colinéaires ; tout vecteur s’écrit w→ = au→ + bv→."]},
 {"h": "À retenir", "lines": [
  "Chasles : AB→ + BC→ = AC→.",
  "Colinéaires ⇔ xy’ − x’y = 0."]},
 {"h": "Application 1", "lines": [
  "A(1 ; 2), B(3 ; 6), C(4 ; 8). A, B, C sont-ils alignés ?",
  "Solution : AB→(2 ; 4), AC→(3 ; 6) : 2 × 6 − 3 × 4 = 0 ⇒ alignés."]},
 {"h": "Application 2", "lines": [
  "ABC triangle, I milieu de [BC]. Montrer que AB→ + AC→ = 2AI→.",
  "Solution : AB→ + AC→ = AI→ + IB→ + AI→ + IC→ = 2AI→ car IB→ + IC→ = 0→."]},
 {"h": "Application 3", "lines": [
  "Pour quelle valeur de m les vecteurs u→(2 ; m) et v→(m ; 8) sont-ils colinéaires ?",
  "Solution : 16 − m² = 0 ⇔ m = 4 ou m = −4."]},
]

BOARDS["Chapitre 4 : Géométrie analytique"] = [
 {"h": "Situation de départ", "lines": ["Avec les coordonnées des sommets d’un triangle, on peut calculer ses côtés, trouver ses droites remarquables et leurs intersections."]},
 {"h": "I. Distance et milieu", "lines": [
  "Milieu de [AB] : I((x_A + x_B)/2 ; (y_A + y_B)/2).",
  "Repère orthonormé : AB = √((x_B − x_A)² + (y_B − y_A)²)."]},
 {"h": "II. Équations de droites", "lines": [
  "Équation cartésienne : ax + by + c = 0 ; vecteur directeur u→(−b ; a).",
  "Équation réduite : y = mx + p (m : coefficient directeur) ou x = k (droite verticale).",
  "m = (y_B − y_A)/(x_B − x_A).",
  "Représentation paramétrique : x = x_A + αt ; y = y_A + βt (t ∈ ℝ)."]},
 {"h": "III. Positions relatives", "lines": [
  "D // D’ ⇔ même coefficient directeur (m = m’) ou ab’ − a’b = 0.",
  "D ⊥ D’ (repère orthonormé) ⇔ mm’ = −1 ou aa’ + bb’ = 0.",
  "Intersection : résoudre le système des deux équations."]},
 {"h": "À retenir", "lines": [
  "AB = √((x_B − x_A)² + (y_B − y_A)²).",
  "ax + by + c = 0 ⇒ u→(−b ; a).",
  "Parallèles : m = m’ ; perpendiculaires : mm’ = −1."]},
 {"h": "Application 1", "lines": [
  "A(1 ; 3), B(5 ; 1). Équation de (AB) et coordonnées du milieu I.",
  "Solution : m = −2/4 = −1/2 ; y = −x/2 + 7/2 (soit x + 2y − 7 = 0) ; I(3 ; 2)."]},
 {"h": "Application 2", "lines": [
  "Équation de la médiatrice de [AB] avec A(1 ; 3), B(5 ; 1).",
  "Solution : passe par I(3 ; 2), perpendiculaire (m’ = 2) : y = 2x − 4."]},
 {"h": "Application 3", "lines": [
  "Intersection des droites x + 2y − 7 = 0 et y = 2x − 4.",
  "Solution : x + 4x − 8 − 7 = 0 ⇒ x = 3 ; y = 2 : point (3 ; 2)."]},
]

BOARDS["Chapitre 5 : Équations et systèmes"] = [
 {"h": "Situation de départ", "lines": ["Un rectangle a un périmètre de 34 m et une aire de 60 m². Quelles sont ses dimensions ?"]},
 {"h": "I. Équations du premier degré", "lines": [
  "ax + b = 0 (a ≠ 0) ⇔ x = −b/a.",
  "Équation-produit : AB = 0 ⇔ A = 0 ou B = 0.",
  "Équation-quotient : A/B = 0 ⇔ A = 0 et B ≠ 0."]},
 {"h": "II. Équations du second degré", "lines": [
  "ax² + bx + c = 0 ; Δ = b² − 4ac.",
  "Δ > 0 : x = (−b ± √Δ)/2a ; Δ = 0 : x = −b/2a ; Δ < 0 : aucune solution.",
  "Somme S = −b/a ; produit P = c/a ; deux nombres de somme S et produit P sont solutions de X² − SX + P = 0.",
  "Équation bicarrée ax⁴ + bx² + c = 0 : poser X = x²."]},
 {"h": "III. Systèmes de deux équations", "lines": [
  "Méthodes : substitution, combinaison linéaire, déterminant.",
  "D = ab’ − a’b ≠ 0 : solution unique x = (cb’ − c’b)/D ; y = (ac’ − a’c)/D."]},
 {"h": "À retenir", "lines": [
  "Δ = b² − 4ac.",
  "X² − SX + P = 0.",
  "D = ab’ − a’b."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : x + y = 17 et xy = 60 ⇒ X² − 17X + 60 = 0 ; Δ = 49 ⇒ X = 12 ou 5 : 12 m sur 5 m."]},
 {"h": "Application 2", "lines": [
  "Résoudre x⁴ − 13x² + 36 = 0.",
  "Solution : X² − 13X + 36 = 0 ⇒ X = 4 ou 9 ⇒ x ∈ {−3 ; −2 ; 2 ; 3}."]},
 {"h": "Application 3", "lines": [
  "Résoudre 2x + 3y = 12 ; 5x − 2y = 11.",
  "Solution : D = −4 − 15 = −19 ; x = (−24 − 33)/(−19) = 3 ; y = (22 − 60)/(−19) = 2."]},
]

BOARDS["Chapitre 5 (suite) : Inéquations"] = [
 {"h": "Situation de départ", "lines": ["Pour quelles valeurs de x l’aire x(10 − x) d’un rectangle dépasse-t-elle 21 ? On résout une inéquation du second degré."]},
 {"h": "I. Inéquations du premier degré", "lines": [
  "ax + b > 0 : on isole x ; si on divise par un négatif, on change le sens.",
  "Signe de ax + b : signe de a à droite de −b/a.",
  "Produit ou quotient : tableau de signes (valeur interdite pour un dénominateur)."]},
 {"h": "II. Inéquations du second degré", "lines": [
  "On étudie le signe de ax² + bx + c :",
  "Δ < 0 : signe de a partout ; Δ = 0 : signe de a, nul en −b/2a ; Δ > 0 : signe de a à l’extérieur des racines, signe contraire entre."]},
 {"h": "III. Inéquations à deux inconnues", "lines": [
  "ax + by + c > 0 : demi-plan limité par la droite ax + by + c = 0.",
  "On teste un point (souvent O) pour choisir le demi-plan.",
  "Système : intersection des demi-plans."]},
 {"h": "À retenir", "lines": [
  "Diviser par un négatif : changer le sens.",
  "Trinôme : signe de a à l’extérieur des racines."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ : x(10 − x) > 21.",
  "Solution : −x² + 10x − 21 > 0 ; racines 3 et 7 ; a < 0 : positif entre les racines : S = ]3 ; 7[."]},
 {"h": "Application 2", "lines": [
  "Résoudre (2x − 1)/(x + 3) ≤ 0.",
  "Solution : tableau de signes : S = ]−3 ; 1/2]."]},
 {"h": "Application 3", "lines": [
  "Représenter les points M(x ; y) tels que x + y − 2 ≤ 0 et y ≥ 0 et x ≥ 0.",
  "Solution : triangle de sommets O, (2 ; 0) et (0 ; 2) (O vérifie 0 − 2 ≤ 0)."]},
]

BOARDS["Chapitre 6 : Barycentre"] = [
 {"h": "Situation de départ", "lines": ["Deux enfants de 30 kg et 20 kg s’assoient aux extrémités d’une balançoire de 5 m. Où placer l’axe pour l’équilibre ?"]},
 {"h": "I. Barycentre de deux points", "lines": [
  "Si α + β ≠ 0 : G unique tel que αGA→ + βGB→ = 0→ ; G = bar{(A ; α), (B ; β)}.",
  "AG→ = β/(α + β) AB→.",
  "Si α = β : G milieu de [AB].",
  "Coordonnées : x_G = (αx_A + βx_B)/(α + β) ; y_G = (αy_A + βy_B)/(α + β)."]},
 {"h": "II. Barycentre de trois points", "lines": [
  "Si α + β + γ ≠ 0 : αGA→ + βGB→ + γGC→ = 0→.",
  "Pour tout M : αMA→ + βMB→ + γMC→ = (α + β + γ)MG→.",
  "Associativité : remplacer deux points par leur barycentre partiel affecté de la somme des coefficients.",
  "Isobarycentre de ABC : centre de gravité (intersection des médianes)."]},
 {"h": "III. Lignes de niveau", "lines": [
  "‖αMA→ + βMB→‖ = k ⇔ |α + β| MG = k : cercle de centre G (ou point, ou vide)."]},
 {"h": "À retenir", "lines": [
  "αGA→ + βGB→ = 0→ ; AG→ = β/(α + β) AB→.",
  "Σ αᵢMAᵢ→ = (Σαᵢ)MG→."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ (A : 30 kg, B : 20 kg, AB = 5 m).",
  "Solution : AG→ = 20/50 AB→ ⇒ AG = 2 m du côté de l’enfant de 30 kg."]},
 {"h": "Application 2", "lines": [
  "A(2 ; 1), B(−1 ; 4). Coordonnées de G = bar{(A ; 2), (B ; 1)}.",
  "Solution : x_G = (4 − 1)/3 = 1 ; y_G = (2 + 4)/3 = 2 : G(1 ; 2)."]},
 {"h": "Application 3", "lines": [
  "ABC triangle. Construire G = bar{(A ; 1), (B ; 1), (C ; 2)}.",
  "Solution : I milieu de [AB] = bar{(A ; 1), (B ; 1)} ; G = bar{(I ; 2), (C ; 2)} : G est le milieu de [IC]."]},
]

BOARDS["Chapitre 7 : Angles orientés — Trigonométrie"] = [
 {"h": "Situation de départ", "lines": ["Une roue tourne de 750°. Où se trouve un point de la roue par rapport à sa position de départ ? On utilise le radian et le cercle trigonométrique."]},
 {"h": "I. Radian et cercle trigonométrique", "lines": [
  "π rad = 180° ; α (rad) = α (degrés) × π/180.",
  "Cercle trigonométrique : centre O, rayon 1, sens direct.",
  "Un réel x et x + 2kπ ont le même point image M."]},
 {"h": "II. Angles orientés", "lines": [
  "(u→ ; v→) : mesures θ + 2kπ ; mesure principale dans ]−π ; π].",
  "Chasles : (u→ ; v→) + (v→ ; w→) = (u→ ; w→) [2π] ; (v→ ; u→) = −(u→ ; v→)."]},
 {"h": "III. Cosinus et sinus", "lines": [
  "cos x : abscisse de M ; sin x : ordonnée de M ; tan x = sin x / cos x.",
  "cos²x + sin²x = 1.",
  "Valeurs : cos π/6 = √3/2, sin π/6 = 1/2 ; cos π/4 = sin π/4 = √2/2 ; cos π/3 = 1/2, sin π/3 = √3/2.",
  "Angles associés : cos(−x) = cos x ; sin(−x) = −sin x ; cos(π − x) = −cos x ; sin(π − x) = sin x ; cos(π + x) = −cos x ; sin(π + x) = −sin x ; cos(π/2 − x) = sin x."]},
 {"h": "À retenir", "lines": [
  "π rad = 180°.",
  "cos²x + sin²x = 1.",
  "Chasles pour les angles orientés."]},
 {"h": "Application 1", "lines": [
  "Convertir 750° en radians et donner la mesure principale.",
  "Solution : 750° = 25π/6 = 4π + π/6 ⇒ mesure principale π/6."]},
 {"h": "Application 2", "lines": [
  "Calculer cos(2π/3), sin(5π/4) et cos(−π/6).",
  "Solution : −1/2 ; −√2/2 ; √3/2."]},
 {"h": "Application 3", "lines": [
  "x ∈ ]0 ; π/2[ et cos x = 1/3. Calculer sin x.",
  "Solution : sin²x = 1 − 1/9 = 8/9 ; sin x > 0 ⇒ sin x = 2√2/3."]},
]

BOARDS["Chapitre 8 : Généralités sur les fonctions"] = [
 {"h": "Situation de départ", "lines": ["Un taxi demande 100 MRU de prise en charge plus 50 MRU par km. Le prix est une fonction de la distance : comment l’étudier ?"]},
 {"h": "I. Définitions", "lines": [
  "Une fonction f associe à chaque x de D_f un unique réel f(x) (image) ; x est un antécédent de f(x).",
  "Domaine : dénominateur non nul, expression sous la racine positive ou nulle.",
  "Courbe représentative : ensemble des points M(x ; f(x))."]},
 {"h": "II. Variations et extremums", "lines": [
  "f croissante sur I : a < b ⇒ f(a) ≤ f(b) ; décroissante : a < b ⇒ f(a) ≥ f(b).",
  "Taux de variation : (f(b) − f(a))/(b − a) ; signe positif ⇒ croissante.",
  "Maximum M atteint en a : f(x) ≤ f(a) = M pour tout x de I ; minimum de même.",
  "Tableau de variations."]},
 {"h": "III. Parité et symétries", "lines": [
  "f paire : f(−x) = f(x) : courbe symétrique par rapport à (Oy).",
  "f impaire : f(−x) = −f(x) : symétrique par rapport à O.",
  "Comparaison de fonctions : f ≤ g sur I ⇔ C_f au-dessous de C_g."]},
 {"h": "À retenir", "lines": [
  "Domaine, image, antécédent.",
  "Paire : f(−x) = f(x) ; impaire : f(−x) = −f(x)."]},
 {"h": "Application 1", "lines": [
  "Domaine de f(x) = √(x − 2) et de g(x) = 1/(x² − 9).",
  "Solution : D_f = [2 ; +∞[ ; D_g = ℝ \\ {−3 ; 3}."]},
 {"h": "Application 2", "lines": [
  "Étudier la parité de f(x) = x³ − x et g(x) = x² + 1.",
  "Solution : f(−x) = −x³ + x = −f(x) : impaire ; g(−x) = g(x) : paire."]},
 {"h": "Application 3", "lines": [
  "Montrer que f(x) = 1/x est décroissante sur ]0 ; +∞[.",
  "Solution : 0 < a < b ⇒ f(b) − f(a) = (a − b)/(ab) < 0."]},
]

BOARDS["Chapitre 8 (suite) : Fonctions de référence"] = [
 {"h": "Situation de départ", "lines": ["Les courbes de x², 1/x, √x, |x| servent de modèles : beaucoup d’autres courbes s’en déduisent par translation."]},
 {"h": "I. Fonctions affines", "lines": [
  "f(x) = ax + b : droite ; croissante si a > 0, décroissante si a < 0."]},
 {"h": "II. Fonctions de référence", "lines": [
  "x ↦ x² : paire, décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[ ; parabole de sommet O.",
  "x ↦ 1/x : impaire, décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[ ; hyperbole, asymptotes les axes.",
  "x ↦ √x : définie et croissante sur [0 ; +∞[.",
  "x ↦ |x| : paire ; courbe en V.",
  "x ↦ x³ : impaire, croissante sur ℝ."]},
 {"h": "III. Fonctions associées", "lines": [
  "f(x) = a(x − α)² + β : parabole de sommet S(α ; β), obtenue par translation de vecteur (α ; β) à partir de y = ax².",
  "Trinôme ax² + bx + c : α = −b/2a ; β = f(α) ; si a > 0 minimum β, si a < 0 maximum β.",
  "f(x) = (ax + b)/(cx + d) = α + k/(x − x₀) : hyperbole de centre Ω(x₀ ; α), asymptotes x = x₀ et y = α."]},
 {"h": "À retenir", "lines": [
  "ax² + bx + c : sommet en x = −b/2a.",
  "(ax + b)/(cx + d) : asymptotes x = −d/c et y = a/c."]},
 {"h": "Application 1", "lines": [
  "Tableau de variations de f(x) = 2x² − 8x + 3.",
  "Solution : α = 2 ; f(2) = −5 ; décroissante sur ]−∞ ; 2], croissante sur [2 ; +∞[, minimum −5."]},
 {"h": "Application 2", "lines": [
  "Écrire f(x) = (2x + 1)/(x − 1) sous la forme α + k/(x − 1) et donner les asymptotes.",
  "Solution : f(x) = 2 + 3/(x − 1) ; asymptotes x = 1 et y = 2 ; centre Ω(1 ; 2)."]},
 {"h": "Application 3", "lines": [
  "Résoudre graphiquement puis par calcul x² = 2x + 3.",
  "Solution : intersections de la parabole et de la droite : x² − 2x − 3 = 0 ⇒ x = −1 ou x = 3."]},
]

BOARDS["Chapitre 9 : Produit scalaire"] = [
 {"h": "Situation de départ", "lines": ["Comment savoir, avec les coordonnées seulement, si un triangle est rectangle ? Le produit scalaire répond en un calcul."]},
 {"h": "I. Définitions", "lines": [
  "u→ · v→ = ‖u→‖ × ‖v→‖ × cos(u→ ; v→).",
  "Projection : AB→ · AC→ = AB × AH (même sens) ou −AB × AH (sens contraire), H projeté de C sur (AB).",
  "En repère orthonormé : u→ · v→ = xx’ + yy’ ; ‖u→‖ = √(x² + y²).",
  "u→ ⊥ v→ ⇔ u→ · v→ = 0."]},
 {"h": "II. Propriétés", "lines": [
  "u→ · v→ = v→ · u→ ; u→ · (v→ + w→) = u→ · v→ + u→ · w→.",
  "(u→ + v→)² = u² + 2u→ · v→ + v² ; (u→ − v→)² = u² − 2u→ · v→ + v²."]},
 {"h": "III. Applications", "lines": [
  "Al-Kashi : BC² = AB² + AC² − 2AB × AC × cos Â.",
  "Théorème de la médiane : AB² + AC² = 2AI² + BC²/2.",
  "Vecteur normal n→(a ; b) à la droite ax + by + c = 0.",
  "Cercle de diamètre [AB] : MA→ · MB→ = 0."]},
 {"h": "À retenir", "lines": [
  "u→ · v→ = xx’ + yy’.",
  "Orthogonaux ⇔ produit scalaire nul.",
  "Al-Kashi."]},
 {"h": "Application 1", "lines": [
  "A(1 ; 1), B(4 ; 2), C(0 ; 4). Le triangle ABC est-il rectangle en A ?",
  "Solution : AB→(3 ; 1), AC→(−1 ; 3) : −3 + 3 = 0 ⇒ rectangle en A."]},
 {"h": "Application 2", "lines": [
  "‖u→‖ = 3, ‖v→‖ = 4, (u→ ; v→) = π/3. Calculer u→ · v→ et ‖u→ + v→‖.",
  "Solution : u→ · v→ = 12 × 1/2 = 6 ; ‖u→ + v→‖² = 9 + 12 + 16 = 37 ⇒ √37."]},
 {"h": "Application 3", "lines": [
  "Triangle : AB = 4, AC = 6, Â = 120°. Calculer BC.",
  "Solution : BC² = 16 + 36 − 2 × 4 × 6 × (−1/2) = 76 ⇒ BC = 2√19."]},
]

BOARDS["Chapitre 10 : Transformations géométriques"] = [
 {"h": "Situation de départ", "lines": ["Comment obtenir l’image d’une figure par glissement, demi-tour, pliage ou agrandissement ? Ce sont les transformations du plan."]},
 {"h": "I. Translation", "lines": [
  "t_u→(M) = M’ ⇔ MM’→ = u→.",
  "Coordonnées : x’ = x + a ; y’ = y + b si u→(a ; b).",
  "Conserve longueurs, angles, parallélisme ; l’image d’une droite est une droite parallèle."]},
 {"h": "II. Homothétie", "lines": [
  "h(Ω ; k)(M) = M’ ⇔ ΩM’→ = kΩM→ (k ≠ 0).",
  "M’N’→ = kMN→ ; longueurs × |k| ; aires × k².",
  "k = −1 : symétrie centrale de centre Ω."]},
 {"h": "III. Symétries", "lines": [
  "Symétrie centrale s_O : O milieu de [MM’] ; x’ = 2x_O − x ; y’ = 2y_O − y.",
  "Réflexion d’axe Δ : Δ médiatrice de [MM’].",
  "Elles conservent les distances et les angles géométriques."]},
 {"h": "IV. Rotation", "lines": [
  "r(O ; θ)(M) = M’ ⇔ OM’ = OM et (OM→ ; OM’→) = θ.",
  "Conserve distances, angles orientés, alignement.",
  "Rotation d’angle π : symétrie centrale."]},
 {"h": "À retenir", "lines": [
  "Translation : MM’→ = u→ ; homothétie : ΩM’→ = kΩM→.",
  "Rotation : OM’ = OM et (OM→ ; OM’→) = θ."]},
 {"h": "Application 1", "lines": [
  "A(7 ; 3), u→(2 ; −9). Coordonnées de A’ = t_u→(A).",
  "Solution : A’(9 ; −6)."]},
 {"h": "Application 2", "lines": [
  "Ω(1 ; 2), M(3 ; 5). Image M’ de M par l’homothétie h(Ω ; −2).",
  "Solution : ΩM→(2 ; 3) ⇒ ΩM’→(−4 ; −6) ⇒ M’(−3 ; −4)."]},
 {"h": "Application 3", "lines": [
  "ABCD carré de centre O, sens direct. Image de A, B, C, D par la rotation de centre O et d’angle π/2.",
  "Solution : A ↦ B ; B ↦ C ; C ↦ D ; D ↦ A."]},
]

BOARDS["Chapitre 11 : Arithmétique dans ℕ"] = [
 {"h": "Situation de départ", "lines": ["On veut découper un rectangle de 84 cm sur 60 cm en carrés identiques les plus grands possibles. Quelle taille de carré ?"]},
 {"h": "I. Divisibilité", "lines": [
  "a divise b (b multiple de a) s’il existe k ∈ ℕ tel que b = ka.",
  "Transitivité : a | b et b | c ⇒ a | c.",
  "Si a | b et a | c alors a | (b + c) et a | (b − c).",
  "Critères : par 2, 3, 4, 5, 9, 11."]},
 {"h": "II. Division euclidienne", "lines": [
  "Pour a ∈ ℕ et b ∈ ℕ* : a = bq + r avec 0 ≤ r < b (q et r uniques)."]},
 {"h": "III. Nombres premiers", "lines": [
  "Un nombre premier a exactement deux diviseurs : 1 et lui-même.",
  "Test : n n’est pas premier s’il a un diviseur premier p ≤ √n.",
  "Tout entier ≥ 2 se décompose de façon unique en produit de facteurs premiers."]},
 {"h": "IV. PGCD et PPCM", "lines": [
  "PGCD : produit des facteurs premiers communs avec le plus petit exposant ; ou algorithme d’Euclide.",
  "PPCM : produit de tous les facteurs avec le plus grand exposant.",
  "PGCD(a ; b) × PPCM(a ; b) = a × b ; a et b premiers entre eux si PGCD = 1."]},
 {"h": "À retenir", "lines": [
  "a = bq + r, 0 ≤ r < b.",
  "Euclide : PGCD(a ; b) = PGCD(b ; r).",
  "PGCD × PPCM = ab."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : 84 = 60 × 1 + 24 ; 60 = 24 × 2 + 12 ; 24 = 12 × 2 + 0 ⇒ PGCD = 12 : carrés de 12 cm (7 × 5 = 35 carrés)."]},
 {"h": "Application 2", "lines": [
  "Décomposer 360 et 84 en facteurs premiers ; en déduire PGCD et PPCM.",
  "Solution : 360 = 2³ × 3² × 5 ; 84 = 2² × 3 × 7 ; PGCD = 12 ; PPCM = 2³ × 3² × 5 × 7 = 2 520."]},
 {"h": "Application 3", "lines": [
  "Le nombre 221 est-il premier ?",
  "Solution : √221 ≈ 14,9 ; on teste 2, 3, 5, 7, 11, 13 : 221 = 13 × 17 ⇒ non premier."]},
]

BOARDS["Chapitre 12 : Géométrie dans l’espace"] = [
 {"h": "Situation de départ", "lines": ["Dans un cube, deux arêtes peuvent ne jamais se couper sans être parallèles. Quelles sont les positions possibles de droites et de plans dans l’espace ?"]},
 {"h": "I. Règles de base", "lines": [
  "Par deux points distincts passe une seule droite ; par trois points non alignés passe un seul plan.",
  "Un plan est aussi défini par une droite et un point extérieur, ou deux droites sécantes, ou deux droites parallèles.",
  "Si deux points d’une droite sont dans un plan, toute la droite y est."]},
 {"h": "II. Positions relatives", "lines": [
  "Deux droites : coplanaires (sécantes ou parallèles) ou non coplanaires.",
  "Droite et plan : droite contenue dans le plan, sécante (un point) ou parallèle (aucun point).",
  "Deux plans : parallèles ou sécants suivant une droite."]},
 {"h": "III. Parallélisme et orthogonalité", "lines": [
  "Une droite est parallèle à un plan si elle est parallèle à une droite de ce plan.",
  "Si deux plans sont parallèles, tout plan qui coupe l’un coupe l’autre et les intersections sont parallèles.",
  "Une droite est orthogonale à un plan si elle est orthogonale à deux droites sécantes de ce plan.",
  "Section d’un solide par un plan : on trace les intersections avec chaque face."]},
 {"h": "À retenir", "lines": [
  "Droites non coplanaires : ni sécantes ni parallèles.",
  "D ⊥ plan ⇔ D ⊥ deux droites sécantes du plan."]},
 {"h": "Application 1", "lines": [
  "Dans le cube ABCDEFGH, donner la position relative de (AB) et (CG), puis de (AB) et (HG).",
  "Solution : (AB) et (CG) non coplanaires ; (AB) // (DC) // (HG) ⇒ parallèles."]},
 {"h": "Application 2", "lines": [
  "Dans le cube, la droite (EF) est-elle parallèle au plan (ABC) ?",
  "Solution : (EF) // (AB) contenue dans (ABC) ⇒ (EF) parallèle au plan (ABC)."]},
 {"h": "Application 3", "lines": [
  "Montrer que (AE) est orthogonale au plan (ABC).",
  "Solution : (AE) ⊥ (AB) et (AE) ⊥ (AD), sécantes dans (ABC) ⇒ (AE) ⊥ (ABC)."]},
]

BOARDS["Chapitre 13 : Applications"] = [
 {"h": "Situation de départ", "lines": ["À chaque élève d’une classe on associe sa date de naissance. Deux élèves peuvent-ils avoir la même image ? Chaque date est-elle atteinte ? C’est l’étude des applications."]},
 {"h": "I. Définition", "lines": [
  "Une application f de E dans F associe à chaque élément x de E un unique élément f(x) de F.",
  "f(x) : image de x ; x : antécédent de f(x).",
  "Image directe f(A) ; image réciproque f⁻¹(B)."]},
 {"h": "II. Injection, surjection, bijection", "lines": [
  "Injective : deux éléments distincts ont des images distinctes : f(x) = f(x’) ⇒ x = x’.",
  "Surjective : tout élément de F a au moins un antécédent.",
  "Bijective : injective et surjective ; tout y de F a exactement un antécédent.",
  "Une bijection f admet une réciproque f⁻¹ : F → E, elle aussi bijective."]},
 {"h": "III. Composition", "lines": [
  "g ∘ f : x ↦ g(f(x)).",
  "En général g ∘ f ≠ f ∘ g.",
  "f ∘ f⁻¹ = Id_F ; f⁻¹ ∘ f = Id_E."]},
 {"h": "À retenir", "lines": [
  "Injective : f(x) = f(x’) ⇒ x = x’.",
  "Surjective : tout y a un antécédent.",
  "Bijective ⇔ un unique antécédent pour tout y."]},
 {"h": "Application 1", "lines": [
  "f : ℝ → ℝ, f(x) = 2x + 3. Montrer que f est bijective et donner f⁻¹.",
  "Solution : y = 2x + 3 ⇔ x = (y − 3)/2 : unique antécédent ; f⁻¹(x) = (x − 3)/2."]},
 {"h": "Application 2", "lines": [
  "g : ℝ → ℝ, g(x) = x². g est-elle injective ? surjective ?",
  "Solution : g(−1) = g(1) ⇒ non injective ; −1 n’a pas d’antécédent ⇒ non surjective."]},
 {"h": "Application 3", "lines": [
  "f(x) = x + 1 et g(x) = x². Calculer g ∘ f et f ∘ g.",
  "Solution : (g ∘ f)(x) = (x + 1)² ; (f ∘ g)(x) = x² + 1 : différentes."]},
]

BOARDS["Chapitre 14 : Dénombrement"] = [
 {"h": "Situation de départ", "lines": ["Un restaurant propose 3 entrées, 4 plats et 2 desserts. Combien de menus différents ?"]},
 {"h": "I. Cardinal et principe multiplicatif", "lines": [
  "card(A ∪ B) = card A + card B − card(A ∩ B).",
  "Si un choix se fait en étapes de n₁, n₂, … possibilités : nombre total n₁ × n₂ × …",
  "Arbre de choix et tableau à double entrée."]},
 {"h": "II. Listes et arrangements", "lines": [
  "p-listes (avec répétition) d’un ensemble à n éléments : nᵖ.",
  "Arrangements (ordre, sans répétition) : Aₙᵖ = n(n − 1)…(n − p + 1) = n!/(n − p)!.",
  "Permutations : n! = 1 × 2 × … × n ; 0! = 1."]},
 {"h": "III. Combinaisons", "lines": [
  "Combinaisons (sans ordre, sans répétition) : Cₙᵖ = n!/(p!(n − p)!).",
  "Cₙ⁰ = Cₙⁿ = 1 ; Cₙᵖ = Cₙⁿ⁻ᵖ ; triangle de Pascal : Cₙᵖ + Cₙᵖ⁺¹ = Cₙ₊₁ᵖ⁺¹."]},
 {"h": "À retenir", "lines": [
  "Ordre + répétition : nᵖ.",
  "Ordre sans répétition : Aₙᵖ.",
  "Sans ordre : Cₙᵖ."]},
 {"h": "Application 1", "lines": [
  "Résoudre la situation de départ.",
  "Solution : 3 × 4 × 2 = 24 menus."]},
 {"h": "Application 2", "lines": [
  "Combien de façons de classer 5 coureurs ? De donner les 3 médailles à 8 coureurs ?",
  "Solution : 5! = 120 ; A₈³ = 8 × 7 × 6 = 336."]},
 {"h": "Application 3", "lines": [
  "Combien de groupes de 3 élèves peut-on former dans une classe de 10 ?",
  "Solution : C₁₀³ = 720/6 = 120."]},
]

BOARDS["Chapitre 15 : Statistiques"] = [
 {"h": "Situation de départ", "lines": ["Voici les notes d’un devoir dans une classe. Comment résumer cette série en quelques nombres pour la comparer à une autre classe ?"]},
 {"h": "I. Vocabulaire", "lines": [
  "Population, individu, caractère (qualitatif ou quantitatif discret / continu).",
  "Effectif nᵢ, effectif total N, fréquence fᵢ = nᵢ/N, effectifs cumulés.",
  "Représentations : diagramme en bâtons, histogramme (classes), diagramme circulaire, polygone des effectifs cumulés."]},
 {"h": "II. Paramètres de position", "lines": [
  "Moyenne : x̄ = Σ nᵢxᵢ / N (pour des classes, on prend les centres).",
  "Médiane : partage la série ordonnée en deux parties de même effectif.",
  "Mode : valeur (ou classe) de plus grand effectif.",
  "Quartiles Q₁, Q₃ : 25 % et 75 % des effectifs cumulés."]},
 {"h": "III. Paramètres de dispersion", "lines": [
  "Étendue : plus grande − plus petite valeur.",
  "Variance : V = Σ nᵢxᵢ² / N − x̄² ; écart-type σ = √V.",
  "Écart interquartile : Q₃ − Q₁."]},
 {"h": "À retenir", "lines": [
  "x̄ = Σ nᵢxᵢ / N.",
  "V = Σ nᵢxᵢ²/N − x̄² ; σ = √V."]},
 {"h": "Application 1", "lines": [
  "Notes : 8 (3 élèves), 10 (5), 12 (8), 14 (4). Calculer la moyenne.",
  "Solution : N = 20 ; x̄ = (24 + 50 + 96 + 56)/20 = 226/20 = 11,3."]},
 {"h": "Application 2", "lines": [
  "Pour la même série, calculer la variance et l’écart-type.",
  "Solution : Σ nᵢxᵢ² = 192 + 500 + 1152 + 784 = 2628 ; V = 131,4 − 127,69 = 3,71 ; σ ≈ 1,93."]},
 {"h": "Application 3", "lines": [
  "Déterminer la médiane et le mode de cette série.",
  "Solution : effectifs cumulés 3, 8, 16, 20 : 10ᵉ et 11ᵉ valeurs = 12 ⇒ médiane 12 ; mode 12."]},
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


_fig('Chapitre 3 : Calcul vectoriel', 'II. Colinéarité', 28, [0.555, 0.375, 0.9, 0.493], 'Configuration de Thalès')
_fig('Chapitre 6 : Barycentre', 'I. Barycentre de deux', 58, [0.675, 0.465, 0.87, 0.632], 'Construction du barycentre : méthode du parallélogramme')
_fig('Chapitre 7 : Angles orientés — Trigonométrie', 'III. Cosinus', 73, [0.668, 0.055, 0.885, 0.207], 'cos x et sin x sur le cercle trigonométrique')
_fig('Chapitre 7 : Angles orientés — Trigonométrie', 'III. Cosinus', 73, [0.645, 0.33, 0.885, 0.535], 'Angles associés')
_fig('Chapitre 14 : Dénombrement', 'I. Cardinal', 155, [0.646, 0.773, 0.905, 0.898], 'Diagramme de Venn')
_fig('Chapitre 14 : Dénombrement', 'III. Combinaisons', 162, [0.08, 0.075, 0.7, 0.155], 'Type de tirage et nombre de tirages')

# تثبيت «Interprétation graphique» بعد قسم الأنظمة (مكانه في الكتاب ص 50)
_t = 'Chapitre 5 : Équations et systèmes'
_i = next(k for k, s in enumerate(BOARDS[_t]) if s["h"].startswith('III. Systèmes'))
BOARDS[_t].insert(_i + 1, {"h": "Interprétation graphique", "lines": [
    "Chaque équation est celle d’une droite : droites sécantes → solution unique (le point commun) ; strictement parallèles → aucune solution ; confondues → infinité de solutions."],
    "fig": {"page": 50, "rect": [0.095, 0.6, 0.872, 0.86], "caption": "Solutions d’un système et position de deux droites"}})


# ── أقسام وأسطر ناقصة مقارنة بالكتاب (مراجعة مختص الرياضيات) ──
def _after(t, h, sec):
    """يوضع القسم بعد القسم h وبعد رسومه، أي قبل «À retenir»."""
    secs = BOARDS[t]
    i = next(k for k, s in enumerate(secs) if s["h"].startswith(h))
    j = next(k for k, s in enumerate(secs) if k > i and s["h"].startswith("À retenir"))
    secs.insert(j, sec)


def _addl2(t, h, lines):
    s = next(s for s in BOARDS[t] if s["h"].startswith(h) and s.get("lines"))
    s["lines"] = s["lines"] + lines


_after('Chapitre 7 : Angles orientés — Trigonométrie', "III. Cosinus", {"h": "Équations trigonométriques", "lines": [
    "sin x = a : si a < −1 ou a > 1, pas de solution ; si −1 ≤ a ≤ 1, on cherche α tel que sin α = a et sin x = sin α ⇔ x = α + 2kπ ou x = π − α + 2kπ (k ∈ ℤ).",
    "cos x = a : si −1 ≤ a ≤ 1, on cherche α tel que cos α = a et cos x = cos α ⇔ x = α + 2kπ ou x = −α + 2kπ (k ∈ ℤ).",
    "tan x = tan α ⇔ x = α + kπ (k ∈ ℤ).",
    "Exemple : √3 sin x = 3/2 ⇔ sin x = √3/2 = sin(π/3) ⇔ x = π/3 + 2kπ ou x = 2π/3 + 2kπ ; sin x = π/3 n’a pas de solution car π/3 > 1."]})
_addl2('Chapitre 7 : Angles orientés — Trigonométrie', "I. Radian", ["Grades : z (gr) = 10x/9 si x est en degrés (π rad = 180° = 200 gr)."])
_addl2("Chapitre 3 : Calcul vectoriel", "II. Colinéarité", ["‖ku→‖ = |k| ‖u→‖ ; ‖u→ + v→‖ ≤ ‖u→‖ + ‖v→‖.", "Thalès : si OA′→ = x OA→ et OB′→ = x OB→, alors (AB) // (A′B′) (et réciproquement)."])
_addl2("Chapitre 9 : Produit scalaire", "III. Applications", ["Pour I milieu de [AB] : MA² − MB² = 2MI→ · BA→ ; MA→ · MB→ = MI² − AB²/4."])
_addl2("Chapitre 15 : Statistiques", "II. Paramètres", ["Avec les fréquences : x̄ = f₁x₁ + f₂x₂ + … + fₚxₚ."])
