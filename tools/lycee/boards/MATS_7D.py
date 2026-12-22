# سبورة كاملة لكل درس من كتاب الرياضيات 7D
BOARDS = {'Chapitre 1 : Nombres complexes — forme algébrique, module, argument, équations': [{'h': 'Situation de départ',
                                                                                     'lines': ['L’équation x² + 1 = 0 n’a pas de solution réelle. En inventant un nombre i tel que '
                                                                                               'i² = −1, on peut résoudre toutes les équations du second degré.']},
                                                                                    {'h': 'I. Forme algébrique',
                                                                                     'lines': ['ℂ : ensemble des nombres z = a + ib avec a, b réels et i² = −1.',
                                                                                               'a = Re(z) partie réelle ; b = Im(z) partie imaginaire ; z réel si b = 0 ; '
                                                                                               'imaginaire pur si a = 0.',
                                                                                               'a + ib = a’ + ib’ ⇔ a = a’ et b = b’.',
                                                                                               'Opérations comme dans ℝ en remplaçant i² par −1.']},
                                                                                    {'h': 'II. Représentation géométrique',
                                                                                     'lines': ['Dans un repère orthonormé (O ; u⃗, v⃗), z = a + ib est l’affixe du point M(a ; b) '
                                                                                               'et du vecteur OM⃗.',
                                                                                               'Affixe de AB⃗ : z_B − z_A ; milieu de [AB] : (z_A + z_B)/2.']},
                                                                                    {'h': 'III. Conjugué',
                                                                                     'lines': ['z̄ = a − ib (symétrique de M par rapport à l’axe des abscisses).',
                                                                                               'z + z̄ = 2Re(z) ; z − z̄ = 2i Im(z) ; z z̄ = a² + b².',
                                                                                               'Conjugué d’une somme, d’un produit, d’un quotient = somme, produit, quotient des '
                                                                                               'conjugués.',
                                                                                               'z réel ⇔ z̄ = z ; z imaginaire pur ⇔ z̄ = −z.',
                                                                                               'Pour écrire un quotient sous forme algébrique, on multiplie par le conjugué du '
                                                                                               'dénominateur.']},
                                                                                    {'h': 'IV. Module et argument',
                                                                                     'lines': ['Module : |z| = √(a² + b²) = OM ; AB = |z_B − z_A|.',
                                                                                               '|zz’| = |z||z’| ; |z/z’| = |z|/|z’| ; |z + z’| ≤ |z| + |z’|.',
                                                                                               'Argument (z ≠ 0) : θ = (u⃗, OM⃗) [2π] avec cos θ = a/|z| et sin θ = b/|z|.',
                                                                                               'arg(zz’) = arg z + arg z’ ; arg(z/z’) = arg z − arg z’ ; arg(zⁿ) = n arg z [2π].',
                                                                                               'Forme trigonométrique : z = r(cos θ + i sin θ), r = |z|.']},
                                                                                    {'h': 'V. Équations du second degré',
                                                                                     'lines': ['az² + bz + c = 0 (a ≠ 0) ; Δ = b² − 4ac.',
                                                                                               'Coefficients réels : Δ > 0 : deux racines réelles ; Δ = 0 : une racine double '
                                                                                               '−b/2a ; Δ < 0 : deux racines complexes conjuguées (−b ± i√(−Δ))/2a.',
                                                                                               'Coefficients complexes : on cherche δ tel que δ² = Δ (δ = x + iy : x² − y² = Re Δ '
                                                                                               '; 2xy = Im Δ ; x² + y² = |Δ|), puis z = (−b ± δ)/2a.']},
                                                                                    {'h': 'À retenir',
                                                                                     'lines': ['i² = −1 ; z z̄ = |z|².',
                                                                                               '|z| = √(a² + b²) ; cos θ = a/|z|, sin θ = b/|z|.',
                                                                                               'Δ < 0 : z = (−b ± i√−Δ)/2a.']},
                                                                                    {'h': 'Application 1',
                                                                                     'lines': ['Écrire sous forme algébrique (2 + i)/(1 − i).',
                                                                                               'Solution : (2 + i)(1 + i)/((1 − i)(1 + i)) = (2 + 2i + i − 1)/2 = 1/2 + (3/2)i.']},
                                                                                    {'h': 'Application 2',
                                                                                     'lines': ['Module et argument de z = 1 + i√3, puis forme trigonométrique.',
                                                                                               'Solution : |z| = √(1 + 3) = 2 ; cos θ = 1/2, sin θ = √3/2 ⇒ θ = π/3 ; z = 2(cos '
                                                                                               'π/3 + i sin π/3).']},
                                                                                    {'h': 'Application 3',
                                                                                     'lines': ['Résoudre dans ℂ : z² − 2z + 5 = 0.',
                                                                                               'Solution : Δ = 4 − 20 = −16 = (4i)² ; z₁ = (2 + 4i)/2 = 1 + 2i ; z₂ = 1 − 2i.']}],
 'Chapitre 1 : Nombres complexes — forme exponentielle et géométrie': [{'h': 'Situation de départ',
                                                                        'lines': ['Multiplier un nombre complexe par i revient à faire tourner son point d’un quart de tour. Les '
                                                                                  'complexes sont un outil puissant pour la géométrie.']},
                                                                       {'h': 'I. Notation exponentielle',
                                                                        'lines': ['On note e^(iθ) = cos θ + i sin θ ; tout z ≠ 0 s’écrit z = r e^(iθ) (r = |z|, θ = arg z).',
                                                                                  'e^(iθ) × e^(iθ’) = e^(i(θ + θ’)) ; 1/e^(iθ) = e^(−iθ) ; (e^(iθ))ⁿ = e^(inθ).',
                                                                                  'Formule de Moivre : (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ.',
                                                                                  'Formules d’Euler : cos θ = (e^(iθ) + e^(−iθ))/2 ; sin θ = (e^(iθ) − e^(−iθ))/(2i) (utiles pour '
                                                                                  'linéariser).']},
                                                                       {'h': 'II. Interprétation géométrique',
                                                                        'lines': ['Pour A, B, C distincts : |(z_C − z_A)/(z_B − z_A)| = AC/AB et arg((z_C − z_A)/(z_B − z_A)) = '
                                                                                  '(AB⃗, AC⃗) [2π].',
                                                                                  'A, B, C alignés ⇔ (z_C − z_A)/(z_B − z_A) réel ; (AB) ⊥ (AC) ⇔ ce quotient est imaginaire pur.',
                                                                                  '|z − z_A| = R : cercle de centre A de rayon R ; |z − z_A| = |z − z_B| : médiatrice de [AB].']},
                                                                       {'h': 'III. Écritures complexes des transformations',
                                                                        'lines': ['Translation de vecteur d’affixe b : z’ = z + b.',
                                                                                  'Homothétie de centre Ω(ω), de rapport k : z’ − ω = k(z − ω).',
                                                                                  'Rotation de centre Ω, d’angle θ : z’ − ω = e^(iθ)(z − ω).']},
                                                                       {'h': 'À retenir',
                                                                        'lines': ['z = r e^(iθ) ; e^(iθ)e^(iθ’) = e^(i(θ+θ’)).',
                                                                                  'arg((z_C − z_A)/(z_B − z_A)) = (AB⃗, AC⃗).',
                                                                                  'Rotation : z’ − ω = e^(iθ)(z − ω).']},
                                                                       {'h': 'Application 1',
                                                                        'lines': ['Écrire (1 + i)⁸ sous forme algébrique.',
                                                                                  'Solution : 1 + i = √2 e^(iπ/4) ⇒ (1 + i)⁸ = (√2)⁸ e^(2iπ) = 16.']},
                                                                       {'h': 'Application 2',
                                                                        'lines': ['A(1), B(3 + 2i), C(−1 + 2i). Montrer que ABC est rectangle isocèle en A.',
                                                                                  'Solution : (z_C − z_A)/(z_B − z_A) = (−2 + 2i)/(2 + 2i) = (−2 + 2i)(2 − 2i)/8 = 8i/8 = i : '
                                                                                  'module 1 (AC = AB) et argument π/2 : triangle rectangle isocèle en A.']},
                                                                       {'h': 'Application 3',
                                                                        'lines': ['Écrire sous forme exponentielle z = −1 + i et en déduire z⁴.',
                                                                                  'Solution : |z| = √2, arg z = 3π/4 ⇒ z = √2 e^(3iπ/4) ; z⁴ = 4 e^(3iπ) = −4.']}],
 'Chapitre 2 : Limites, continuité et dérivation': [{'h': 'Situation de départ',
                                                     'lines': ['Peut-on prouver qu’une équation comme x³ + x − 1 = 0 a une solution sans la calculer ? Les limites, la continuité '
                                                               'et la dérivation donnent les outils nécessaires.']},
                                                    {'h': 'I. Opérations et formes indéterminées',
                                                     'lines': ['Les limites de sommes, produits et quotients se calculent par opérations sauf dans les cas indéterminés : ∞ − ∞, 0 '
                                                               '× ∞, ∞/∞, 0/0.',
                                                               'Pour lever l’indétermination : factoriser par le terme de plus haut degré, simplifier, multiplier par l’expression '
                                                               'conjuguée.',
                                                               'En ±∞, un polynôme a la limite de son terme de plus haut degré ; une fraction rationnelle celle du quotient des '
                                                               'termes de plus haut degré.']},
                                                    {'h': 'II. Théorèmes usuels sur les limites',
                                                     'lines': ['Comparaison : f ≥ g et lim g = +∞ ⇒ lim f = +∞.',
                                                               'Gendarmes : g ≤ f ≤ h et lim g = lim h = l ⇒ lim f = l.',
                                                               'Composée : lim_{x→a} u(x) = b et lim_{X→b} v(X) = c ⇒ lim_{x→a} v(u(x)) = c.',
                                                               'Asymptotes : verticale x = a (limite infinie en a), horizontale y = b, oblique y = ax + b (lim [f(x) − (ax + b)] = '
                                                               '0).']},
                                                    {'h': 'III. Continuité',
                                                     'lines': ['f continue en a : lim_{x→a} f(x) = f(a) ; les fonctions usuelles sont continues sur leur domaine.',
                                                               'Théorème des valeurs intermédiaires : f continue sur [a ; b], tout k entre f(a) et f(b) a au moins un antécédent '
                                                               'dans [a ; b].',
                                                               'Si de plus f est strictement monotone, l’équation f(x) = k a une solution unique.',
                                                               'Prolongement par continuité en a si lim_{x→a} f(x) = l finie.']},
                                                    {'h': 'IV. Dérivation',
                                                     'lines': ['f dérivable en a : lim_{h→0} (f(a + h) − f(a))/h = f’(a) finie ; tangente : y = f’(a)(x − a) + f(a).',
                                                               'Dérivées usuelles : (xⁿ)’ = nxⁿ⁻¹ ; (√x)’ = 1/(2√x) ; (1/x)’ = −1/x² ; (sin x)’ = cos x ; (cos x)’ = −sin x.',
                                                               '(uv)’ = u’v + uv’ ; (u/v)’ = (u’v − uv’)/v² ; (uⁿ)’ = nu’uⁿ⁻¹ ; (v∘u)’ = u’·v’∘u.',
                                                               'f’ > 0 sur I ⇒ f strictement croissante ; f’ < 0 ⇒ strictement décroissante ; f’ s’annule en changeant de signe ⇒ '
                                                               'extremum local.']},
                                                    {'h': 'À retenir',
                                                     'lines': ['Formes indéterminées : ∞ − ∞, 0 × ∞, ∞/∞, 0/0.',
                                                               'TVI + stricte monotonie ⇒ solution unique.',
                                                               'Tangente : y = f’(a)(x − a) + f(a).']},
                                                    {'h': 'Application 1',
                                                     'lines': ['Calculer lim_{x→+∞} (2x² − x + 3)/(x² + 1) et lim_{x→1} (x² − 1)/(x − 1).',
                                                               'Solution : même limite que 2x²/x² = 2 ; (x − 1)(x + 1)/(x − 1) = x + 1 → 2.']},
                                                    {'h': 'Application 2',
                                                     'lines': ['Montrer que x³ + x − 1 = 0 a une unique solution α dans [0 ; 1] ; encadrer α à 10⁻¹ près.',
                                                               'Solution : f(x) = x³ + x − 1 continue, f’(x) = 3x² + 1 > 0 ; f(0) = −1 < 0 < f(1) = 1 ⇒ α unique ; f(0,6) < 0 < '
                                                               'f(0,7) ⇒ 0,6 < α < 0,7.']},
                                                    {'h': 'Application 3',
                                                     'lines': ['Équation de la tangente à la courbe de f(x) = √x au point d’abscisse 4.',
                                                               'Solution : f(4) = 2 ; f’(x) = 1/(2√x) ⇒ f’(4) = 1/4 ; y = (1/4)(x − 4) + 2 = x/4 + 1.']}],
 'Chapitre 3 : Étude des fonctions': [{'h': 'Situation de départ', 'lines': ['Pour tracer avec précision la courbe d’une fonction, on suit toujours le même plan d’étude.']},
                                      {'h': 'I. Généralités',
                                       'lines': ['Domaine de définition ; parité (f(−x) = ±f(x)) ; périodicité.',
                                                 'Axe de symétrie x = a : f(2a − x) = f(x) ; centre de symétrie Ω(a ; b) : f(2a − x) + f(x) = 2b.']},
                                      {'h': 'II. Plan d’étude d’une fonction',
                                       'lines': ['1) Domaine de définition et réduction éventuelle (parité, périodicité).',
                                                 '2) Limites aux bornes et asymptotes.',
                                                 '3) Dérivée, signe de f’, tableau de variations.',
                                                 '4) Points particuliers : intersections avec les axes, tangentes remarquables, points d’inflexion (f’’ change de signe).',
                                                 '5) Position de la courbe par rapport à l’asymptote : signe de f(x) − (ax + b).',
                                                 '6) Tracé de la courbe.']},
                                      {'h': 'III. Fonction réciproque',
                                       'lines': ['Si f est continue et strictement monotone sur I, elle est une bijection de I sur f(I).',
                                                 'f⁻¹ a le même sens de variation que f ; sa courbe est symétrique de celle de f par rapport à la droite y = x.',
                                                 '(f⁻¹)’(y₀) = 1/f’(x₀) si y₀ = f(x₀) et f’(x₀) ≠ 0.']},
                                      {'h': 'IV. Exemple : f(x) = (x² + 1)/(x − 1)',
                                       'lines': ['D_f = ℝ \\ {1} ; f(x) = x + 1 + 2/(x − 1).',
                                                 'Asymptotes : x = 1 (verticale) et y = x + 1 (oblique) ; f(x) − (x + 1) = 2/(x − 1) : courbe au-dessus pour x > 1, au-dessous '
                                                 'pour x < 1.',
                                                 'f’(x) = (x² − 2x − 1)/(x − 1)² ; f’ s’annule en 1 ± √2 : maximum en 1 − √2, minimum en 1 + √2.',
                                                 'Centre de symétrie : Ω(1 ; 2), intersection des asymptotes.']},
                                      {'h': 'À retenir',
                                       'lines': ['Plan : domaine, limites, dérivée, variations, asymptotes, points particuliers, tracé.',
                                                 'Courbes de f et f⁻¹ symétriques par rapport à y = x.']},
                                      {'h': 'Application 1',
                                       'lines': ['Dresser le tableau de variations de f(x) = x³ − 3x + 1.',
                                                 'Solution : f’(x) = 3(x − 1)(x + 1) : f croissante sur ]−∞ ; −1], décroissante sur [−1 ; 1], croissante sur [1 ; +∞[ ; f(−1) = 3 '
                                                 '(maximum local), f(1) = −1 (minimum local) ; limites −∞ et +∞.']},
                                      {'h': 'Application 2',
                                       'lines': ['Montrer que f(x) = x³ − 3x + 1 a un point d’inflexion.',
                                                 'Solution : f’’(x) = 6x s’annule en 0 en changeant de signe : point d’inflexion I(0 ; 1) ; tangente y = −3x + 1.']},
                                      {'h': 'Application 3', 'lines': ['f(x) = 2x + 1 sur ℝ. Déterminer f⁻¹.', 'Solution : y = 2x + 1 ⇔ x = (y − 1)/2 : f⁻¹(x) = (x − 1)/2.']}],
 'Chapitre 4 : Fonctions logarithme népérien et exponentielle': [{'h': 'Situation de départ',
                                                                  'lines': ['Une population double tous les 10 ans. Au bout de combien d’années aura-t-elle été multipliée par 50 '
                                                                            '? Les fonctions ln et exp répondent à ce genre de question.']},
                                                                 {'h': 'I. Logarithme népérien',
                                                                  'lines': ['ln est la primitive sur ]0 ; +∞[ de x ↦ 1/x qui s’annule en 1 : ln 1 = 0 ; (ln x)’ = 1/x.',
                                                                            'ln(ab) = ln a + ln b ; ln(a/b) = ln a − ln b ; ln(1/a) = −ln a ; ln(aⁿ) = n ln a ; ln √a = ½ ln a.',
                                                                            'ln est strictement croissante : ln a = ln b ⇔ a = b ; ln a < ln b ⇔ a < b ; ln x > 0 ⇔ x > 1.',
                                                                            'Le nombre e vérifie ln e = 1 (e ≈ 2,718).',
                                                                            'Limites : lim_{x→0⁺} ln x = −∞ ; lim_{x→+∞} ln x = +∞ ; lim ln x / x = 0 (x→+∞) ; lim x ln x = 0 '
                                                                            '(x→0⁺) ; lim_{x→0} ln(1 + x)/x = 1.',
                                                                            '(ln u)’ = u’/u (u > 0) ; une primitive de u’/u est ln|u|.']},
                                                                 {'h': 'II. Exponentielle',
                                                                  'lines': ['exp est la bijection réciproque de ln : y = eˣ ⇔ x = ln y (y > 0).',
                                                                            'eˣ > 0 ; e⁰ = 1 ; eᵃ⁺ᵇ = eᵃeᵇ ; e⁻ᵃ = 1/eᵃ ; (eᵃ)ⁿ = eⁿᵃ ; ln(eˣ) = x ; e^(ln x) = x (x > 0).',
                                                                            '(eˣ)’ = eˣ ; (eᵘ)’ = u’eᵘ ; exp est strictement croissante.',
                                                                            'Limites : lim_{x→−∞} eˣ = 0 ; lim_{x→+∞} eˣ = +∞ ; lim eˣ/x = +∞ ; lim x eˣ = 0 (x→−∞) ; lim_{x→0} '
                                                                            '(eˣ − 1)/x = 1.',
                                                                            'Les courbes de ln et exp sont symétriques par rapport à la droite y = x.']},
                                                                 {'h': 'III. Puissances et croissances comparées',
                                                                  'lines': ['Pour a > 0 : aˣ = e^(x ln a) ; logarithme de base a : log_a x = ln x/ln a (log décimal : base 10).',
                                                                            'x^α = e^(α ln x) pour x > 0.',
                                                                            'En +∞ : l’exponentielle l’emporte sur les puissances, qui l’emportent sur le logarithme : lim eˣ/xⁿ = '
                                                                            '+∞ ; lim (ln x)/xⁿ = 0.']},
                                                                 {'h': 'À retenir',
                                                                  'lines': ['ln(ab) = ln a + ln b ; eᵃ⁺ᵇ = eᵃeᵇ.',
                                                                            '(ln u)’ = u’/u ; (eᵘ)’ = u’eᵘ.',
                                                                            'lim ln x/x = 0 ; lim eˣ/x = +∞.']},
                                                                 {'h': 'Application 1',
                                                                  'lines': ['Résoudre : ln(x − 1) + ln(x + 1) = ln 3.',
                                                                            'Solution : domaine x > 1 ; ln(x² − 1) = ln 3 ⇒ x² = 4 ⇒ x = 2 (x = −2 rejeté) : S = {2}.']},
                                                                 {'h': 'Application 2',
                                                                  'lines': ['Résoudre : e²ˣ − 3eˣ + 2 = 0.',
                                                                            'Solution : X = eˣ > 0 : X² − 3X + 2 = 0 ⇒ X = 1 ou X = 2 ⇒ x = 0 ou x = ln 2.']},
                                                                 {'h': 'Application 3',
                                                                  'lines': ['Une population double tous les 10 ans : P(t) = P₀ × 2^(t/10). Quand aura-t-elle été multipliée par 50 '
                                                                            '?',
                                                                            'Solution : 2^(t/10) = 50 ⇒ (t/10) ln 2 = ln 50 ⇒ t = 10 ln 50/ln 2 ≈ 56,4 ans.']}],
 'Chapitre 5 : Suites numériques — généralités, suites arithmétiques et géométriques': [{'h': 'Situation de départ',
                                                                                         'lines': ['Un capital de 100 000 MRU placé à 5 % par an : que devient-il au bout de 10 '
                                                                                                   'ans ? Les suites modélisent ces évolutions.']},
                                                                                        {'h': 'I. Généralités',
                                                                                         'lines': ['Une suite (uₙ) est définie de façon explicite uₙ = f(n) ou par récurrence uₙ₊₁ '
                                                                                                   '= f(uₙ) avec u₀ donné.',
                                                                                                   'Croissante : uₙ₊₁ ≥ uₙ ; décroissante : uₙ₊₁ ≤ uₙ (étude du signe de uₙ₊₁ − '
                                                                                                   'uₙ, ou de uₙ₊₁/uₙ si uₙ > 0).',
                                                                                                   'Majorée : uₙ ≤ M ; minorée : uₙ ≥ m ; bornée : les deux.']},
                                                                                        {'h': 'II. Raisonnement par récurrence',
                                                                                         'lines': ['Initialisation : la propriété P(n₀) est vraie.',
                                                                                                   'Hérédité : si P(n) est vraie pour un n ≥ n₀, alors P(n + 1) est vraie.',
                                                                                                   'Conclusion : P(n) est vraie pour tout n ≥ n₀.']},
                                                                                        {'h': 'III. Suites arithmétiques',
                                                                                         'lines': ['uₙ₊₁ = uₙ + r (r : raison) ; uₙ = u₀ + nr = uₚ + (n − p)r.',
                                                                                                   'Somme de termes consécutifs : S = (nombre de termes) × (premier + dernier)/2 ; '
                                                                                                   '1 + 2 + … + n = n(n + 1)/2.']},
                                                                                        {'h': 'IV. Suites géométriques',
                                                                                         'lines': ['uₙ₊₁ = q·uₙ (q : raison) ; uₙ = u₀ qⁿ = uₚ qⁿ⁻ᵖ.',
                                                                                                   'Somme (q ≠ 1) : S = premier terme × (1 − q^(nombre de termes))/(1 − q) ; 1 + q '
                                                                                                   '+ … + qⁿ = (1 − qⁿ⁺¹)/(1 − q).',
                                                                                                   'Suite périodique de période p : uₙ₊ₚ = uₙ.']},
                                                                                        {'h': 'À retenir',
                                                                                         'lines': ['Arithmétique : uₙ = u₀ + nr ; géométrique : uₙ = u₀qⁿ.',
                                                                                                   'Récurrence : initialisation + hérédité.']},
                                                                                        {'h': 'Application 1',
                                                                                         'lines': ['Un capital de 100 000 MRU est placé à 5 % par an. Exprimer Cₙ et calculer C₁₀.',
                                                                                                   'Solution : Cₙ₊₁ = 1,05 Cₙ : suite géométrique ; Cₙ = 100 000 × 1,05ⁿ ; C₁₀ ≈ '
                                                                                                   '162 889 MRU.']},
                                                                                        {'h': 'Application 2',
                                                                                         'lines': ['Calculer S = 3 + 7 + 11 + … + 79.',
                                                                                                   'Solution : arithmétique de raison 4 : 79 = 3 + 4(n − 1) ⇒ 20 termes ; S = 20 × '
                                                                                                   '(3 + 79)/2 = 820.']},
                                                                                        {'h': 'Application 3',
                                                                                         'lines': ['Montrer par récurrence que 1 + 2 + … + n = n(n + 1)/2.',
                                                                                                   'Solution : n = 1 : 1 = 1 × 2/2. Si vrai au rang n : 1 + … + n + (n + 1) = n(n '
                                                                                                   '+ 1)/2 + (n + 1) = (n + 1)(n + 2)/2 : vrai au rang n + 1.']}],
 'Chapitre 5 : Suites numériques — limites, convergence, suites adjacentes': [{'h': 'Situation de départ',
                                                                               'lines': ['On ajoute 1/2 + 1/4 + 1/8 + … sans fin : la somme dépasse-t-elle toute valeur ? La '
                                                                                         'notion de limite répond.']},
                                                                              {'h': 'I. Suite convergente',
                                                                               'lines': ['(uₙ) converge vers l si tout intervalle ouvert contenant l contient tous les uₙ à partir '
                                                                                         'd’un certain rang ; sinon elle diverge.',
                                                                                         'Si uₙ = f(n) et lim_{x→+∞} f(x) = l alors lim uₙ = l.',
                                                                                         'Opérations sur les limites comme pour les fonctions.']},
                                                                              {'h': 'II. Limites de référence',
                                                                               'lines': ['qⁿ : si q > 1, qⁿ → +∞ ; si −1 < q < 1, qⁿ → 0 ; si q = 1, qⁿ = 1 ; si q ≤ −1, pas de '
                                                                                         'limite.',
                                                                                         'Croissances comparées : pour a > 1 et α > 0 : aⁿ/n^α → +∞ ; (ln n)/n^α → 0.']},
                                                                              {'h': 'III. Théorèmes de convergence',
                                                                               'lines': ['Gendarmes : vₙ ≤ uₙ ≤ wₙ et lim vₙ = lim wₙ = l ⇒ lim uₙ = l.',
                                                                                         'Comparaison : uₙ ≥ vₙ et vₙ → +∞ ⇒ uₙ → +∞.',
                                                                                         'Convergence monotone : toute suite croissante et majorée converge ; toute suite '
                                                                                         'décroissante et minorée converge.',
                                                                                         'Si uₙ₊₁ = f(uₙ), uₙ → l et f continue en l, alors l = f(l).']},
                                                                              {'h': 'IV. Suites adjacentes',
                                                                               'lines': ['(uₙ) croissante, (vₙ) décroissante et lim (vₙ − uₙ) = 0 : suites adjacentes.',
                                                                                         'Théorème : deux suites adjacentes convergent vers la même limite l et uₙ ≤ l ≤ vₙ.']},
                                                                              {'h': 'À retenir',
                                                                               'lines': ['|q| < 1 ⇒ qⁿ → 0.',
                                                                                         'Croissante et majorée ⇒ convergente.',
                                                                                         'uₙ₊₁ = f(uₙ) : la limite vérifie l = f(l).']},
                                                                              {'h': 'Application 1',
                                                                               'lines': ['Limite de uₙ = (2n + 1)/(n + 3) et de vₙ = 3 × (1/2)ⁿ + 1.',
                                                                                         'Solution : uₙ → 2 ; (1/2)ⁿ → 0 ⇒ vₙ → 1.']},
                                                                              {'h': 'Application 2',
                                                                               'lines': ['Limite de uₙ = (sin n)/n.',
                                                                                         'Solution : −1/n ≤ uₙ ≤ 1/n et ±1/n → 0 ⇒ uₙ → 0 (gendarmes).']},
                                                                              {'h': 'Application 3',
                                                                               'lines': ['u₀ = 1 et uₙ₊₁ = ½uₙ + 1. On admet que (uₙ) converge. Trouver sa limite ; puis montrer '
                                                                                         'que vₙ = uₙ − 2 est géométrique.',
                                                                                         'Solution : l = l/2 + 1 ⇒ l = 2. vₙ₊₁ = ½uₙ + 1 − 2 = ½(uₙ − 2) = ½vₙ : géométrique de '
                                                                                         'raison ½, v₀ = −1 ⇒ uₙ = 2 − (½)ⁿ → 2.']}],
 'Chapitre 6 : Primitives et intégrale': [{'h': 'Situation de départ',
                                           'lines': ['Connaissant la vitesse d’un mobile à chaque instant, comment retrouver la distance parcourue ? Il faut « remonter » de la '
                                                     'dérivée à la fonction : c’est la primitive.']},
                                          {'h': 'I. Primitives',
                                           'lines': ['F est une primitive de f sur I si F’ = f sur I.',
                                                     'Toute fonction continue sur un intervalle admet des primitives ; elles diffèrent d’une constante : F + k.',
                                                     'Il existe une seule primitive prenant une valeur donnée en un point donné.']},
                                          {'h': 'II. Primitives usuelles',
                                           'lines': ['xⁿ → xⁿ⁺¹/(n + 1) (n ≠ −1) ; 1/x → ln|x| ; 1/x² → −1/x ; 1/√x → 2√x.',
                                                     'eˣ → eˣ ; cos x → sin x ; sin x → −cos x ; 1 + tan²x → tan x.',
                                                     'Composées : u’uⁿ → uⁿ⁺¹/(n + 1) ; u’/u → ln|u| ; u’/√u → 2√u ; u’eᵘ → eᵘ ; u’cos u → sin u ; u’ sin u → −cos u.']},
                                          {'h': 'III. Intégrale',
                                           'lines': ['Si F est une primitive de f continue sur [a ; b] : ∫ₐᵇ f(x) dx = F(b) − F(a) = [F(x)]ₐᵇ.',
                                                     'Pour f ≥ 0 : ∫ₐᵇ f(x) dx est l’aire (en unités d’aire) du domaine entre la courbe, l’axe des abscisses et les droites x = a, '
                                                     'x = b.',
                                                     'x ↦ ∫ₐˣ f(t) dt est la primitive de f qui s’annule en a.']},
                                          {'h': 'IV. Propriétés',
                                           'lines': ['Linéarité : ∫(αf + βg) = α∫f + β∫g.',
                                                     'Chasles : ∫ₐᶜ f = ∫ₐᵇ f + ∫_b^c f ; ∫_b^a f = −∫ₐᵇ f.',
                                                     'Positivité : f ≥ 0 sur [a ; b] (a ≤ b) ⇒ ∫ₐᵇ f ≥ 0 ; f ≤ g ⇒ ∫f ≤ ∫g ; |∫f| ≤ ∫|f|.',
                                                     'Inégalité de la moyenne : m ≤ f ≤ M ⇒ m(b − a) ≤ ∫ₐᵇ f ≤ M(b − a) ; valeur moyenne μ = (1/(b − a)) ∫ₐᵇ f.',
                                                     'f paire : ∫₋ₐᵃ f = 2∫₀ᵃ f ; f impaire : ∫₋ₐᵃ f = 0 ; f de période T : ∫ₐ^(a+T) f = ∫₀ᵀ f.']},
                                          {'h': 'À retenir', 'lines': ['F’ = f ; ∫ₐᵇ f = F(b) − F(a).', 'u’uⁿ → uⁿ⁺¹/(n + 1) ; u’/u → ln|u| ; u’eᵘ → eᵘ.', 'Aire = ∫ f si f ≥ 0.']},
                                          {'h': 'Application 1',
                                           'lines': ['Déterminer la primitive F de f(x) = 3x² − 4x + 1 telle que F(1) = 2.',
                                                     'Solution : F(x) = x³ − 2x² + x + k ; F(1) = 0 + k = 2 ⇒ F(x) = x³ − 2x² + x + 2.']},
                                          {'h': 'Application 2', 'lines': ['Calculer I = ∫₀¹ 2x/(x² + 1) dx.', 'Solution : de la forme u’/u : I = [ln(x² + 1)]₀¹ = ln 2.']},
                                          {'h': 'Application 3',
                                           'lines': ['Calculer l’aire du domaine limité par la courbe de f(x) = x², l’axe (Ox) et les droites x = 0 et x = 3.',
                                                     'Solution : A = ∫₀³ x² dx = [x³/3]₀³ = 9 unités d’aire.']}],
 'Chapitre 6 : Techniques d’intégration et calcul d’aires': [{'h': 'Situation de départ',
                                                              'lines': ['Comment calculer ∫ x eˣ dx, alors que x eˣ n’est la dérivée d’aucune fonction usuelle évidente ? Et '
                                                                        'comment calculer l’aire comprise entre deux courbes ?']},
                                                             {'h': 'I. Intégration par parties',
                                                              'lines': ['Si u et v sont dérivables à dérivées continues sur [a ; b] : ∫ₐᵇ u(x)v’(x) dx = [u(x)v(x)]ₐᵇ − ∫ₐᵇ '
                                                                        'u’(x)v(x) dx.',
                                                                        'On choisit u qui se simplifie en dérivant (polynôme, ln) et v’ facile à intégrer (eˣ, cos, sin).']},
                                                             {'h': 'II. Changement de variable',
                                                              'lines': ['∫ₐᵇ f(u(x)) u’(x) dx = ∫_{u(a)}^{u(b)} f(t) dt.',
                                                                        'Linéarisation : cos²x = (1 + cos 2x)/2 ; sin²x = (1 − cos 2x)/2 (ou formules d’Euler).']},
                                                             {'h': 'III. Calcul d’aires',
                                                              'lines': ['Aire entre la courbe de f, l’axe (Ox) et x = a, x = b : A = ∫ₐᵇ |f(x)| dx.',
                                                                        'Aire entre deux courbes (f ≥ g sur [a ; b]) : A = ∫ₐᵇ (f(x) − g(x)) dx.',
                                                                        'Unité d’aire : u.a = ‖i⃗‖ × ‖j⃗‖ (en cm²).']},
                                                             {'h': 'À retenir', 'lines': ['IPP : ∫uv’ = [uv] − ∫u’v.', 'Aire entre deux courbes : ∫(f − g).']},
                                                             {'h': 'Application 1',
                                                              'lines': ['Calculer I = ∫₀¹ x eˣ dx.',
                                                                        'Solution : u = x, v’ = eˣ ⇒ u’ = 1, v = eˣ : I = [x eˣ]₀¹ − ∫₀¹ eˣ dx = e − (e − 1) = 1.']},
                                                             {'h': 'Application 2',
                                                              'lines': ['Calculer J = ∫₁ᵉ ln x dx.',
                                                                        'Solution : u = ln x, v’ = 1 ⇒ u’ = 1/x, v = x : J = [x ln x]₁ᵉ − ∫₁ᵉ 1 dx = e − (e − 1) = 1.']},
                                                             {'h': 'Application 3',
                                                              'lines': ['Calculer l’aire du domaine limité par les courbes y = x et y = x² entre x = 0 et x = 1.',
                                                                        'Solution : sur [0 ; 1], x ≥ x² ; A = ∫₀¹ (x − x²) dx = 1/2 − 1/3 = 1/6 u.a.']}],
 'Chapitre 7 : Équations différentielles': [{'h': 'Situation de départ',
                                             'lines': ['Une tasse de thé refroidit d’autant plus vite qu’elle est chaude. Ce phénomène se traduit par une équation reliant une '
                                                       'fonction à sa dérivée.']},
                                            {'h': 'I. Équation y’ = ay',
                                             'lines': ['Les solutions de y’ = ay (a réel) sont les fonctions y(x) = C e^(ax), C ∈ ℝ.',
                                                       'Avec la condition y(x₀) = y₀ il existe une solution unique : y(x) = y₀ e^(a(x − x₀)).']},
                                            {'h': 'II. Équation y’ = ay + b',
                                             'lines': ['Solution particulière constante (a ≠ 0) : y₀ = −b/a.',
                                                       'Solutions générales : y(x) = C e^(ax) − b/a.',
                                                       'Plus généralement y’ = ay + f(x) : solution = solution générale de y’ = ay + une solution particulière.']},
                                            {'h': 'III. Équation y’’ + ω²y = 0',
                                             'lines': ['Solutions : y(x) = A cos ωx + B sin ωx (= R cos(ωx + φ)).',
                                                       'Les conditions initiales y(0) et y’(0) déterminent A et B (oscillations harmoniques).']},
                                            {'h': 'IV. Équation ay’’ + by’ + cy = 0',
                                             'lines': ['Équation caractéristique : ar² + br + c = 0 ; Δ = b² − 4ac.',
                                                       'Δ > 0 (racines r₁, r₂) : y = A e^(r₁x) + B e^(r₂x).',
                                                       'Δ = 0 (racine double r) : y = (Ax + B) e^(rx).',
                                                       'Δ < 0 (racines α ± iβ) : y = e^(αx)(A cos βx + B sin βx).']},
                                            {'h': 'À retenir',
                                             'lines': ['y’ = ay ⇒ y = Ce^(ax) ; y’ = ay + b ⇒ y = Ce^(ax) − b/a.',
                                                       'y’’ + ω²y = 0 ⇒ y = A cos ωx + B sin ωx.',
                                                       'ay’’ + by’ + cy = 0 : équation caractéristique.']},
                                            {'h': 'Application 1',
                                             'lines': ['Résoudre y’ = −2y + 6 avec y(0) = 1.', 'Solution : y = C e^(−2x) + 3 ; y(0) = C + 3 = 1 ⇒ C = −2 : y = 3 − 2e^(−2x).']},
                                            {'h': 'Application 2',
                                             'lines': ['Résoudre y’’ + 4y = 0 avec y(0) = 1 et y’(0) = 2.',
                                                       'Solution : y = A cos 2x + B sin 2x ; y(0) = A = 1 ; y’(0) = 2B = 2 ⇒ B = 1 : y = cos 2x + sin 2x.']},
                                            {'h': 'Application 3',
                                             'lines': ['Résoudre y’’ − 3y’ + 2y = 0.', 'Solution : r² − 3r + 2 = 0 ⇒ r = 1 ou r = 2 : y = A eˣ + B e²ˣ (A, B réels).']}],
 'Chapitre 8 : Dénombrement, probabilités et loi binomiale': [{'h': 'Situation de départ',
                                                               'lines': ['On tire au hasard 3 élèves dans une classe de 30 pour former un comité. Combien de comités possibles ? '
                                                                         'Quelle est la chance qu’un élève donné en fasse partie ?']},
                                                              {'h': 'I. Dénombrement',
                                                               'lines': ['Cardinal d’un produit cartésien : card(A × B) = card A × card B.',
                                                                         'p-listes d’un ensemble à n éléments : nᵖ.',
                                                                         'Arrangements (p éléments distincts ordonnés) : Aₙᵖ = n!/(n − p)! ; permutations : n!.',
                                                                         'Combinaisons (parties à p éléments) : Cₙᵖ = n!/(p!(n − p)!).',
                                                                         'Cₙᵖ = Cₙⁿ⁻ᵖ ; Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ (triangle de Pascal).',
                                                                         'Binôme de Newton : (a + b)ⁿ = Σₖ Cₙᵏ aᵏ bⁿ⁻ᵏ.']},
                                                              {'h': 'II. Probabilités',
                                                               'lines': ['Univers Ω, événements, événement contraire Ā : P(Ā) = 1 − P(A).',
                                                                         'P(A ∪ B) = P(A) + P(B) − P(A ∩ B).',
                                                                         'Équiprobabilité : P(A) = card A / card Ω.']},
                                                              {'h': 'III. Probabilité conditionnelle et indépendance',
                                                               'lines': ['P_B(A) = P(A ∩ B)/P(B) (P(B) ≠ 0) ; P(A ∩ B) = P(B) × P_B(A).',
                                                                         'Formule des probabilités totales : si B₁, …, Bₙ forment une partition : P(A) = Σ P(Bᵢ) P_{Bᵢ}(A) (arbre '
                                                                         'pondéré).',
                                                                         'A et B indépendants ⇔ P(A ∩ B) = P(A) × P(B).']},
                                                              {'h': 'IV. Variable aléatoire et loi binomiale',
                                                               'lines': ['Loi d’une variable X : les valeurs xᵢ et les probabilités pᵢ ; E(X) = Σ xᵢpᵢ ; V(X) = Σ pᵢ(xᵢ − E)² ; σ '
                                                                         '= √V.',
                                                                         'Épreuve de Bernoulli : succès (probabilité p) ou échec.',
                                                                         'n épreuves identiques et indépendantes : X = nombre de succès suit B(n ; p) : P(X = k) = Cₙᵏ pᵏ (1 − '
                                                                         'p)ⁿ⁻ᵏ.',
                                                                         'E(X) = np ; V(X) = np(1 − p).']},
                                                              {'h': 'À retenir',
                                                               'lines': ['Cₙᵖ = n!/(p!(n − p)!) ; Aₙᵖ = n!/(n − p)!.',
                                                                         'P_B(A) = P(A ∩ B)/P(B).',
                                                                         'Binomiale : P(X = k) = Cₙᵏ pᵏ(1 − p)ⁿ⁻ᵏ ; E = np.']},
                                                              {'h': 'Application 1',
                                                               'lines': ['Combien de comités de 3 élèves dans une classe de 30 ? Probabilité qu’un élève donné en fasse partie ?',
                                                                         'Solution : C₃₀³ = 4 060 ; comités le contenant : C₂₉² = 406 ; P = 406/4 060 = 1/10.']},
                                                              {'h': 'Application 2',
                                                               'lines': ['Une urne contient 4 boules rouges et 6 noires. On tire successivement sans remise deux boules. '
                                                                         'Probabilité d’avoir deux rouges ?',
                                                                         'Solution : P = (4/10) × (3/9) = 12/90 = 2/15.']},
                                                              {'h': 'Application 3',
                                                               'lines': ['On lance 5 fois un dé équilibré. X = nombre de 6 obtenus. Calculer P(X = 2) et E(X).',
                                                                         'Solution : X suit B(5 ; 1/6) ; P(X = 2) = C₅² (1/6)²(5/6)³ = 10 × 125/7 776 ≈ 0,161 ; E(X) = 5/6.']}],
 'Chapitre 8 : Lois continues, fluctuation et estimation': [{'h': 'Situation de départ',
                                                             'lines': ['La durée de vie d’une ampoule peut prendre n’importe quelle valeur positive. Comment calculer la '
                                                                       'probabilité qu’elle dure plus de 1 000 heures ?']},
                                                            {'h': 'I. Loi à densité',
                                                             'lines': ['X continue sur I a pour densité f (f ≥ 0, ∫_I f = 1) si P(a ≤ X ≤ b) = ∫ₐᵇ f(t) dt.',
                                                                       'P(X = a) = 0 ; les inégalités larges ou strictes donnent la même probabilité.',
                                                                       'Espérance : E(X) = ∫_I t f(t) dt.']},
                                                            {'h': 'II. Loi uniforme sur [a ; b]',
                                                             'lines': ['Densité f(t) = 1/(b − a) sur [a ; b].', 'P(c ≤ X ≤ d) = (d − c)/(b − a) ; E(X) = (a + b)/2.']},
                                                            {'h': 'III. Loi exponentielle de paramètre λ > 0',
                                                             'lines': ['Densité f(t) = λe^(−λt) sur [0 ; +∞[.',
                                                                       'P(X ≤ t) = 1 − e^(−λt) ; P(X > t) = e^(−λt) ; E(X) = 1/λ.',
                                                                       'Absence de mémoire : P_{X>t}(X > t + h) = P(X > h).']},
                                                            {'h': 'IV. Loi normale',
                                                             'lines': ['Loi normale centrée réduite N(0 ; 1) : densité (1/√(2π)) e^(−t²/2), courbe en cloche symétrique ; P(−1,96 '
                                                                       '≤ Z ≤ 1,96) ≈ 0,95.',
                                                                       'X suit N(μ ; σ²) ⇔ Z = (X − μ)/σ suit N(0 ; 1).',
                                                                       'P(μ − σ ≤ X ≤ μ + σ) ≈ 0,68 ; P(μ − 2σ ≤ X ≤ μ + 2σ) ≈ 0,95.']},
                                                            {'h': 'V. Fluctuation et estimation',
                                                             'lines': ['Intervalle de fluctuation au seuil 95 % d’une fréquence (n ≥ 30, np ≥ 5, n(1 − p) ≥ 5) : [p − 1,96√(p(1 − '
                                                                       'p)/n) ; p + 1,96√(p(1 − p)/n)].',
                                                                       'Prise de décision : si la fréquence observée f est hors de cet intervalle, on rejette l’hypothèse sur p '
                                                                       '(risque 5 %).',
                                                                       'Intervalle de confiance au niveau 95 % : [f − 1/√n ; f + 1/√n].']},
                                                            {'h': 'À retenir',
                                                             'lines': ['P(a ≤ X ≤ b) = ∫ₐᵇ f.',
                                                                       'Exponentielle : P(X > t) = e^(−λt), E = 1/λ.',
                                                                       'Confiance : [f − 1/√n ; f + 1/√n].']},
                                                            {'h': 'Application 1',
                                                             'lines': ['La durée de vie X (heures) d’une ampoule suit une loi exponentielle d’espérance 2 000 h. Calculer P(X > 1 '
                                                                       '000).',
                                                                       'Solution : λ = 1/2 000 ; P(X > 1 000) = e^(−0,5) ≈ 0,61.']},
                                                            {'h': 'Application 2',
                                                             'lines': ['X suit la loi uniforme sur [0 ; 10]. Calculer P(2 ≤ X ≤ 5) et E(X).',
                                                                       'Solution : P = 3/10 = 0,3 ; E(X) = 5.']},
                                                            {'h': 'Application 3',
                                                             'lines': ['Sur 400 personnes interrogées, 220 préfèrent un produit. Donner un intervalle de confiance à 95 % de la '
                                                                       'proportion p.',
                                                                       'Solution : f = 0,55 ; 1/√400 = 0,05 ⇒ p ∈ [0,50 ; 0,60].']}]}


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


