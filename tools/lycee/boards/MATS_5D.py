# سبورة كاملة لكل درس — MATS_5D (مأخوذة من MATS_5C لتطابق المحتوى)
BOARDS = {'Chapitre 1 : Calcul dans ℝ': [{'h': 'Situation de départ',
                                 'lines': ['Le nombre 1/(√3 − 1) est-il plus grand ou plus petit que 1,5 ? Pour comparer, on apprend à transformer les écritures et à manipuler l’ordre.']},
                                {'h': 'I. Ensembles de nombres', 'lines': ['ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ.', 'ℚ : nombres de la forme a/b (a ∈ ℤ, b ∈ ℕ*) ; √2, π sont irrationnels.']},
                                {'h': 'II. Puissances et racines carrées',
                                 'lines': ['aⁿ × aᵐ = aⁿ⁺ᵐ ; aⁿ/aᵐ = aⁿ⁻ᵐ ; (aⁿ)ᵐ = aⁿᵐ ; (ab)ⁿ = aⁿbⁿ ; a⁻ⁿ = 1/aⁿ.',
                                           '√(ab) = √a × √b (a, b ≥ 0) ; √(a/b) = √a/√b (b > 0) ; √(a²) = |a|.',
                                           'Expression conjuguée : 1/(√a − √b) = (√a + √b)/(a − b).']},
                                {'h': 'III. Intervalles et ordre',
                                 'lines': ['[a ; b] : a ≤ x ≤ b ; ]a ; b[ : a < x < b ; [a ; +∞[ : x ≥ a.',
                                           'a ≤ b ⇒ a + c ≤ b + c ; si c > 0 : ac ≤ bc ; si c < 0 : ac ≥ bc.',
                                           '0 < a ≤ b ⇒ 1/a ≥ 1/b et a² ≤ b² et √a ≤ √b.']},
                                {'h': 'IV. Valeur absolue',
                                 'lines': ['|x| = x si x ≥ 0 ; |x| = −x si x < 0 ; |x − a| est la distance de x à a.',
                                           '|x − a| ≤ r ⇔ a − r ≤ x ≤ a + r ⇔ x ∈ [a − r ; a + r].',
                                           '|ab| = |a| × |b| ; |a + b| ≤ |a| + |b|.',
                                           'Encadrement et valeur approchée : si a ≤ x ≤ b, alors (a + b)/2 est une valeur approchée de x à (b − a)/2 près.']},
                                {'h': 'À retenir',
                                 'lines': ['√(a²) = |a| ; multiplier par le conjugué.', 'Multiplier par un négatif change le sens de l’inégalité.', '|x − a| ≤ r ⇔ x ∈ [a − r ; a + r].']},
                                {'h': 'Application 1', 'lines': ['Écrire sans radical au dénominateur A = 1/(√3 − 1), puis comparer A à 1,5.', 'Solution : A = (√3 + 1)/2 ≈ 1,366 < 1,5.']},
                                {'h': 'Application 2', 'lines': ['Simplifier B = √50 − 3√8 + √18.', 'Solution : 5√2 − 6√2 + 3√2 = 2√2.']},
                                {'h': 'Application 3', 'lines': ['Résoudre |2x − 3| ≤ 5.', 'Solution : −5 ≤ 2x − 3 ≤ 5 ⇔ −1 ≤ x ≤ 4 : S = [−1 ; 4].']}],
 'Chapitre 2 : Polynômes': [{'h': 'Situation de départ', 'lines': ['Comment écrire x⁴ + 4 comme produit de deux polynômes du second degré ? On utilise les identités et la factorisation.']},
                            {'h': 'I. Définitions',
                             'lines': ['Polynôme : P(x) = aₙxⁿ + … + a₁x + a₀ ; si aₙ ≠ 0, deg P = n.',
                                       'Deux polynômes sont égaux ⇔ ils ont les mêmes coefficients.',
                                       'Somme, produit : deg(PQ) = deg P + deg Q.']},
                            {'h': 'II. Racines et factorisation',
                             'lines': ['a est racine de P si P(a) = 0.',
                                       'P(a) = 0 ⇔ P(x) = (x − a)Q(x) ; on trouve Q par identification ou par division.',
                                       'Identités : a² − b² = (a − b)(a + b) ; a³ − b³ = (a − b)(a² + ab + b²) ; a³ + b³ = (a + b)(a² − ab + b²).']},
                            {'h': 'III. Trinôme du second degré',
                             'lines': ['Forme canonique : ax² + bx + c = a[(x + b/2a)² − Δ/4a²], Δ = b² − 4ac.',
                                       'Δ > 0 : deux racines (−b ± √Δ)/2a ; Δ = 0 : racine double −b/2a ; Δ < 0 : pas de racine.',
                                       'Signe : celui de a à l’extérieur des racines.']},
                            {'h': 'À retenir', 'lines': ['P(a) = 0 ⇔ (x − a) divise P.', 'Δ = b² − 4ac ; forme canonique.']},
                            {'h': 'Application 1', 'lines': ['Factoriser x⁴ + 4.', 'Solution : x⁴ + 4x² + 4 − 4x² = (x² + 2)² − (2x)² = (x² − 2x + 2)(x² + 2x + 2).']},
                            {'h': 'Application 2',
                             'lines': ['P(x) = x³ − 7x + 6. Vérifier que P(1) = 0 et factoriser P.', 'Solution : P(1) = 0 ; P(x) = (x − 1)(x² + x − 6) = (x − 1)(x − 2)(x + 3).']},
                            {'h': 'Application 3',
                             'lines': ['Déterminer a, b, c pour que x³ − 1 = (x − 1)(ax² + bx + c).', 'Solution : développer : ax³ + (b − a)x² + (c − b)x − c ⇒ a = 1 ; b = 1 ; c = 1.']}],
 'Chapitre 3 : Calcul vectoriel': [{'h': 'Situation de départ', 'lines': ['Comment montrer que trois points sont alignés ou que deux droites sont parallèles sans mesurer ? On utilise les vecteurs.']},
                                   {'h': 'I. Vecteurs',
                                    'lines': ['Vecteur AB→ : direction, sens, longueur.',
                                              'Relation de Chasles : AB→ + BC→ = AC→.',
                                              'Règle du parallélogramme : ABDC parallélogramme ⇔ AB→ + AC→ = AD→.',
                                              'Produit par un réel k : même direction, sens selon le signe de k, longueur |k| × AB.']},
                                   {'h': 'II. Colinéarité',
                                    'lines': ['u→ et v→ colinéaires ⇔ il existe k tel que v→ = ku→.',
                                              'A, B, C alignés ⇔ AB→ et AC→ colinéaires.',
                                              '(AB) // (CD) ⇔ AB→ et CD→ colinéaires.',
                                              'I milieu de [AB] ⇔ IA→ + IB→ = 0→ ⇔ MA→ + MB→ = 2MI→ pour tout M.']},
                                   {'h': 'III. Coordonnées',
                                    'lines': ['Dans un repère : AB→(x_B − x_A ; y_B − y_A).',
                                              'u→(x ; y) et v→(x’ ; y’) colinéaires ⇔ det(u→ ; v→) = xy’ − x’y = 0.',
                                              'Base : deux vecteurs non colinéaires ; tout vecteur s’écrit w→ = au→ + bv→.']},
                                   {'h': 'À retenir', 'lines': ['Chasles : AB→ + BC→ = AC→.', 'Colinéaires ⇔ xy’ − x’y = 0.']},
                                   {'h': 'Application 1', 'lines': ['A(1 ; 2), B(3 ; 6), C(4 ; 8). A, B, C sont-ils alignés ?', 'Solution : AB→(2 ; 4), AC→(3 ; 6) : 2 × 6 − 3 × 4 = 0 ⇒ alignés.']},
                                   {'h': 'Application 2',
                                    'lines': ['ABC triangle, I milieu de [BC]. Montrer que AB→ + AC→ = 2AI→.', 'Solution : AB→ + AC→ = AI→ + IB→ + AI→ + IC→ = 2AI→ car IB→ + IC→ = 0→.']},
                                   {'h': 'Application 3',
                                    'lines': ['Pour quelle valeur de m les vecteurs u→(2 ; m) et v→(m ; 8) sont-ils colinéaires ?', 'Solution : 16 − m² = 0 ⇔ m = 4 ou m = −4.']}],
 'Chapitre 4 : Géométrie analytique': [{'h': 'Situation de départ',
                                        'lines': ['Avec les coordonnées des sommets d’un triangle, on peut calculer ses côtés, trouver ses droites remarquables et leurs intersections.']},
                                       {'h': 'I. Distance et milieu', 'lines': ['Milieu de [AB] : I((x_A + x_B)/2 ; (y_A + y_B)/2).', 'Repère orthonormé : AB = √((x_B − x_A)² + (y_B − y_A)²).']},
                                       {'h': 'II. Équations de droites',
                                        'lines': ['Équation cartésienne : ax + by + c = 0 ; vecteur directeur u→(−b ; a).',
                                                  'Équation réduite : y = mx + p (m : coefficient directeur) ou x = k (droite verticale).',
                                                  'm = (y_B − y_A)/(x_B − x_A).',
                                                  'Représentation paramétrique : x = x_A + αt ; y = y_A + βt (t ∈ ℝ).']},
                                       {'h': 'III. Positions relatives',
                                        'lines': ['D // D’ ⇔ même coefficient directeur (m = m’) ou ab’ − a’b = 0.',
                                                  'D ⊥ D’ (repère orthonormé) ⇔ mm’ = −1 ou aa’ + bb’ = 0.',
                                                  'Intersection : résoudre le système des deux équations.']},
                                       {'h': 'À retenir', 'lines': ['AB = √((x_B − x_A)² + (y_B − y_A)²).', 'ax + by + c = 0 ⇒ u→(−b ; a).', 'Parallèles : m = m’ ; perpendiculaires : mm’ = −1.']},
                                       {'h': 'Application 1',
                                        'lines': ['A(1 ; 3), B(5 ; 1). Équation de (AB) et coordonnées du milieu I.', 'Solution : m = −2/4 = −1/2 ; y = −x/2 + 7/2 (soit x + 2y − 7 = 0) ; I(3 ; 2).']},
                                       {'h': 'Application 2',
                                        'lines': ['Équation de la médiatrice de [AB] avec A(1 ; 3), B(5 ; 1).', 'Solution : passe par I(3 ; 2), perpendiculaire (m’ = 2) : y = 2x − 4.']},
                                       {'h': 'Application 3', 'lines': ['Intersection des droites x + 2y − 7 = 0 et y = 2x − 4.', 'Solution : x + 4x − 8 − 7 = 0 ⇒ x = 3 ; y = 2 : point (3 ; 2).']}],
 'Chapitre 5 : Équations et systèmes': [{'h': 'Situation de départ', 'lines': ['Un rectangle a un périmètre de 34 m et une aire de 60 m². Quelles sont ses dimensions ?']},
                                        {'h': 'I. Équations du premier degré',
                                         'lines': ['ax + b = 0 (a ≠ 0) ⇔ x = −b/a.', 'Équation-produit : AB = 0 ⇔ A = 0 ou B = 0.', 'Équation-quotient : A/B = 0 ⇔ A = 0 et B ≠ 0.']},
                                        {'h': 'II. Équations du second degré',
                                         'lines': ['ax² + bx + c = 0 ; Δ = b² − 4ac.',
                                                   'Δ > 0 : x = (−b ± √Δ)/2a ; Δ = 0 : x = −b/2a ; Δ < 0 : aucune solution.',
                                                   'Somme S = −b/a ; produit P = c/a ; deux nombres de somme S et produit P sont solutions de X² − SX + P = 0.',
                                                   'Équation bicarrée ax⁴ + bx² + c = 0 : poser X = x².']},
                                        {'h': 'III. Systèmes de deux équations',
                                         'lines': ['Méthodes : substitution, combinaison linéaire, déterminant.', 'D = ab’ − a’b ≠ 0 : solution unique x = (cb’ − c’b)/D ; y = (ac’ − a’c)/D.']},
                                        {'h': 'À retenir', 'lines': ['Δ = b² − 4ac.', 'X² − SX + P = 0.', 'D = ab’ − a’b.']},
                                        {'h': 'Application 1',
                                         'lines': ['Résoudre la situation de départ.', 'Solution : x + y = 17 et xy = 60 ⇒ X² − 17X + 60 = 0 ; Δ = 49 ⇒ X = 12 ou 5 : 12 m sur 5 m.']},
                                        {'h': 'Application 2', 'lines': ['Résoudre x⁴ − 13x² + 36 = 0.', 'Solution : X² − 13X + 36 = 0 ⇒ X = 4 ou 9 ⇒ x ∈ {−3 ; −2 ; 2 ; 3}.']},
                                        {'h': 'Application 3',
                                         'lines': ['Résoudre 2x + 3y = 12 ; 5x − 2y = 11.', 'Solution : D = −4 − 15 = −19 ; x = (−24 − 33)/(−19) = 3 ; y = (22 − 60)/(−19) = 2.']}],
 'Chapitre 5 (suite) : Inéquations': [{'h': 'Situation de départ',
                                       'lines': ['Pour quelles valeurs de x l’aire x(10 − x) d’un rectangle dépasse-t-elle 21 ? On résout une inéquation du second degré.']},
                                      {'h': 'I. Inéquations du premier degré',
                                       'lines': ['ax + b > 0 : on isole x ; si on divise par un négatif, on change le sens.',
                                                 'Signe de ax + b : signe de a à droite de −b/a.',
                                                 'Produit ou quotient : tableau de signes (valeur interdite pour un dénominateur).']},
                                      {'h': 'II. Inéquations du second degré',
                                       'lines': ['On étudie le signe de ax² + bx + c :',
                                                 'Δ < 0 : signe de a partout ; Δ = 0 : signe de a, nul en −b/2a ; Δ > 0 : signe de a à l’extérieur des racines, signe contraire entre.']},
                                      {'h': 'III. Inéquations à deux inconnues',
                                       'lines': ['ax + by + c > 0 : demi-plan limité par la droite ax + by + c = 0.',
                                                 'On teste un point (souvent O) pour choisir le demi-plan.',
                                                 'Système : intersection des demi-plans.']},
                                      {'h': 'À retenir', 'lines': ['Diviser par un négatif : changer le sens.', 'Trinôme : signe de a à l’extérieur des racines.']},
                                      {'h': 'Application 1',
                                       'lines': ['Résoudre la situation de départ : x(10 − x) > 21.',
                                                 'Solution : −x² + 10x − 21 > 0 ; racines 3 et 7 ; a < 0 : positif entre les racines : S = ]3 ; 7[.']},
                                      {'h': 'Application 2', 'lines': ['Résoudre (2x − 1)/(x + 3) ≤ 0.', 'Solution : tableau de signes : S = ]−3 ; 1/2].']},
                                      {'h': 'Application 3',
                                       'lines': ['Représenter les points M(x ; y) tels que x + y − 2 ≤ 0 et y ≥ 0 et x ≥ 0.',
                                                 'Solution : triangle de sommets O, (2 ; 0) et (0 ; 2) (O vérifie 0 − 2 ≤ 0).']}],
 'Chapitre 6 : Barycentre': [{'h': 'Situation de départ', 'lines': ['Deux enfants de 30 kg et 20 kg s’assoient aux extrémités d’une balançoire de 5 m. Où placer l’axe pour l’équilibre ?']},
                             {'h': 'I. Barycentre de deux points',
                              'lines': ['Si α + β ≠ 0 : G unique tel que αGA→ + βGB→ = 0→ ; G = bar{(A ; α), (B ; β)}.',
                                        'AG→ = β/(α + β) AB→.',
                                        'Si α = β : G milieu de [AB].',
                                        'Coordonnées : x_G = (αx_A + βx_B)/(α + β) ; y_G = (αy_A + βy_B)/(α + β).']},
                             {'h': 'II. Barycentre de trois points',
                              'lines': ['Si α + β + γ ≠ 0 : αGA→ + βGB→ + γGC→ = 0→.',
                                        'Pour tout M : αMA→ + βMB→ + γMC→ = (α + β + γ)MG→.',
                                        'Associativité : remplacer deux points par leur barycentre partiel affecté de la somme des coefficients.',
                                        'Isobarycentre de ABC : centre de gravité (intersection des médianes).']},
                             {'h': 'III. Lignes de niveau', 'lines': ['‖αMA→ + βMB→‖ = k ⇔ |α + β| MG = k : cercle de centre G (ou point, ou vide).']},
                             {'h': 'À retenir', 'lines': ['αGA→ + βGB→ = 0→ ; AG→ = β/(α + β) AB→.', 'Σ αᵢMAᵢ→ = (Σαᵢ)MG→.']},
                             {'h': 'Application 1',
                              'lines': ['Résoudre la situation de départ (A : 30 kg, B : 20 kg, AB = 5 m).', 'Solution : AG→ = 20/50 AB→ ⇒ AG = 2 m du côté de l’enfant de 30 kg.']},
                             {'h': 'Application 2', 'lines': ['A(2 ; 1), B(−1 ; 4). Coordonnées de G = bar{(A ; 2), (B ; 1)}.', 'Solution : x_G = (4 − 1)/3 = 1 ; y_G = (2 + 4)/3 = 2 : G(1 ; 2).']},
                             {'h': 'Application 3',
                              'lines': ['ABC triangle. Construire G = bar{(A ; 1), (B ; 1), (C ; 2)}.',
                                        'Solution : I milieu de [AB] = bar{(A ; 1), (B ; 1)} ; G = bar{(I ; 2), (C ; 2)} : G est le milieu de [IC].']}],
 'Chapitre 7 : Angles orientés — Trigonométrie': [{'h': 'Situation de départ',
                                                   'lines': ['Une roue tourne de 750°. Où se trouve un point de la roue par rapport à sa position de départ ? On utilise le radian et le cercle '
                                                             'trigonométrique.']},
                                                  {'h': 'I. Radian et cercle trigonométrique',
                                                   'lines': ['π rad = 180° ; α (rad) = α (degrés) × π/180.',
                                                             'Cercle trigonométrique : centre O, rayon 1, sens direct.',
                                                             'Un réel x et x + 2kπ ont le même point image M.']},
                                                  {'h': 'II. Angles orientés',
                                                   'lines': ['(u→ ; v→) : mesures θ + 2kπ ; mesure principale dans ]−π ; π].',
                                                             'Chasles : (u→ ; v→) + (v→ ; w→) = (u→ ; w→) [2π] ; (v→ ; u→) = −(u→ ; v→).']},
                                                  {'h': 'III. Cosinus et sinus',
                                                   'lines': ['cos x : abscisse de M ; sin x : ordonnée de M ; tan x = sin x / cos x.',
                                                             'cos²x + sin²x = 1.',
                                                             'Valeurs : cos π/6 = √3/2, sin π/6 = 1/2 ; cos π/4 = sin π/4 = √2/2 ; cos π/3 = 1/2, sin π/3 = √3/2.',
                                                             'Angles associés : cos(−x) = cos x ; sin(−x) = −sin x ; cos(π − x) = −cos x ; sin(π − x) = sin x ; cos(π + x) = −cos x ; sin(π + x) = '
                                                             '−sin x ; cos(π/2 − x) = sin x.']},
                                                  {'h': 'À retenir', 'lines': ['π rad = 180°.', 'cos²x + sin²x = 1.', 'Chasles pour les angles orientés.']},
                                                  {'h': 'Application 1',
                                                   'lines': ['Convertir 750° en radians et donner la mesure principale.', 'Solution : 750° = 25π/6 = 4π + π/6 ⇒ mesure principale π/6.']},
                                                  {'h': 'Application 2', 'lines': ['Calculer cos(2π/3), sin(5π/4) et cos(−π/6).', 'Solution : −1/2 ; −√2/2 ; √3/2.']},
                                                  {'h': 'Application 3', 'lines': ['x ∈ ]0 ; π/2[ et cos x = 1/3. Calculer sin x.', 'Solution : sin²x = 1 − 1/9 = 8/9 ; sin x > 0 ⇒ sin x = 2√2/3.']}],
 'Chapitre 8 : Généralités sur les fonctions': [{'h': 'Situation de départ',
                                                 'lines': ['Un taxi demande 100 MRU de prise en charge plus 50 MRU par km. Le prix est une fonction de la distance : comment l’étudier ?']},
                                                {'h': 'I. Définitions',
                                                 'lines': ['Une fonction f associe à chaque x de D_f un unique réel f(x) (image) ; x est un antécédent de f(x).',
                                                           'Domaine : dénominateur non nul, expression sous la racine positive ou nulle.',
                                                           'Courbe représentative : ensemble des points M(x ; f(x)).']},
                                                {'h': 'II. Variations et extremums',
                                                 'lines': ['f croissante sur I : a < b ⇒ f(a) ≤ f(b) ; décroissante : a < b ⇒ f(a) ≥ f(b).',
                                                           'Taux de variation : (f(b) − f(a))/(b − a) ; signe positif ⇒ croissante.',
                                                           'Maximum M atteint en a : f(x) ≤ f(a) = M pour tout x de I ; minimum de même.',
                                                           'Tableau de variations.']},
                                                {'h': 'III. Parité et symétries',
                                                 'lines': ['f paire : f(−x) = f(x) : courbe symétrique par rapport à (Oy).',
                                                           'f impaire : f(−x) = −f(x) : symétrique par rapport à O.',
                                                           'Comparaison de fonctions : f ≤ g sur I ⇔ C_f au-dessous de C_g.']},
                                                {'h': 'À retenir', 'lines': ['Domaine, image, antécédent.', 'Paire : f(−x) = f(x) ; impaire : f(−x) = −f(x).']},
                                                {'h': 'Application 1', 'lines': ['Domaine de f(x) = √(x − 2) et de g(x) = 1/(x² − 9).', 'Solution : D_f = [2 ; +∞[ ; D_g = ℝ \\ {−3 ; 3}.']},
                                                {'h': 'Application 2',
                                                 'lines': ['Étudier la parité de f(x) = x³ − x et g(x) = x² + 1.', 'Solution : f(−x) = −x³ + x = −f(x) : impaire ; g(−x) = g(x) : paire.']},
                                                {'h': 'Application 3', 'lines': ['Montrer que f(x) = 1/x est décroissante sur ]0 ; +∞[.', 'Solution : 0 < a < b ⇒ f(b) − f(a) = (a − b)/(ab) < 0.']}],
 'Chapitre 8 (suite) : Fonctions de référence': [{'h': 'Situation de départ',
                                                  'lines': ['Les courbes de x², 1/x, √x, |x| servent de modèles : beaucoup d’autres courbes s’en déduisent par translation.']},
                                                 {'h': 'I. Fonctions affines', 'lines': ['f(x) = ax + b : droite ; croissante si a > 0, décroissante si a < 0.']},
                                                 {'h': 'II. Fonctions de référence',
                                                  'lines': ['x ↦ x² : paire, décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[ ; parabole de sommet O.',
                                                            'x ↦ 1/x : impaire, décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[ ; hyperbole, asymptotes les axes.',
                                                            'x ↦ √x : définie et croissante sur [0 ; +∞[.',
                                                            'x ↦ |x| : paire ; courbe en V.',
                                                            'x ↦ x³ : impaire, croissante sur ℝ.']},
                                                 {'h': 'III. Fonctions associées',
                                                  'lines': ['f(x) = a(x − α)² + β : parabole de sommet S(α ; β), obtenue par translation de vecteur (α ; β) à partir de y = ax².',
                                                            'Trinôme ax² + bx + c : α = −b/2a ; β = f(α) ; si a > 0 minimum β, si a < 0 maximum β.',
                                                            'f(x) = (ax + b)/(cx + d) = α + k/(x − x₀) : hyperbole de centre Ω(x₀ ; α), asymptotes x = x₀ et y = α.']},
                                                 {'h': 'À retenir', 'lines': ['ax² + bx + c : sommet en x = −b/2a.', '(ax + b)/(cx + d) : asymptotes x = −d/c et y = a/c.']},
                                                 {'h': 'Application 1',
                                                  'lines': ['Tableau de variations de f(x) = 2x² − 8x + 3.',
                                                            'Solution : α = 2 ; f(2) = −5 ; décroissante sur ]−∞ ; 2], croissante sur [2 ; +∞[, minimum −5.']},
                                                 {'h': 'Application 2',
                                                  'lines': ['Écrire f(x) = (2x + 1)/(x − 1) sous la forme α + k/(x − 1) et donner les asymptotes.',
                                                            'Solution : f(x) = 2 + 3/(x − 1) ; asymptotes x = 1 et y = 2 ; centre Ω(1 ; 2).']},
                                                 {'h': 'Application 3',
                                                  'lines': ['Résoudre graphiquement puis par calcul x² = 2x + 3.',
                                                            'Solution : intersections de la parabole et de la droite : x² − 2x − 3 = 0 ⇒ x = −1 ou x = 3.']}],
 'Chapitre 9 : Produit scalaire': [{'h': 'Situation de départ', 'lines': ['Comment savoir, avec les coordonnées seulement, si un triangle est rectangle ? Le produit scalaire répond en un calcul.']},
                                   {'h': 'I. Définitions',
                                    'lines': ['u→ · v→ = ‖u→‖ × ‖v→‖ × cos(u→ ; v→).',
                                              'Projection : AB→ · AC→ = AB × AH (même sens) ou −AB × AH (sens contraire), H projeté de C sur (AB).',
                                              'En repère orthonormé : u→ · v→ = xx’ + yy’ ; ‖u→‖ = √(x² + y²).',
                                              'u→ ⊥ v→ ⇔ u→ · v→ = 0.']},
                                   {'h': 'II. Propriétés', 'lines': ['u→ · v→ = v→ · u→ ; u→ · (v→ + w→) = u→ · v→ + u→ · w→.', '(u→ + v→)² = u² + 2u→ · v→ + v² ; (u→ − v→)² = u² − 2u→ · v→ + v².']},
                                   {'h': 'III. Applications',
                                    'lines': ['Al-Kashi : BC² = AB² + AC² − 2AB × AC × cos Â.',
                                              'Théorème de la médiane : AB² + AC² = 2AI² + BC²/2.',
                                              'Vecteur normal n→(a ; b) à la droite ax + by + c = 0.',
                                              'Cercle de diamètre [AB] : MA→ · MB→ = 0.']},
                                   {'h': 'À retenir', 'lines': ['u→ · v→ = xx’ + yy’.', 'Orthogonaux ⇔ produit scalaire nul.', 'Al-Kashi.']},
                                   {'h': 'Application 1',
                                    'lines': ['A(1 ; 1), B(4 ; 2), C(0 ; 4). Le triangle ABC est-il rectangle en A ?', 'Solution : AB→(3 ; 1), AC→(−1 ; 3) : −3 + 3 = 0 ⇒ rectangle en A.']},
                                   {'h': 'Application 2',
                                    'lines': ['‖u→‖ = 3, ‖v→‖ = 4, (u→ ; v→) = π/3. Calculer u→ · v→ et ‖u→ + v→‖.', 'Solution : u→ · v→ = 12 × 1/2 = 6 ; ‖u→ + v→‖² = 9 + 12 + 16 = 37 ⇒ √37.']},
                                   {'h': 'Application 3', 'lines': ['Triangle : AB = 4, AC = 6, Â = 120°. Calculer BC.', 'Solution : BC² = 16 + 36 − 2 × 4 × 6 × (−1/2) = 76 ⇒ BC = 2√19.']}],
 'Chapitre 10 : Applications': [{'h': 'Situation de départ',
                                 'lines': ['À chaque élève d’une classe on associe sa date de naissance. Deux élèves peuvent-ils avoir la même image ? Chaque date est-elle atteinte ? C’est l’étude '
                                           'des applications.']},
                                {'h': 'I. Définition',
                                 'lines': ['Une application f de E dans F associe à chaque élément x de E un unique élément f(x) de F.',
                                           'f(x) : image de x ; x : antécédent de f(x).',
                                           'Image directe f(A) ; image réciproque f⁻¹(B).']},
                                {'h': 'II. Injection, surjection, bijection',
                                 'lines': ['Injective : deux éléments distincts ont des images distinctes : f(x) = f(x’) ⇒ x = x’.',
                                           'Surjective : tout élément de F a au moins un antécédent.',
                                           'Bijective : injective et surjective ; tout y de F a exactement un antécédent.',
                                           'Une bijection f admet une réciproque f⁻¹ : F → E, elle aussi bijective.']},
                                {'h': 'III. Composition', 'lines': ['g ∘ f : x ↦ g(f(x)).', 'En général g ∘ f ≠ f ∘ g.', 'f ∘ f⁻¹ = Id_F ; f⁻¹ ∘ f = Id_E.']},
                                {'h': 'À retenir', 'lines': ['Injective : f(x) = f(x’) ⇒ x = x’.', 'Surjective : tout y a un antécédent.', 'Bijective ⇔ un unique antécédent pour tout y.']},
                                {'h': 'Application 1',
                                 'lines': ['f : ℝ → ℝ, f(x) = 2x + 3. Montrer que f est bijective et donner f⁻¹.', 'Solution : y = 2x + 3 ⇔ x = (y − 3)/2 : unique antécédent ; f⁻¹(x) = (x − 3)/2.']},
                                {'h': 'Application 2',
                                 'lines': ['g : ℝ → ℝ, g(x) = x². g est-elle injective ? surjective ?', 'Solution : g(−1) = g(1) ⇒ non injective ; −1 n’a pas d’antécédent ⇒ non surjective.']},
                                {'h': 'Application 3', 'lines': ['f(x) = x + 1 et g(x) = x². Calculer g ∘ f et f ∘ g.', 'Solution : (g ∘ f)(x) = (x + 1)² ; (f ∘ g)(x) = x² + 1 : différentes.']}],
 'Chapitre 11 : Dénombrement': [{'h': 'Situation de départ', 'lines': ['Un restaurant propose 3 entrées, 4 plats et 2 desserts. Combien de menus différents ?']},
                                {'h': 'I. Cardinal et principe multiplicatif',
                                 'lines': ['card(A ∪ B) = card A + card B − card(A ∩ B).',
                                           'Si un choix se fait en étapes de n₁, n₂, … possibilités : nombre total n₁ × n₂ × …',
                                           'Arbre de choix et tableau à double entrée.']},
                                {'h': 'II. Listes et arrangements',
                                 'lines': ['p-listes (avec répétition) d’un ensemble à n éléments : nᵖ.',
                                           'Arrangements (ordre, sans répétition) : Aₙᵖ = n(n − 1)…(n − p + 1) = n!/(n − p)!.',
                                           'Permutations : n! = 1 × 2 × … × n ; 0! = 1.']},
                                {'h': 'III. Combinaisons',
                                 'lines': ['Combinaisons (sans ordre, sans répétition) : Cₙᵖ = n!/(p!(n − p)!).', 'Cₙ⁰ = Cₙⁿ = 1 ; Cₙᵖ = Cₙⁿ⁻ᵖ ; triangle de Pascal : Cₙᵖ + Cₙᵖ⁺¹ = Cₙ₊₁ᵖ⁺¹.']},
                                {'h': 'À retenir', 'lines': ['Ordre + répétition : nᵖ.', 'Ordre sans répétition : Aₙᵖ.', 'Sans ordre : Cₙᵖ.']},
                                {'h': 'Application 1', 'lines': ['Résoudre la situation de départ.', 'Solution : 3 × 4 × 2 = 24 menus.']},
                                {'h': 'Application 2', 'lines': ['Combien de façons de classer 5 coureurs ? De donner les 3 médailles à 8 coureurs ?', 'Solution : 5! = 120 ; A₈³ = 8 × 7 × 6 = 336.']},
                                {'h': 'Application 3', 'lines': ['Combien de groupes de 3 élèves peut-on former dans une classe de 10 ?', 'Solution : C₁₀³ = 720/6 = 120.']}],
 'Chapitre 12 : Statistiques': [{'h': 'Situation de départ',
                                 'lines': ['Voici les notes d’un devoir dans une classe. Comment résumer cette série en quelques nombres pour la comparer à une autre classe ?']},
                                {'h': 'I. Vocabulaire',
                                 'lines': ['Population, individu, caractère (qualitatif ou quantitatif discret / continu).',
                                           'Effectif nᵢ, effectif total N, fréquence fᵢ = nᵢ/N, effectifs cumulés.',
                                           'Représentations : diagramme en bâtons, histogramme (classes), diagramme circulaire, polygone des effectifs cumulés.']},
                                {'h': 'II. Paramètres de position',
                                 'lines': ['Moyenne : x̄ = Σ nᵢxᵢ / N (pour des classes, on prend les centres).',
                                           'Médiane : partage la série ordonnée en deux parties de même effectif.',
                                           'Mode : valeur (ou classe) de plus grand effectif.',
                                           'Quartiles Q₁, Q₃ : 25 % et 75 % des effectifs cumulés.']},
                                {'h': 'III. Paramètres de dispersion',
                                 'lines': ['Étendue : plus grande − plus petite valeur.', 'Variance : V = Σ nᵢxᵢ² / N − x̄² ; écart-type σ = √V.', 'Écart interquartile : Q₃ − Q₁.']},
                                {'h': 'À retenir', 'lines': ['x̄ = Σ nᵢxᵢ / N.', 'V = Σ nᵢxᵢ²/N − x̄² ; σ = √V.']},
                                {'h': 'Application 1',
                                 'lines': ['Notes : 8 (3 élèves), 10 (5), 12 (8), 14 (4). Calculer la moyenne.', 'Solution : N = 20 ; x̄ = (24 + 50 + 96 + 56)/20 = 226/20 = 11,3.']},
                                {'h': 'Application 2',
                                 'lines': ['Pour la même série, calculer la variance et l’écart-type.', 'Solution : Σ nᵢxᵢ² = 192 + 500 + 1152 + 784 = 2628 ; V = 131,4 − 127,69 = 3,71 ; σ ≈ 1,93.']},
                                {'h': 'Application 3',
                                 'lines': ['Déterminer la médiane et le mode de cette série.', 'Solution : effectifs cumulés 3, 8, 16, 20 : 10ᵉ et 11ᵉ valeurs = 12 ⇒ médiane 12 ; mode 12.']}]}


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