_fig('Chapitre 1 : Nombres complexes — forme algébrique, module, argument, équations', 'II. Représentation', 9, [0.67, 0.639, 0.898, 0.791], 'Point M d’affixe z = x + iy et vecteur OM⃗')
_fig('Chapitre 1 : Nombres complexes — forme algébrique, module, argument, équations', 'IV. Module', 12, [0.673, 0.51, 0.916, 0.657], 'Module |z| et argument θ : x = |z|cos θ, y = |z|sin θ')
_fig('Chapitre 1 : Nombres complexes — forme exponentielle et géométrie', 'II. Interprétation', 18, [0.482, 0.451, 0.793, 0.639], 'Exemple 13 : ensemble des points M tels que Z soit réel')
_fig('Chapitre 2 : Limites, continuité et dérivation', 'IV. Dérivation', 27, [0.744, 0.273, 0.938, 0.422], 'Courbes de f et f⁻¹ symétriques par rapport à y = x')
_fig('Chapitre 2 : Limites, continuité et dérivation', 'IV. Dérivation', 29, [0.662, 0.7, 0.933, 0.887], 'Courbe avec points anguleux (demi-tangentes)')
_fig('Chapitre 3 : Étude des fonctions', 'I. Généralités', 36, [0.133, 0.522, 0.47, 0.651], 'Fonction paire : courbe symétrique par rapport à (Oy)')
_fig('Chapitre 3 : Étude des fonctions', 'I. Généralités', 36, [0.529, 0.518, 0.856, 0.664], 'Fonction impaire : courbe symétrique par rapport à O')
_fig('Chapitre 3 : Étude des fonctions', 'II. Plan', 38, [0.578, 0.593, 0.842, 0.762], 'Asymptote oblique y = ax + b')
_fig('Chapitre 3 : Étude des fonctions', 'III. Fonction réciproque', 39, [0.701, 0.548, 0.941, 0.713], 'Courbe de la réciproque f⁻¹')
_fig('Chapitre 3 : Étude des fonctions', 'IV. Exemple', 40, [0.196, 0.312, 0.854, 0.705], 'Représentation graphique de f(x) = (x² + 1)/(x − 1)')
_fig('Chapitre 4 : Fonctions logarithme népérien et exponentielle', 'I. Logarithme', 48, [0.315, 0.543, 0.705, 0.747], 'Courbe de la fonction ln')
_fig('Chapitre 4 : Fonctions logarithme népérien et exponentielle', 'II. Exponentielle', 50, [0.399, 0.631, 0.718, 0.798], 'Courbes de exp et ln symétriques par rapport à y = x')
_fig('Chapitre 5 : Suites numériques — généralités, suites arithmétiques et géométriques', 'I. Généralités', 60, [0.523, 0.355, 0.933, 0.646], 'Représentation d’une suite récurrente wₙ₊₁ = f(wₙ)')
_fig('Chapitre 5 : Suites numériques — limites, convergence, suites adjacentes', 'III. Théorèmes', 67, [0.642, 0.305, 0.925, 0.487], 'Suite récurrente convergente vers le point fixe')
_fig('Chapitre 6 : Primitives et intégrale', 'III. Intégrale', 81, [0.653, 0.048, 0.913, 0.187], 'Intégrale et aire sous la courbe')
_fig('Chapitre 6 : Primitives et intégrale', 'IV. Propriétés', 82, [0.624, 0.239, 0.892, 0.374], 'Intégrale d’une fonction paire sur [−a ; a]')
_fig('Chapitre 6 : Primitives et intégrale', 'IV. Propriétés', 82, [0.631, 0.379, 0.899, 0.514], 'Intégrale d’une fonction impaire sur [−a ; a]')
_fig('Chapitre 6 : Techniques d’intégration et calcul d’aires', 'III. Calcul', 83, [0.647, 0.774, 0.869, 0.93], 'Aire entre deux courbes')
_fig('Chapitre 7 : Équations différentielles', 'III. Équation y’’', 93, [0.514, 0.68, 0.9, 0.837], 'Oscillateur ressort–solide : x’’ + ω²x = 0')
_fig('Chapitre 8 : Dénombrement, probabilités et loi binomiale', 'IV. Variable', 102, [0.593, 0.582, 0.791, 0.755], 'Variable aléatoire X : nombre de « Pile » en trois lancers')