_fig('Chapitre 1 : Calcul dans ℝ', 'I. Ensembles', 10, [0.576, 0.343, 0.894, 0.489], 'ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ')
_fig('Chapitre 1 : Calcul dans ℝ', 'III. Intervalles', 11, [0.086, 0.601, 0.73, 0.897], 'Inégalités, représentations et intervalles')
_fig('Chapitre 2 : Polynômes', 'II. Racines', 19, [0.076, 0.572, 0.352, 0.693], 'Division euclidienne de x³ − 3x − 18 par x − 3')
_fig('Chapitre 3 : Calcul vectoriel', 'I. Vecteurs', 21, [0.609, 0.555, 0.918, 0.689], 'Relation de Chasles : AC⃗ = AB⃗ + BC⃗')
_fig('Chapitre 3 : Calcul vectoriel', 'I. Vecteurs', 22, [0.515, 0.578, 0.911, 0.701], 'Parallélogramme ABCD de centre O')
_fig('Chapitre 3 : Calcul vectoriel', 'II. Colinéarité', 23, [0.573, 0.285, 0.935, 0.512], 'Centre de gravité G du triangle ABC')
_fig('Chapitre 4 : Géométrie analytique', 'II. Équations de droites', 31, [0.392, 0.39, 0.901, 0.733], 'Droites et vecteurs directeurs dans un repère')
_fig('Chapitre 4 : Géométrie analytique', 'III. Positions', 32, [0.377, 0.213, 0.633, 0.382], 'Vecteurs normaux de deux droites parallèles')
_fig('Chapitre 4 : Géométrie analytique', 'III. Positions', 32, [0.651, 0.22, 0.944, 0.378], 'Vecteurs normaux de deux droites perpendiculaires')
_fig('Chapitre 5 : Équations et systèmes', 'III. Systèmes', 40, [0.177, 0.496, 0.828, 0.863], 'Solutions d’un système et position des deux droites')
_fig('Chapitre 5 : Équations et systèmes', 'III. Systèmes', 40, [0.457, 0.121, 0.916, 0.422], 'Résolution graphique : D et D′ se coupent en A(2 ; 1)')
_fig('Chapitre 5 (suite) : Inéquations', 'II. Inéquations du second', 42, [0.145, 0.728, 0.879, 0.897], 'Signe de ax² + bx + c suivant Δ')
_fig('Chapitre 5 (suite) : Inéquations', 'III. Inéquations à deux', 45, [0.186, 0.049, 0.79, 0.437], 'Demi-plan solution de 5x − 3y + 15 ≤ 0')
_fig('Chapitre 6 : Barycentre', 'I. Barycentre de deux', 48, [0.507, 0.623, 0.938, 0.732], 'Construction de G : méthode du parallélogramme')
_fig('Chapitre 6 : Barycentre', 'II. Barycentre de trois', 50, [0.602, 0.82, 0.886, 0.954], 'Centre de gravité G du triangle ABC')
_fig('Chapitre 7 : Angles orientés — Trigonométrie', 'I. Radian', 53, [0.068, 0.303, 0.702, 0.428], 'Degré, radian et grade')
_fig('Chapitre 7 : Angles orientés — Trigonométrie', 'I. Radian', 53, [0.391, 0.592, 0.94, 0.958], 'Arc intercepté par un angle au centre α')
_fig('Chapitre 7 : Angles orientés — Trigonométrie', 'II. Angles orientés', 59, [0.066, 0.467, 0.459, 0.616], 'Angle orienté (u⃗ ; v⃗) suivant le signe de α et β')
_fig('Chapitre 7 : Angles orientés — Trigonométrie', 'III. Cosinus', 54, [0.602, 0.638, 0.909, 0.842], 'cos x et sin x sur le cercle trigonométrique')
_fig('Chapitre 7 : Angles orientés — Trigonométrie', 'III. Cosinus', 55, [0.497, 0.113, 0.926, 0.455], 'Angles associés')
_fig('Chapitre 7 : Angles orientés — Trigonométrie', 'III. Cosinus', 55, [0.069, 0.658, 0.879, 0.951], 'Valeurs remarquables')
_fig('Chapitre 8 : Généralités sur les fonctions', 'I. Définitions', 63, [0.477, 0.659, 0.922, 0.911], 'Courbe représentative : point M(x ; f(x))')
_fig('Chapitre 8 : Généralités sur les fonctions', 'II. Variations', 66, [0.115, 0.442, 0.893, 0.657], 'Fonction croissante (Fig. 1) et décroissante (Fig. 2)')
_fig('Chapitre 8 : Généralités sur les fonctions', 'III. Parité', 65, [0.156, 0.145, 0.847, 0.32], 'Fonction paire et fonction impaire')
_fig('Chapitre 8 (suite) : Fonctions de référence', 'I. Fonctions affines', 62, [0.679, 0.299, 0.934, 0.479], 'Fonction affine croissante')
_fig('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', 70, [0.066, 0.675, 0.932, 0.948], 'Fonction carré : parabole')
_fig('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', 71, [0.647, 0.381, 0.926, 0.63], 'Courbe de x ↦ x³')
_fig('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', 72, [0.562, 0.158, 0.938, 0.372], 'Courbe de x ↦ √x')
_fig('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', 73, [0.626, 0.057, 0.936, 0.279], 'Hyperbole y = 1/x')
_fig('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', 74, [0.083, 0.201, 0.744, 0.328], 'Courbe de la fonction sinus')
_fig('Chapitre 9 : Produit scalaire', 'I. Définitions', 80, [0.112, 0.249, 0.916, 0.401], 'Projeté orthogonal C′ de C sur (AB)')
_fig('Chapitre 9 : Produit scalaire', 'I. Définitions', 80, [0.567, 0.694, 0.937, 0.87], 'u⃗ · v⃗ = C′D′⃗ · v⃗ (projection)')
_fig('Chapitre 10 : Applications', 'I. Définition', 85, [0.543, 0.23, 0.758, 0.364], 'Diagramme sagittal d’une application')
_fig('Chapitre 10 : Applications', 'II. Injection', 87, [0.064, 0.321, 0.597, 0.461], 'Surjection, injection, bijection')
_fig('Chapitre 10 : Applications', 'III. Composition', 88, [0.513, 0.244, 0.904, 0.464], 'Application f de E dans F')
_fig('Chapitre 10 : Applications', 'III. Composition', 88, [0.513, 0.458, 0.933, 0.679], 'Application g de F dans G')
_fig('Chapitre 11 : Dénombrement', 'I. Cardinal', 89, [0.542, 0.583, 0.882, 0.743], 'Diagramme de Venn')
_fig('Chapitre 12 : Statistiques', 'I. Vocabulaire', 98, [0.65, 0.751, 0.94, 0.948], 'Histogramme et polygone des effectifs')
_fig('Chapitre 12 : Statistiques', 'II. Paramètres de position', 96, [0.065, 0.649, 0.624, 0.819], 'Médiane : effectif total impair ou pair')


# ── أقسام من دروس الكتاب كانت ناقصة (مطابقة لصفحات كتاب 5D: ص 9-11، 19، 21-22، 31-32، 40، 44، 54، 64، 70-72، 80) ──
_ADDED = {}


def _sec(t, after, sec):
    secs = BOARDS[t]
    i = next(k for k, s in enumerate(secs) if s["h"] == after)
    j = i + 1
    while j < len(secs) and (id(secs[j]) in _EXTRA or id(secs[j]) in _ADDED.get(t, set())):
        j += 1
    secs.insert(j, sec)
    _ADDED.setdefault(t, set()).add(id(sec))


_sec('Chapitre 1 : Calcul dans ℝ', 'I. Ensembles de nombres', {"h": "I. Les ensembles de nombres", "lines": ["ℕ = {0 ; 1 ; 2 ; …} : entiers naturels ; ℤ = {… ; −2 ; −1 ; 0 ; 1 ; 2 ; …} : entiers relatifs.", "𝔻 = {a × 10ⁿ ; a ∈ ℤ et n ∈ ℤ} : décimaux ; ℚ = {a/p ; a ∈ ℤ et p ∈ ℤ*} : rationnels.", "Les réels qui n’appartiennent pas à ℚ sont irrationnels : leur développement décimal est illimité et non périodique (√2 ; π).", "ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ ; ℝ = ℝ₊ ∪ ℝ₋ et ℝ₊ ∩ ℝ₋ = {0} ; ℝ* = ℝ ∖ {0}.", "ℝ est l’ensemble des abscisses des points d’une droite graduée."]})
_sec('Chapitre 1 : Calcul dans ℝ', 'III. Intervalles et ordre', {"h": "III. Intervalles et encadrements", "lines": ["Un intervalle est un sous-ensemble de ℝ défini par des inégalités : a ≤ x ≤ b ⇔ x ∈ [a ; b] ; a < x ≤ b ⇔ x ∈ ]a ; b] ; x ≥ a ⇔ x ∈ [a ; +∞[ ; x < a ⇔ x ∈ ]−∞ ; a[.", "Centre et rayon : |x − a| ≤ r ⇔ a − r ≤ x ≤ a + r ⇔ x ∈ [a − r ; a + r].", "a ≤ x ≤ b ⇔ |x − (a + b)/2| ≤ (b − a)/2 : centre (a + b)/2, rayon (b − a)/2.", "Distance : d(a ; b) = AB = |a − b| ; d(x ; 0) = |x| = OM."]})
_sec('Chapitre 2 : Polynômes', 'II. Racines et factorisation', {"h": "V. Racine d’un polynôme — Factorisation", "lines": ["α est une racine (un zéro) de P si P(α) = 0.", "Si α est une racine de P de degré n ≥ 1, alors P(x) = (x − α) × R(x) avec R de degré n − 1.", "Si α₁ ; α₂ ; … ; αₙ sont n racines de P(x) = aₙxⁿ + … + a₀, alors P(x) = aₙ(x − α₁)(x − α₂)…(x − αₙ).", "Pour trouver R : division euclidienne, identification des coefficients ou méthode de Hörner."]})
_sec('Chapitre 3 : Calcul vectoriel', 'I. Vecteurs', {"h": "Somme de vecteurs — Relation de Chasles", "lines": ["Pour tous points A, B, C du plan : AB→ + BC→ = AC→.", "Pour tout point O : AC→ = OC→ − OA→."]})
_sec('Chapitre 3 : Calcul vectoriel', 'I. Vecteurs', {"h": "Parallélogramme", "lines": ["ABCD est un parallélogramme de centre O ⇔ AB→ = DC→ et AD→ = BC→.", "⇔ AC→ = AB→ + AD→ ⇔ AO→ = OC→ et DO→ = OB→."]})
_sec('Chapitre 3 : Calcul vectoriel', 'II. Colinéarité', {"h": "Milieu et centre de gravité", "lines": ["I milieu de [AB] : AI→ = IB→ = ½AB→ ; IA→ + IB→ = 0→ ; pour tout M, MA→ + MB→ = 2MI→.", "Dans un triangle ABC, si I et J sont les milieux de [AB] et [AC] : IJ→ = ½BC→.", "G centre de gravité de ABC, A′ milieu de [BC] : GA→ + GB→ + GC→ = 0→ ; GA→ = −2GA′→ ; AG→ = (2/3)AA′→.", "Pour tout point M : MA→ + MB→ + MC→ = 3MG→."]})
_sec('Chapitre 4 : Géométrie analytique', 'II. Équations de droites', {"h": "Représentation paramétrique — Vecteur normal", "lines": ["(D) passant par A(x₀ ; y₀) de vecteur directeur u→(a ; b) : x = x₀ + at ; y = y₀ + bt (t ∈ ℝ).", "Un vecteur normal à (D) est un vecteur non nul orthogonal à sa direction ; (D) : ax + by + c = 0 a pour vecteur normal n→(a ; b).", "(D) // (D′) ⇔ n→ et n′→ colinéaires ; (D) ⊥ (D′) ⇔ n→ et n′→ orthogonaux."]})
_sec('Chapitre 4 : Géométrie analytique', 'III. Positions relatives', {"h": "V. Le cercle", "lines": ["Le cercle 𝒞 de centre Ω(x₀ ; y₀) et de rayon R a pour équation (x − x₀)² + (y − y₀)² = R².", "x² + y² = R² : cercle de centre O et de rayon R.", "Exemple : x² + y² − 2x − 3 = 0 ⇔ (x − 1)² + y² = 2² : cercle de centre Ω(1 ; 0) et de rayon 2."]})
_sec('Chapitre 5 : Équations et systèmes', 'III. Systèmes de deux équations', {"h": "Interprétation graphique", "lines": ["Chaque équation est celle d’une droite : droites sécantes → solution unique (le point commun) ; strictement parallèles → aucune solution ; confondues → infinité de solutions."], "fig": {"page": 40, "rect": [0.18, 0.505, 0.81, 0.855], "caption": "Solutions d’un système et position de deux droites"}})
_sec('Chapitre 5 (suite) : Inéquations', 'II. Inéquations du second degré', {"h": "II. Inéquations du second degré : signe de ax² + bx + c", "lines": ["Δ > 0 : signe de a à l’extérieur de [x₁ ; x₂], signe de −a entre x₁ et x₂.", "Δ = 0 : signe de a, nul en x₀ = −b/2a.", "Δ < 0 : toujours du signe de a.", "On résout d’abord l’équation associée, puis on lit le tableau de signes."]})
_sec('Chapitre 5 (suite) : Inéquations', 'III. Inéquations à deux inconnues', {"h": "IV. Inéquations à deux inconnues", "lines": ["La droite ax + by + c = 0 partage le plan en deux demi-plans ; l’un est l’ensemble des solutions de ax + by + c ≤ 0.", "On teste un point : 5x − 3y + 15 ≤ 0 ; avec O(0 ; 0) : 15 ≤ 0 est faux, donc la solution est le demi-plan fermé de frontière (AB) ne contenant pas O.", "Un système d’inéquations a pour solution l’intersection des demi-plans."]})
_sec('Chapitre 7 : Angles orientés — Trigonométrie', 'I. Radian et cercle trigonométrique', {"h": "Angles orientés", "lines": ["À tout réel x correspond un seul point M de (Γ) : x est une mesure en radian de l’angle (OA→ ; OM→).", "Les mesures de cet angle sont les réels x + 2kπ (k ∈ ℤ) : (OA→ ; OB→) = x [2π].", "Mesure principale : l’unique mesure α telle que −π < α ≤ π.", "Relation de Chasles : (u→ ; v→) + (v→ ; w→) = (u→ ; w→) [2π].", "Exemple : −31π/5 = −6π − π/5 : mesure principale −π/5."]})
_sec('Chapitre 8 : Généralités sur les fonctions', 'III. Parité et symétries', {"h": "III. Éléments de symétrie", "lines": ["Cf est symétrique par rapport au point A(a ; b) ⇔ pour tout x ∈ Df : 2a − x ∈ Df et f(2a − x) + f(x) = 2b.", "Cf est symétrique par rapport à la droite Δ : x = a ⇔ pour tout x ∈ Df : 2a − x ∈ Df et f(2a − x) = f(x).", "f est paire ⇔ pour tout x ∈ Df : −x ∈ Df et f(−x) = f(x) : Cf est symétrique par rapport à (Oy).", "f est impaire ⇔ pour tout x ∈ Df : −x ∈ Df et f(−x) = −f(x) : Cf est symétrique par rapport à O."]})
_sec('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', {"h": "Fonction carré : f(x) = x²", "lines": ["Df = ℝ ; f est paire : on l’étudie sur [0 ; +∞[.", "Pour 0 ≤ x₁ < x₂ : x₂² − x₁² = (x₂ − x₁)(x₂ + x₁) > 0 : f est croissante sur [0 ; +∞[ et décroissante sur ]−∞ ; 0].", "Sa courbe est une parabole de sommet O et d’axe (Oy) ; f(x) = ax² est croissante sur [0 ; +∞[ si a > 0 et décroissante si a < 0."]})
_sec('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', {"h": "Fonction cube : f(x) = x³", "lines": ["Df = ℝ ; f est impaire ; f est strictement croissante sur ℝ.", "Sa courbe est symétrique par rapport à l’origine O."]})
_sec('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', {"h": "Fonction racine carrée : f(x) = √x", "lines": ["Df = [0 ; +∞[ ; f est strictement croissante sur [0 ; +∞[.", "Pour 0 ≤ x₁ < x₂ : √x₂ − √x₁ = (x₂ − x₁)/(√x₂ + √x₁) > 0."]})
_sec('Chapitre 8 (suite) : Fonctions de référence', 'II. Fonctions de référence', {"h": "Fonction inverse : f(x) = 1/x", "lines": ["Df = ℝ* = ]−∞ ; 0[ ∪ ]0 ; +∞[ ; f est impaire.", "f est strictement décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[.", "Sa courbe est une hyperbole de centre O ; ses asymptotes sont les axes du repère."]})
_sec('Chapitre 9 : Produit scalaire', 'I. Définitions', {"h": "Produit scalaire et projection", "lines": ["Si C′ est le projeté orthogonal de C sur (AB) : AB→·AC→ = AB→·AC′→.", "AB→·AC→ = AB × AC′ si AB→ et AC′→ sont de même sens ; = −AB × AC′ s’ils sont de sens contraires ; = 0 si C′ = A."]})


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