# ── أسطر ناقصة مقارنة بخلاصة الكتاب (مراجعة مختص الرياضيات) ──
def _addl2(t, h, lines):
    s = next(s for s in BOARDS[t] if s["h"].startswith(h) and s.get("lines"))
    s["lines"] = s["lines"] + lines


_addl2('Chapitre 4 : Fonctions logarithme népérien et exponentielle', "III. Puissances", ["(aˣ)’ = (ln a) aˣ ; aᵇ = e^(b ln a) (a > 0)."])
_addl2('Chapitre 6 : Primitives et intégrale', "III. Intégrale", ["Si u et v sont dérivables : F(x) = ∫_u(x)^v(x) f(t) dt a pour dérivée F’(x) = v’(x) f(v(x)) − u’(x) f(u(x))."])
_addl2('Chapitre 7 : Équations différentielles', "IV. Équation", ["Il existe une unique solution vérifiant y(x₀) = y₀ et y’(x₀) = y’₀."])
_addl2('Chapitre 8 : Dénombrement, probabilités et loi binomiale', "IV. Variable", ["Fonction de répartition : F(x) = P(X ≤ x) ; formule de König : V(X) = E(X²) − E(X)²."])
_addl2("Chapitre 5 : Suites numériques — limites, convergence, suites adjacentes", "I. Suite convergente", ["La réciproque est fausse : uₙ = sin(πn) = 0 converge vers 0 alors que x ↦ sin(πx) n’a pas de limite en +∞."])
