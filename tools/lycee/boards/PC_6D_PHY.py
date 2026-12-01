# سبورة كاملة لكل درس (نفس محتوى كتاب 6C، والرسوم من صفحات كتاب 6D)
BOARDS = {'Physique – Chapitre I : Cinématique — référentiel, position, vitesse, accélération': [{'h': 'Situation de départ',
                                                                                         'lines': ['Fatimetou dort dans une voiture qui roule : est-elle en mouvement ou au repos '
                                                                                                   '?']},
                                                                                        {'h': 'I. Relativité du mouvement',
                                                                                         'lines': ['La cinématique étudie les mouvements sans s’occuper de leurs causes.',
                                                                                                   'Un objet est en mouvement par rapport à un autre si sa position change par '
                                                                                                   'rapport à lui.',
                                                                                                   'La passagère est en mouvement par rapport à la route mais immobile par rapport '
                                                                                                   'à la voiture.',
                                                                                                   'Mouvement et repos dépendent du référentiel choisi.']},
                                                                                        {'h': 'II. Référentiels',
                                                                                         'lines': ['Référentiel : solide de référence par rapport auquel on étudie le mouvement.',
                                                                                                   'Terrestre (local, du laboratoire) : mouvements à la surface de la Terre.',
                                                                                                   'Géocentrique : centre de la Terre + trois étoiles lointaines : satellites, '
                                                                                                   'Lune.',
                                                                                                   'De Copernic (héliocentrique) : centre du système solaire + trois étoiles : '
                                                                                                   'planètes, comètes.',
                                                                                                   'Sans précision, il s’agit du référentiel terrestre.'],
                                                                                         'fig': {'page': 12,
                                                                                                 'rect': [0.616, 0.227, 0.886, 0.407],
                                                                                                 'caption': 'Référentiel géocentrique : centre de la Terre et étoiles lointaines'}},
                                                                                        {'h': 'III. Repères, mobile et trajectoire',
                                                                                         'lines': ['Repère d’espace (O, i⃗, j⃗, k⃗) lié au référentiel, vecteurs unitaires et '
                                                                                                   'orthogonaux.',
                                                                                                   'Repère de temps : une origine des dates (t = 0) et une unité, la seconde.',
                                                                                                   'Point matériel : corps de petites dimensions devant sa trajectoire.',
                                                                                                   'Trajectoire : ensemble des positions successives ; rectiligne si c’est une '
                                                                                                   'droite, curviligne sinon.',
                                                                                                   'Abscisse curviligne s = arc M₀M (ex. de Nouakchott à Rosso : s = 204 km).']},
                                                                                        {'h': 'IV. Vecteur position',
                                                                                         'lines': ['OM⃗ = x i⃗ + y j⃗ + z k⃗ ; OM = √(x² + y² + z²).',
                                                                                                   'x = f(t), y = g(t), z = h(t) : équations horaires (paramétriques) du '
                                                                                                   'mouvement.',
                                                                                                   'Exemple : x = 4 m, y = 11 m ⇒ OM = √137 ≈ 11,7 m.']},
                                                                                        {'h': 'V. Vecteur vitesse',
                                                                                         'lines': ['Vitesse moyenne : V⃗m = ΔOM⃗/Δt = (OM⃗₂ − OM⃗₁)/(t₂ − t₁).',
                                                                                                   'Vitesse instantanée : V⃗ = dOM⃗/dt ; Vx = dx/dt, Vy = dy/dt, Vz = dz/dt ; V = '
                                                                                                   '√(Vx² + Vy² + Vz²) (m·s⁻¹).',
                                                                                                   'Caractéristiques : origine la position du mobile ; direction tangente à la '
                                                                                                   'trajectoire ; sens du mouvement.']},
                                                                                        {'h': 'VI. Vecteur accélération',
                                                                                         'lines': ['Accélération moyenne : a⃗m = ΔV⃗/Δt ; instantanée : a⃗ = dV⃗/dt = d²OM⃗/dt² '
                                                                                                   '(m·s⁻²).',
                                                                                                   'ax = dVx/dt = d²x/dt² … ; a = √(ax² + ay² + az²).',
                                                                                                   'Base de Frenet (τ⃗, n⃗) : aₜ = dV/dt (variation de la valeur de la vitesse), '
                                                                                                   'aₙ = V²/ρ (variation de la direction) ; cercle : ρ = R.',
                                                                                                   'Mouvement accéléré si a⃗·V⃗ > 0 ; retardé si a⃗·V⃗ < 0.'],
                                                                                         'fig': {'page': 20,
                                                                                                 'rect': [0.659, 0.641, 0.899, 0.8],
                                                                                                 'caption': 'Base de Frenet : vecteurs τ⃗ et n⃗ en un point de la trajectoire'}},
                                                                                        {'h': 'À retenir',
                                                                                         'lines': ['Le mouvement est relatif au référentiel.',
                                                                                                   'V⃗ = dOM⃗/dt (tangente à la trajectoire) ; a⃗ = dV⃗/dt.',
                                                                                                   'aₜ = dV/dt ; aₙ = V²/ρ.']},
                                                                                        {'h': 'Application 1',
                                                                                         'lines': ['Les équations horaires d’un mobile sont x = 2t et y = 4t + 3 (SI). Donner les '
                                                                                                   'positions à t = 0 et t = 2 s, et la distance OM à t = 2 s.',
                                                                                                   'Solution : t = 0 : (0 ; 3) ; t = 2 s : (4 ; 11) ; OM = √(16 + 121) = √137 ≈ '
                                                                                                   '11,7 m.']},
                                                                                        {'h': 'Application 2',
                                                                                         'lines': ['x = 2t et y = −0,4t³ (SI). Calculer V⃗ et a⃗ à t = 1 s.',
                                                                                                   'Solution : Vx = 2, Vy = −1,2t² ⇒ à 1 s : V = √(4 + 1,44) ≈ 2,33 m·s⁻¹. ax = 0, '
                                                                                                   'ay = −2,4t ⇒ a = 2,4 m·s⁻².']},
                                                                                        {'h': 'Application 3',
                                                                                         'lines': ['x = 2t + 1 et y = t² (SI). Trouver l’équation de la trajectoire, puis V₀ et a.',
                                                                                                   'Solution : t = (x − 1)/2 ⇒ y = (x − 1)²/4 : parabole. V⃗ = 2 i⃗ + 2t j⃗ ⇒ V₀ = '
                                                                                                   '2 m·s⁻¹. a⃗ = 2 j⃗ ⇒ a = 2 m·s⁻² (constante).']}],
 'Physique – Chapitre I : Mouvements rectilignes et circulaires': [{'h': 'Situation de départ',
                                                                    'lines': ['Une moto démarre et atteint 72 km/h en 10 s. Comment décrire son mouvement par une équation ?']},
                                                                   {'h': 'I. Enregistrements chronographiques',
                                                                    'lines': ['Sur une table à coussin d’air, on enregistre les positions M₀, M₁, M₂… d’un mobile à intervalles de '
                                                                              'temps égaux τ.',
                                                                              'Vitesse au point Mᵢ : Vᵢ = Mᵢ₋₁Mᵢ₊₁ / (2τ).',
                                                                              'Accélération au point Mᵢ : aᵢ = (Vᵢ₊₁ − Vᵢ₋₁)/(2τ).',
                                                                              'Exemple : M₃M₅ = 1,9 cm et 2τ = 0,04 s ⇒ V₄ = 47,5 cm·s⁻¹.'],
                                                                    'fig': {'page': 22,
                                                                            'rect': [0.67, 0.18, 0.89, 0.49],
                                                                            'caption': 'Enregistrement des positions successives d’un mobile'}},
                                                                   {'h': 'II. Mouvement rectiligne uniforme (M.R.U)',
                                                                    'lines': ['Trajectoire droite et vitesse constante : a = 0, V = constante.',
                                                                              'Équation horaire : x = V t + x₀ (x₀ : abscisse à t = 0) ; si x₀ = 0 : x = V t.',
                                                                              'Exemple : x₁ = 2 m à t₁ = 2 s et x₂ = 6 m à t₂ = 4 s ⇒ V = 2 m·s⁻¹ et x = 2t − 2.']},
                                                                   {'h': 'III. Mouvement rectiligne uniformément varié (M.R.U.V)',
                                                                    'lines': ['Trajectoire droite et accélération constante : a = constante ≠ 0.',
                                                                              'V = a t + V₀ ; x = ½ a t² + V₀ t + x₀.',
                                                                              'Relation indépendante du temps : V_F² − V_I² = 2a (x_F − x_I).',
                                                                              'Accéléré si a·V > 0 ; retardé si a·V < 0.',
                                                                              'Propriété : les distances parcourues pendant des intervalles successifs égaux θ forment une suite '
                                                                              'arithmétique de raison r = a θ².']},
                                                                   {'h': 'IV. Diagrammes du M.R.U.V',
                                                                    'lines': ['Diagramme des vitesses V = f(t) : droite de pente a et d’ordonnée à l’origine V₀.',
                                                                              'Diagramme des espaces x = f(t) : parabole (fonction du second degré).',
                                                                              'Diagramme des accélérations a = f(t) : droite horizontale.',
                                                                              'Ne pas confondre la trajectoire (droite) et le diagramme des espaces (parabole).'],
                                                                    'fig': {'page': 27,
                                                                            'rect': [0.71, 0.27, 0.91, 0.51],
                                                                            'caption': 'Diagrammes des vitesses et des espaces d’un M.R.U.V'}},
                                                                   {'h': 'À retenir',
                                                                    'lines': ['M.R.U : x = V t + x₀.',
                                                                              'M.R.U.V : V = a t + V₀ ; x = ½ a t² + V₀ t + x₀ ; V² − V₀² = 2a(x − x₀).',
                                                                              'Enregistrement : Vᵢ = Mᵢ₋₁Mᵢ₊₁/2τ.']},
                                                                   {'h': 'Application 1',
                                                                    'lines': ['Une moto part du repos (M.R.U.V) et atteint 72 km/h en 10 s. Calculer a et la distance parcourue.',
                                                                              'Solution : V = 20 m·s⁻¹ ⇒ a = 20/10 = 2 m·s⁻² ; x = ½ × 2 × 10² = 100 m.']},
                                                                   {'h': 'Application 2',
                                                                    'lines': ['Une voiture roulant à 36 km/h s’arrête en 5 s. Calculer sa décélération et sa distance de freinage.',
                                                                              'Solution : V₀ = 10 m·s⁻¹ ; a = (0 − 10)/5 = −2 m·s⁻² ; d = −V₀²/(2a) = 100/4 = 25 m.']},
                                                                   {'h': 'Application 3',
                                                                    'lines': ['Un mobile a pour équation x = t² − 1,25t − 0,17 (SI). Quand change-t-il de sens ? Décrire les '
                                                                              'phases du mouvement.',
                                                                              'Solution : V = 2t − 1,25 = 0 à t = 0,625 s. Avant : V < 0 et a > 0 ⇒ mouvement retardé ; après : V '
                                                                              '> 0 et a > 0 ⇒ mouvement accéléré.']}],
 'Physique – Chapitre II : Travail et puissance': [{'h': 'Situation de départ',
                                                    'lines': ['Deux élèves montent le même sac au même étage, l’un en 10 s, l’autre en 1 min. Ont-ils fourni le même travail ? La '
                                                              'même puissance ?']},
                                                   {'h': 'I. Travail d’une force constante',
                                                    'lines': ['Le travail d’une force est l’énergie fournie par cette force quand son point d’application se déplace.',
                                                              'Pour une force constante F⃗ et un déplacement rectiligne AB : W_AB(F⃗) = F⃗·AB⃗ = F·AB·cos α (α : angle entre F⃗ et '
                                                              'AB⃗).',
                                                              'Unité : le joule (J).'],
                                                    'fig': {'page': 39, 'rect': [0.101, 0.361, 0.681, 0.441], 'caption': 'Force F⃗ faisant l’angle α avec le déplacement AB'}},
                                                   {'h': 'Cas particuliers',
                                                    'lines': ['α = 0 : W = F·AB (force dans le sens du déplacement).',
                                                              'α < π/2 : W > 0 : travail moteur (la force favorise le mouvement).',
                                                              'α = π/2 : W = 0 : une force perpendiculaire au déplacement ne travaille pas.',
                                                              'π/2 < α ≤ π : W < 0 : travail résistant ; α = π : W = −F·AB.']},
                                                   {'h': 'II. Travail de forces particulières',
                                                    'lines': ['Poids : W_AB(P⃗) = P (z_A − z_B) = m g (z_A − z_B) : moteur quand le solide descend, résistant quand il monte.',
                                                              'Le travail du poids ne dépend pas du chemin suivi : le poids est une force conservative.',
                                                              'Frottement : W(f⃗) = −f × distance réellement parcourue ; il dépend du chemin (force non conservative). Trajet '
                                                              'circulaire : W = −f R α.',
                                                              'Tension d’un ressort de raideur k : W(T⃗)₁→₂ = ½ k x₁² − ½ k x₂².'],
                                                    'fig': {'page': 40,
                                                            'rect': [0.186, 0.701, 0.775, 0.86],
                                                            'caption': 'Travail du poids : résistant en montée, moteur en descente'}},
                                                   {'h': 'III. Puissance d’une force',
                                                    'lines': ['Puissance moyenne : P_m = W/Δt (watt, W ; 1 kW = 10³ W ; 1 MW = 10⁶ W).',
                                                              'Puissance instantanée : P = δW/δt = F⃗·V⃗ = F V cos α.']},
                                                   {'h': 'À retenir',
                                                    'lines': ['W = F·AB·cos α (J) : moteur, nul ou résistant.',
                                                              'W(P⃗) = m g (z_A − z_B) ; W(f⃗) = −f·L.',
                                                              'P_m = W/Δt ; P = F⃗·V⃗ (W).']},
                                                   {'h': 'Application 1',
                                                    'lines': ['Un solide de 200 g glisse sans frottement sur 1 m le long d’un plan incliné à 30° (g = 9,8 N·kg⁻¹). Calculer le '
                                                              'travail du poids et de la réaction, puis la puissance moyenne du poids si le trajet dure 1,5 s.',
                                                              'Solution : W(P⃗) = m g L sin 30° = 0,2 × 9,8 × 1 × 0,5 = 0,98 J ; W(R⃗) = 0 (R⃗ ⊥ déplacement) ; P_m = 0,98/1,5 ≈ '
                                                              '0,65 W.']},
                                                   {'h': 'Application 2',
                                                    'lines': ['Une voiture roule à 72 km/h ; la force motrice vaut 1 800 N. Calculer la puissance du moteur et son travail en 30 '
                                                              's.',
                                                              'Solution : V = 20 m·s⁻¹ ; P = F V = 1 800 × 20 = 36 000 W = 36 kW ; W = P t = 36 000 × 30 = 1,08·10⁶ J.']},
                                                   {'h': 'Application 3',
                                                    'lines': ['Un ressort de raideur k = 200 N·m⁻¹, comprimé de 5 cm, revient à sa longueur à vide. Calculer le travail de sa '
                                                              'tension.',
                                                              'Solution : W = ½ k x₁² − ½ k x₂² = ½ × 200 × 0,05² − 0 = 0,25 J (travail moteur).']}],
 'Physique – Chapitre III : Énergie cinétique et théorème de l’énergie cinétique': [{'h': 'Situation de départ',
                                                                                     'lines': ['Pourquoi une voiture roulant deux fois plus vite a-t-elle besoin d’une distance de '
                                                                                               'freinage environ quatre fois plus grande ?']},
                                                                                    {'h': 'I. Système mécanique',
                                                                                     'lines': ['Système : ensemble d’objets bien identifiés (point matériel, solide, ensemble de '
                                                                                               'solides…).',
                                                                                               'Forces intérieures : exercées par des objets du système ; forces extérieures : '
                                                                                               'exercées par des objets extérieurs.',
                                                                                               'Le poids d’un véhicule est extérieur pour le système {véhicule} mais intérieur '
                                                                                               'pour le système {Terre + véhicule}.',
                                                                                               'Force conservative : son travail ne dépend pas du chemin (poids, tension d’un '
                                                                                               'ressort, force électrique) ; non conservative : frottements.']},
                                                                                    {'h': 'II. Énergie cinétique',
                                                                                     'lines': ['Énergie liée au mouvement, toujours positive ou nulle.',
                                                                                               'Point matériel : Ec = ½ m V² (Ec en J, m en kg, V en m·s⁻¹).',
                                                                                               'Solide en translation (tous les points ont la même vitesse V) : Ec = ½ M V².']},
                                                                                    {'h': 'III. Théorème de l’énergie cinétique',
                                                                                     'lines': ['Dans un référentiel galiléen, la variation de l’énergie cinétique d’un système '
                                                                                               'entre A et B est égale à la somme des travaux des forces extérieures :',
                                                                                               'ΔEc = Ec(B) − Ec(A) = Σ W_AB(F⃗ext).',
                                                                                               'Méthode : système → bilan des forces → travail de chaque force → application du '
                                                                                               'théorème.'],
                                                                                     'fig': {'page': 57,
                                                                                             'rect': [0.563, 0.571, 0.915, 0.725],
                                                                                             'caption': 'Solide lancé sur un plan incliné : forces P⃗, R⃗ₙ et f⃗'}},
                                                                                    {'h': 'À retenir',
                                                                                     'lines': ['Ec = ½ m V².',
                                                                                               'ΔEc = Σ W(F⃗ext).',
                                                                                               'Le travail moteur augmente Ec ; le travail résistant la diminue.']},
                                                                                    {'h': 'Application 1',
                                                                                     'lines': ['Calculer l’énergie cinétique d’une balle de 2 g à 600 m·s⁻¹ et d’une voiture de 1 '
                                                                                               't à 90 km/h.',
                                                                                               'Solution : balle : Ec = ½ × 0,002 × 600² = 360 J ; voiture : V = 25 m·s⁻¹ ⇒ Ec = ½ '
                                                                                               '× 1 000 × 625 = 312 500 J.']},
                                                                                    {'h': 'Application 2',
                                                                                     'lines': ['Une balle est lancée verticalement vers le haut à 7 m·s⁻¹ depuis 2 m du sol. '
                                                                                               'Quelle altitude maximale atteint-elle (g = 9,81) ?',
                                                                                               'Solution : ΔEc = W(P⃗) ⇒ 0 − ½ m V_A² = −m g (z_B − z_A) ⇒ z_B = 2 + 49/(2 × 9,81) '
                                                                                               '≈ 4,5 m.']},
                                                                                    {'h': 'Application 3',
                                                                                     'lines': ['Un point matériel de 50 g est lancé à 6 m·s⁻¹ sur un plan incliné à 60° ; il subit '
                                                                                               'un frottement f = 10⁻² N. Quelle distance AB parcourt-il avant de s’arrêter (g = '
                                                                                               '10) ?',
                                                                                               'Solution : 0 − ½ m V_A² = −(m g sin α + f)·AB ⇒ AB = 0,05 × 36 / (2 × (0,05 × 10 × '
                                                                                               '0,866 + 0,01)) ≈ 0,9/0,886 ≈ 2,0 m.']}],
 'Physique – Chapitre III : Énergie potentielle et énergie mécanique': [{'h': 'Situation de départ',
                                                                         'lines': ['L’eau retenue derrière un barrage peut faire tourner des turbines. Quelle énergie '
                                                                                   'possède-t-elle avant de tomber ?']},
                                                                        {'h': 'I. Énergie potentielle de pesanteur',
                                                                         'lines': ['Énergie de position due à l’interaction entre le solide et la Terre.',
                                                                                   'Epp = m g z (z : altitude par rapport au niveau de référence choisi, où Epp = 0).',
                                                                                   'Epp > 0 au-dessus de la référence ; Epp < 0 au-dessous.',
                                                                                   'ΔEpp(A→B) = m g (z_B − z_A) = −W_AB(P⃗) : la variation ne dépend que de la différence '
                                                                                   'd’altitude.'],
                                                                         'fig': {'page': 56,
                                                                                 'rect': [0.536, 0.118, 0.831, 0.352],
                                                                                 'caption': 'Énergie potentielle positive, nulle ou négative selon la référence'}},
                                                                        {'h': 'II. Énergie potentielle élastique',
                                                                         'lines': ['Énergie emmagasinée par un ressort déformé : Epe = ½ k x² (k en N·m⁻¹, x allongement ou '
                                                                                   'compression en m).']},
                                                                        {'h': 'III. Énergie mécanique',
                                                                         'lines': ['Em = Ec + Ep.',
                                                                                   'Théorème : ΔEm = somme des travaux des forces non conservatives (frottements, forces '
                                                                                   'motrices…).',
                                                                                   'Conservation : si les seules forces qui travaillent sont conservatives, Em = constante : Ec '
                                                                                   'perdue = Ep gagnée et inversement.',
                                                                                   'Non-conservation : avec des frottements, ΔEm = W(f⃗) < 0 ; l’énergie perdue apparaît sous '
                                                                                   'forme de chaleur.']},
                                                                        {'h': 'À retenir',
                                                                         'lines': ['Epp = m g z ; Epe = ½ k x² ; Em = Ec + Ep.',
                                                                                   'Sans frottement : Em constante ; avec frottements : ΔEm = W(f⃗).']},
                                                                        {'h': 'Application 1',
                                                                         'lines': ['Une bille de 100 g est à 1 m au-dessus d’une table de hauteur 1 m. Calculer son Epp par '
                                                                                   'rapport au sol puis par rapport à la table (g = 10).',
                                                                                   'Solution : sol : Epp = 0,1 × 10 × 2 = 2 J ; table : Epp = 0,1 × 10 × 1 = 1 J. La valeur dépend '
                                                                                   'de la référence.']},
                                                                        {'h': 'Application 2',
                                                                         'lines': ['On lâche cette bille sans vitesse d’une hauteur H = 1 m au-dessus du sol. Calculer sa vitesse '
                                                                                   'en arrivant au sol (sans frottement).',
                                                                                   'Solution : Em conservée : m g H = ½ m V² ⇒ V = √(2 g H) = √20 ≈ 4,5 m·s⁻¹.']},
                                                                        {'h': 'Application 3',
                                                                         'lines': ['Un solide de 2 kg descend un plan incliné de A (4 m de long, à 30°) jusqu’en B. Il part sans '
                                                                                   'vitesse et arrive en B à 4 m·s⁻¹. Calculer la variation de l’énergie mécanique (référence en '
                                                                                   'B, g = 10).',
                                                                                   'Solution : Em(A) = m g h = 2 × 10 × 4 × 0,5 = 40 J ; Em(B) = ½ × 2 × 16 = 16 J ; ΔEm = −24 J : '
                                                                                   'énergie perdue en chaleur par les frottements.']}],
 'Physique – Chapitre IV : Transferts thermiques et calorimétrie': [{'h': 'Situation de départ',
                                                                     'lines': ['On met un glaçon dans un verre de thé chaud : le thé refroidit et le glaçon fond. Quelle énergie '
                                                                               'passe d’un corps à l’autre ?']},
                                                                    {'h': 'I. Température',
                                                                     'lines': ['La température traduit l’état thermique d’un corps (chaud ou froid) ; on la mesure avec un '
                                                                               'thermomètre.',
                                                                               'Échelle Celsius : 0 °C glace fondante, 100 °C ébullition de l’eau (pression normale), 100 '
                                                                               'divisions égales.',
                                                                               'Température absolue (kelvin) : T(K) = θ(°C) + 273 ; une variation de 1 °C égale une variation de 1 '
                                                                               'K.']},
                                                                    {'h': 'II. Chaleur et équilibre thermique',
                                                                     'lines': ['La chaleur (quantité de chaleur Q) est l’énergie thermique qui passe spontanément du corps chaud '
                                                                               'au corps froid ; unité : le joule (1 cal ≈ 4,18 J).',
                                                                               'Les échanges continuent jusqu’à l’égalité des températures : équilibre thermique.',
                                                                               'Convention : Q > 0 chaleur reçue ; Q < 0 chaleur cédée. Si A et B n’échangent qu’entre eux : Q_A + '
                                                                               'Q_B = 0.']},
                                                                    {'h': 'III. Quantité de chaleur sans changement d’état',
                                                                     'lines': ['Q = m·c·(θ_f − θ_i) (m en kg, c en J·kg⁻¹·K⁻¹).',
                                                                               'c : capacité thermique massique : énergie pour élever de 1 °C la température de 1 kg du corps (eau '
                                                                               ': 4 185 ; glace : 2 100 ; aluminium : 920 ; fer : 750).',
                                                                               'Capacité calorifique d’un système : μ = Σ mᵢcᵢ (J·K⁻¹) ; Q = μ·Δθ.'],
                                                                     'fig': {'page': 70,
                                                                             'rect': [0.21, 0.62, 0.89, 0.76],
                                                                             'caption': 'Capacités thermiques massiques de quelques corps'}},
                                                                    {'h': 'IV. Changement d’état',
                                                                     'lines': ['Pendant un changement d’état d’un corps pur, la température reste constante.',
                                                                               'Q = m·L (L : chaleur latente, en J·kg⁻¹).',
                                                                               'Fusion : Q = m·L_f > 0 ; solidification : Q = −m·L_f < 0.',
                                                                               'Vaporisation : Q = m·L_v > 0 ; liquéfaction (condensation) : Q = −m·L_v < 0.']},
                                                                    {'h': 'V. Calorimétrie : le bilan thermique',
                                                                     'lines': ['Le calorimètre est une enceinte adiabatique : pas d’échange de chaleur avec l’extérieur.',
                                                                               'Bilan : la somme des quantités de chaleur échangées est nulle : Σ Qᵢ = 0.',
                                                                               'Deux corps sans changement d’état : m_A c_A (θ_e − θ_A) + m_B c_B (θ_e − θ_B) = 0.',
                                                                               'Méthode des mélanges : on mesure θ_e pour trouver une capacité thermique massique ou la capacité '
                                                                               'du calorimètre.'],
                                                                     'fig': {'page': 73,
                                                                             'rect': [0.41, 0.17, 0.91, 0.63],
                                                                             'caption': 'Détermination de la chaleur massique du fer par la méthode des mélanges'}},
                                                                    {'h': 'À retenir',
                                                                     'lines': ['T(K) = θ(°C) + 273.',
                                                                               'Q = m c Δθ ; Q = μ Δθ ; changement d’état : Q = ± m L.',
                                                                               'Calorimètre : Σ Q = 0.']},
                                                                    {'h': 'Application 1',
                                                                     'lines': ['Quelle quantité de chaleur faut-il pour chauffer 150 L d’eau de 20 °C à 80 °C (c = 4 180 '
                                                                               'J·kg⁻¹·K⁻¹) ?',
                                                                               'Solution : Q = 150 × 4 180 × 60 = 3,76·10⁷ J ≈ 37 620 kJ.']},
                                                                    {'h': 'Application 2',
                                                                     'lines': ['Dans un calorimètre de capacité négligeable, on mélange 250 g d’eau à 18 °C et 300 g d’eau à 80 '
                                                                               '°C. Calculer la température d’équilibre.',
                                                                               'Solution : 0,25 c (θ_e − 18) + 0,3 c (θ_e − 80) = 0 ⇒ θ_e = (0,25 × 18 + 0,3 × 80)/0,55 ≈ 51,8 '
                                                                               '°C.']},
                                                                    {'h': 'Application 3',
                                                                     'lines': ['En réalité on mesure θ_e = 50 °C. Calculer la capacité calorifique C du calorimètre (c_eau = 4 '
                                                                               '185).',
                                                                               'Solution : (0,25 × 4 185 + C)(50 − 18) + 0,3 × 4 185 × (50 − 80) = 0 ⇒ C = (37 665 − 33 480)/32 ≈ '
                                                                               '130,8 J·K⁻¹.']}],
 'Physique – Chapitre V : Champ magnétique': [{'h': 'Situation de départ',
                                               'lines': ['Pourquoi l’aiguille d’une boussole indique-t-elle toujours le nord, et pourquoi dévie-t-elle près d’un fil parcouru par '
                                                         'un courant ?']},
                                              {'h': 'I. Les aimants',
                                               'lines': ['Un aimant attire les objets en fer. Aimant naturel : magnétite Fe₃O₄ ; aimants artificiels : permanents (barreau, '
                                                         'aiguille, aimant en U) ou temporaires (électroaimants).',
                                                         'Deux pôles : nord N (dirigé naturellement vers le nord) et sud S ; un aimant cassé donne deux aimants complets.',
                                                         'Pôles de même nom : répulsion ; pôles de noms contraires : attraction.']},
                                              {'h': 'II. Le champ magnétique',
                                               'lines': ['Un aimant modifie l’espace autour de lui : cet espace est le siège d’un champ magnétique B⃗.',
                                                         'Direction : celle de l’aiguille aimantée placée au point ; sens : du pôle sud vers le pôle nord de l’aiguille.',
                                                         'Valeur B en tesla (T), mesurée avec un teslamètre.',
                                                         'Sans autre champ, l’aiguille indique le méridien magnétique (champ terrestre).']},
                                              {'h': 'III. Spectres magnétiques',
                                               'lines': ['La limaille de fer se dispose suivant les lignes de champ ; l’ensemble forme le spectre magnétique.',
                                                         'La ligne de champ est tangente en chaque point à B⃗ ; elle sort par le pôle nord et entre par le pôle sud.',
                                                         'Entre les branches d’un aimant en U, les lignes sont parallèles : le champ est uniforme. Le champ est plus intense près '
                                                         'des pôles.'],
                                               'fig': {'page': 84, 'rect': [0.601, 0.738, 0.874, 0.858], 'caption': 'Spectre magnétique d’un aimant droit'}},
                                              {'h': 'IV. Champ terrestre et superposition',
                                               'lines': ['La Terre possède un champ magnétique (déplacements de son noyau de fer et de nickel).',
                                                         'B⃗ = B⃗ₕ + B⃗ᵥ ; la boussole s’oriente suivant la composante horizontale B⃗ₕ.',
                                                         'Plusieurs sources : le champ résultant est la somme vectorielle : B⃗ = B⃗₁ + B⃗₂.'],
                                               'fig': {'page': 85, 'rect': [0.089, 0.444, 0.87, 0.644], 'caption': 'Composantes horizontale et verticale du champ terrestre'}},
                                              {'h': 'V. Champ créé par un courant',
                                               'lines': ['Un fil parcouru par un courant fait dévier une aiguille aimantée : le courant crée un champ magnétique.',
                                                         'Bobine plate (r ≫ L) ; solénoïde (L ≫ r), avec n = N/L spires par mètre.',
                                                         'Dans un solénoïde long, B⃗ est uniforme : direction de l’axe, sens de la face sud vers la face nord.',
                                                         'B = μ₀ n I avec μ₀ = 4π·10⁻⁷ S.I. (B ∝ I et ∝ n, indépendant du rayon).',
                                                         'Sens : règle de l’observateur d’Ampère ou de la main droite. Face nord : on y voit le courant tourner dans le sens '
                                                         'trigonométrique.'],
                                               'fig': {'page': 87, 'rect': [0.59, 0.09, 0.87, 0.16], 'caption': 'Champ uniforme à l’intérieur d’un solénoïde'}},
                                              {'h': 'À retenir',
                                               'lines': ['B⃗ : direction et sens donnés par une aiguille aimantée (S → N) ; unité : le tesla.',
                                                         'Lignes de champ : sortent par N, entrent par S ; champ uniforme dans un aimant en U et dans un solénoïde.',
                                                         'Solénoïde : B = μ₀ n I ; superposition : B⃗ = B⃗₁ + B⃗₂.']},
                                              {'h': 'Application 1',
                                               'lines': ['Un solénoïde long a n = 100 spires/m et I = 0,5 A. Calculer B au centre.',
                                                         'Solution : B = 4π·10⁻⁷ × 100 × 0,5 ≈ 6,28·10⁻⁵ T.']},
                                              {'h': 'Application 2',
                                               'lines': ['Ce solénoïde est perpendiculaire au méridien magnétique (Bₕ = 2·10⁻⁵ T). De quel angle tourne une boussole placée en son '
                                                         'centre ?',
                                                         'Solution : tan α = B/Bₕ = 6,28·10⁻⁵/2·10⁻⁵ = 3,14 ⇒ α ≈ 72,3°.']},
                                              {'h': 'Application 3',
                                               'lines': ['Un solénoïde de 1 000 spires et de longueur 80 cm est parcouru par I = 20 mA ; la boussole tourne de 57,5°. Calculer B '
                                                         'et Bₕ.',
                                                         'Solution : n = 1 250 spires/m ; B = 4π·10⁻⁷ × 1 250 × 0,02 ≈ 3,14·10⁻⁵ T ; Bₕ = B/tan 57,5° ≈ 3,14·10⁻⁵/1,57 = 2·10⁻⁵ '
                                                         'T.']}],
 'Physique – Chapitre VI : Interaction électrostatique et champ électrostatique': [{'h': 'Situation de départ',
                                                                                    'lines': ['Une règle frottée attire de petits bouts de papier. Quelle force s’exerce à '
                                                                                              'distance entre corps électrisés ?']},
                                                                                   {'h': 'I. Électrisation',
                                                                                    'lines': ['Par frottement : un bâton de verre frotté attire de petits objets.',
                                                                                              'Par influence : un corps chargé approché d’un conducteur neutre sépare ses charges '
                                                                                              '(côté proche de signe contraire).',
                                                                                              'Par contact : un pendule touché par un corps électrisé prend une charge de même '
                                                                                              'signe et est repoussé.',
                                                                                              'Conducteurs (métaux) : les charges se répartissent ; isolants (verre, résine) : les '
                                                                                              'charges restent sur place.']},
                                                                                   {'h': 'II. Charge électrique',
                                                                                    'lines': ['Deux types de charges : positive et négative ; même signe : répulsion ; signes '
                                                                                              'contraires : attraction.',
                                                                                              'q = n·e avec e = 1,6·10⁻¹⁹ C (charge élémentaire) ; unité : le coulomb (C).']},
                                                                                   {'h': 'III. Loi de Coulomb',
                                                                                    'lines': ['Deux charges ponctuelles q_A et q_B distantes de AB : F⃗_A/B = −F⃗_B/A (même '
                                                                                              'direction, sens opposés).',
                                                                                              'F = K |q_A|·|q_B| / AB² avec K = 9·10⁹ S.I. (dans le vide ou l’air).',
                                                                                              'Principe de superposition : la force totale sur une charge est la somme vectorielle '
                                                                                              'des forces exercées par chaque autre charge.'],
                                                                                    'fig': {'page': 98,
                                                                                            'rect': [0.063, 0.708, 0.643, 0.848],
                                                                                            'caption': 'Forces de répulsion et d’attraction entre deux charges'}},
                                                                                   {'h': 'IV. Champ électrostatique',
                                                                                    'lines': ['En un point où une charge q₀ subit la force F⃗ₑ : E⃗ = F⃗ₑ/q₀ ; E en V·m⁻¹ (ou '
                                                                                              'N·C⁻¹).',
                                                                                              'q₀ > 0 : E⃗ et F⃗ₑ de même sens ; q₀ < 0 : sens opposés.',
                                                                                              'Champ uniforme entre les armatures d’un condensateur plan : lignes parallèles, '
                                                                                              'perpendiculaires aux plaques, E⃗ dirigé de la plaque + vers la plaque −, même '
                                                                                              'valeur partout.',
                                                                                              'Une charge q dans un champ E⃗ subit F⃗ = q E⃗.'],
                                                                                    'fig': {'page': 100,
                                                                                            'rect': [0.705, 0.15, 0.855, 0.371],
                                                                                            'caption': 'Champ électrique uniforme entre deux plaques'}},
                                                                                   {'h': 'À retenir',
                                                                                    'lines': ['q = n e ; F = K |q_A||q_B|/d² ; K = 9·10⁹ S.I.',
                                                                                              'E⃗ = F⃗/q ; F⃗ = q E⃗ ; champ uniforme dans un condensateur plan.']},
                                                                                   {'h': 'Application 1',
                                                                                    'lines': ['Deux charges de 2 μC et −3 μC sont distantes de 30 cm. Calculer la force entre '
                                                                                              'elles. Attraction ou répulsion ?',
                                                                                              'Solution : F = 9·10⁹ × 2·10⁻⁶ × 3·10⁻⁶ / 0,3² = 0,054/0,09 = 0,6 N ; signes '
                                                                                              'contraires : attraction.']},
                                                                                   {'h': 'Application 2',
                                                                                    'lines': ['Une boule de pendule de 2,5 g, chargée de 0,5 μC, est dans un champ horizontal '
                                                                                              'uniforme ; le fil s’incline de 30°. Calculer E (g = 9,8).',
                                                                                              'Solution : tan 30° = qE/(mg) ⇒ E = m g tan 30°/q = 2,5·10⁻³ × 9,8 × 0,577 / 5·10⁻⁷ '
                                                                                              '≈ 2,9·10⁴ V·m⁻¹.'],
                                                                                    'fig': {'page': 100,
                                                                                            'rect': [0.635, 0.562, 0.901, 0.689],
                                                                                            'caption': 'Pendule électrique en équilibre dans un champ uniforme'}},
                                                                                   {'h': 'Application 3',
                                                                                    'lines': ['Un électron est placé dans un champ E = 2·10⁴ V·m⁻¹. Calculer la force qu’il subit '
                                                                                              'et la comparer à son poids (m = 9,1·10⁻³¹ kg).',
                                                                                              'Solution : F = e E = 1,6·10⁻¹⁹ × 2·10⁴ = 3,2·10⁻¹⁵ N, de sens opposé à E⃗ ; P = m g '
                                                                                              '≈ 8,9·10⁻³⁰ N : le poids est négligeable.']}],
 'Physique – Chapitre VI : Potentiel et différence de potentiel': [{'h': 'Situation de départ',
                                                                    'lines': ['Dans un tube de télévision, les électrons sont accélérés par une tension. Comment la tension '
                                                                              'est-elle liée au champ électrique et à l’énergie ?']},
                                                                   {'h': 'I. Travail de la force électrostatique',
                                                                    'lines': ['Dans un champ E⃗ uniforme, la force F⃗ = q E⃗ est constante.',
                                                                              'W_AB(F⃗) = q E⃗·AB⃗ = q E (x_B − x_A) (axe Ox dans le sens de E⃗) : il ne dépend pas du chemin '
                                                                              'suivi.']},
                                                                   {'h': 'II. Potentiel et différence de potentiel',
                                                                    'lines': ['On définit le potentiel V tel que W_AB(F⃗) = q (V_A − V_B) = q U_AB.',
                                                                              'Dans un champ uniforme : V_A − V_B = E (x_B − x_A) ; le potentiel diminue dans le sens de E⃗.',
                                                                              'Entre deux plaques parallèles distantes de d : U = E·d ⇒ E = U/d (V·m⁻¹).',
                                                                              'Surfaces équipotentielles : plans perpendiculaires aux lignes de champ ; un déplacement '
                                                                              'perpendiculaire à E⃗ ne change pas le potentiel.']},
                                                                   {'h': 'III. Énergie potentielle électrostatique',
                                                                    'lines': ['Ep = q V (+ constante) ; Ep en J, q en C, V en V.',
                                                                              'W_AB(F⃗) = Ep(A) − Ep(B) = −ΔEp.',
                                                                              'Unité pratique : l’électron-volt : 1 eV = 1,6·10⁻¹⁹ J.']},
                                                                   {'h': 'IV. Conservation de l’énergie',
                                                                    'lines': ['Particule soumise seulement à la force électrique (poids négligé) : ΔEc = W(F⃗) = −ΔEp.',
                                                                              'Donc Ec + Ep = constante : l’énergie totale se conserve.',
                                                                              'Une particule de charge q accélérée sous la tension U gagne l’énergie cinétique |q|·U.'],
                                                                    'fig': {'page': 105,
                                                                            'rect': [0.611, 0.179, 0.911, 0.359],
                                                                            'caption': 'Électrons déviés entre deux plaques chargées'}},
                                                                   {'h': 'À retenir',
                                                                    'lines': ['W_AB = q (V_A − V_B) = q U_AB ; E = U/d.',
                                                                              'Ep = q V ; W = −ΔEp ; Ec + Ep = constante.',
                                                                              '1 eV = 1,6·10⁻¹⁹ J.']},
                                                                   {'h': 'Application 1',
                                                                    'lines': ['Deux plaques distantes de 2 cm sont soumises à U = 500 V. Calculer E et le travail reçu par un '
                                                                              'proton allant de la plaque + à la plaque −.',
                                                                              'Solution : E = U/d = 500/0,02 = 2,5·10⁴ V·m⁻¹ ; W = e U = 1,6·10⁻¹⁹ × 500 = 8·10⁻¹⁷ J = 500 eV.']},
                                                                   {'h': 'Application 2',
                                                                    'lines': ['Quelle énergie acquiert une particule α (He²⁺) accélérée sous U = 10⁶ V ? (en J et en MeV)',
                                                                              'Solution : W = q U = 2e × 10⁶ = 3,2·10⁻¹³ J = 2·10⁶ eV = 2 MeV.']},
                                                                   {'h': 'Application 3',
                                                                    'lines': ['Un électron part sans vitesse et est accéléré sous U = 1 000 V. Calculer sa vitesse finale (m = '
                                                                              '9,1·10⁻³¹ kg).',
                                                                              'Solution : ½ m V² = e U ⇒ V = √(2 × 1,6·10⁻¹⁹ × 1 000 / 9,1·10⁻³¹) ≈ 1,9·10⁷ m·s⁻¹.']}],
 'Physique – Chapitre VII : Puissance électrique dans une portion de circuit': [{'h': 'Situation de départ',
                                                                                 'lines': ['Une batterie de voiture de 12 V ne donne plus que 11 V quand on allume les phares. Où '
                                                                                           'passe la tension manquante ?']},
                                                                                {'h': 'I. Rappels',
                                                                                 'lines': ['Tension : U_AB = V_A − V_B (volt), mesurée au voltmètre branché en dérivation.',
                                                                                           'Intensité I (ampère), mesurée à l’ampèremètre branché en série ; sens conventionnel : '
                                                                                           'de la borne + vers la borne − à l’extérieur du générateur.',
                                                                                           'Conducteur ohmique (loi d’Ohm) : U = R·I ; sa caractéristique est une droite passant '
                                                                                           'par l’origine.']},
                                                                                {'h': 'II. Énergie et puissance reçues par un dipôle',
                                                                                 'lines': ['Énergie reçue : W = U·I·t (J) ; puissance : P = U·I (W).',
                                                                                           'Unité pratique : 1 kWh = 3,6·10⁶ J.',
                                                                                           'Effet Joule : un conducteur ohmique transforme toute l’énergie reçue en chaleur : W = '
                                                                                           'R·I²·t ; P_J = R·I².',
                                                                                           'Vérification au calorimètre : (m c + C)(θ − θ₀) = R I² t.',
                                                                                           'Effets utiles : chauffage, lampe à incandescence, fusible ; nuisibles : échauffement '
                                                                                           'des circuits, pertes en ligne.'],
                                                                                 'fig': {'page': 116,
                                                                                         'rect': [0.495, 0.562, 0.896, 0.733],
                                                                                         'caption': 'Vérification de la loi de Joule avec un calorimètre'}},
                                                                                {'h': 'III. Le générateur',
                                                                                 'lines': ['Caractéristique U = f(I) : droite décroissante ne passant pas par l’origine.',
                                                                                           'Loi d’Ohm pour un générateur : U_PN = E − r·I (E : force électromotrice ; r : '
                                                                                           'résistance interne).',
                                                                                           'Puissances : totale P_g = E·I ; fournie au circuit P = U·I ; perdue par effet Joule '
                                                                                           'P_J = r·I² ; E I = U I + r I².',
                                                                                           'Rendement : ρ = U/E.',
                                                                                           'En série : E = ΣEᵢ et r = Σrᵢ ; n générateurs identiques en parallèle : E inchangée et '
                                                                                           'r/n.'],
                                                                                 'fig': {'page': 118,
                                                                                         'rect': [0.26, 0.75, 0.64, 0.92],
                                                                                         'caption': 'Caractéristique U = f(I) d’un générateur'}},
                                                                                {'h': 'IV. Le récepteur actif (moteur, électrolyseur)',
                                                                                 'lines': ['Il transforme l’énergie électrique en une autre forme (mécanique, chimique…) et une '
                                                                                           'partie en chaleur.',
                                                                                           'Loi d’Ohm pour un récepteur : U_AB = E’ + r’·I (E’ : force contre-électromotrice ; r’ '
                                                                                           ': résistance interne).',
                                                                                           'Puissance reçue P = U·I ; utile P_u = E’·I ; perdue P_J = r’·I² ; rendement : ρ = '
                                                                                           'E’/U.']},
                                                                                {'h': 'V. Loi de Pouillet',
                                                                                 'lines': ['Dans un circuit série : I = (ΣE − ΣE’) / Σr (Σr : somme de toutes les résistances).',
                                                                                           'Générateur + résistance R : I = E/(R + r).',
                                                                                           'Rendement global : énergie utile / énergie totale fournie par le générateur.']},
                                                                                {'h': 'À retenir',
                                                                                 'lines': ['P = U I ; P_J = R I² ; 1 kWh = 3,6·10⁶ J.',
                                                                                           'Générateur : U = E − r I ; récepteur : U = E’ + r’ I.',
                                                                                           'Pouillet : I = (ΣE − ΣE’)/Σr.']},
                                                                                {'h': 'Application 1',
                                                                                 'lines': ['Un générateur donne U = 12 V à vide et U = 11,7 V pour I = 6 A. Trouver E et r, puis U '
                                                                                           'pour I = 6,5 A.',
                                                                                           'Solution : E = 12 V ; r = (12 − 11,7)/6 = 0,05 Ω ; U = 12 − 0,05 × 6,5 = 11,675 V.']},
                                                                                {'h': 'Application 2',
                                                                                 'lines': ['Un générateur (E = 4,5 V, r = 1,5 Ω) alimente une résistance R = 3 Ω. Calculer I, la '
                                                                                           'puissance reçue par R et le rendement.',
                                                                                           'Solution : I = E/(R + r) = 4,5/4,5 = 1 A ; P = R I² = 3 W ; ρ = U/E = 3/4,5 ≈ 67 %.']},
                                                                                {'h': 'Application 3',
                                                                                 'lines': ['Un générateur (24 V ; 1 Ω) alimente un moteur de résistance 5 Ω. Calculer I quand le '
                                                                                           'moteur est bloqué, puis quand il tourne avec E’ = 12 V.',
                                                                                           'Solution : bloqué (E’ = 0) : I = 24/(1 + 5) = 4 A ; en rotation : I = (24 − 12)/6 = 2 '
                                                                                           'A.']}],
 'Physique – Chapitre VIII : Le condensateur': [{'h': 'Situation de départ',
                                                 'lines': ['Le flash d’un appareil photo stocke de l’énergie puis la libère en un instant. Quel composant permet cela ?']},
                                                {'h': 'I. Constitution et rôle',
                                                 'lines': ['Deux armatures conductrices séparées par un isolant d’épaisseur constante : le diélectrique (air, papier, mica, '
                                                           'plastique, céramique…).',
                                                           'Symbole : deux traits parallèles.',
                                                           'Types : à film plastique, céramique, électrochimiques (polarisés : respecter les bornes + et −), ajustables.',
                                                           'Rôle : emmagasiner temporairement des charges et donc de l’énergie ; filtres, circuits de radio et de télévision.']},
                                                {'h': 'II. Charge et décharge',
                                                 'lines': ['Position 1 (relié au générateur) : un courant bref circule, la lampe L₁ s’allume, le condensateur se charge : q_A > 0, '
                                                           'q_B = −q_A.',
                                                           'Charge du condensateur : Q = q_A (positive, en coulomb) ; quand il est chargé, I = 0 et u_AB = E.',
                                                           'Position 2 : le condensateur se décharge dans L₂ ; il se comporte comme un générateur pendant un court instant.',
                                                           'Intensité : i = dq_A/dt ; à courant constant : Q = I·t.'],
                                                 'fig': {'page': 135,
                                                         'rect': [0.664, 0.364, 0.915, 0.484],
                                                         'caption': 'Montage de charge (position 1) et de décharge (position 2)'}},
                                                {'h': 'III. Capacité',
                                                 'lines': ['Q = C·U_AB ⇒ C = Q/U (farad, F) ; 1 μF = 10⁻⁶ F ; 1 nF = 10⁻⁹ F ; 1 pF = 10⁻¹² F.',
                                                           'Expérience à I = 0,5 mA : Q = I t est proportionnelle à U : la pente est la capacité C.',
                                                           'Condensateur plan : C = ε S/e ; dans le vide ε₀ = 8,84·10⁻¹² F·m⁻¹ ; sinon ε = ε₀·ε_r (air 1 ; paraffine 2,3 ; mica '
                                                           '8).',
                                                           'Tension de claquage : tension maximale à ne pas dépasser.']},
                                                {'h': 'IV. Énergie emmagasinée', 'lines': ['W = ½ Q²/C = ½ C U² (W en J, C en F, U en V).']},
                                                {'h': 'V. Associations',
                                                 'lines': ['En série (même charge Q) : 1/C_éq = 1/C₁ + 1/C₂ + … ; pour deux : C_éq = C₁C₂/(C₁ + C₂).',
                                                           'En parallèle (même tension) : C_éq = C₁ + C₂ + …'],
                                                 'fig': {'page': 138, 'rect': [0.534, 0.128, 0.855, 0.279], 'caption': 'Deux condensateurs associés en série'}},
                                                {'h': 'À retenir', 'lines': ['Q = C U ; C = ε S/e ; W = ½ C U².', 'Série : 1/C_éq = Σ 1/Cᵢ ; parallèle : C_éq = Σ Cᵢ.']},
                                                {'h': 'Application 1',
                                                 'lines': ['Un condensateur est chargé à courant constant I = 0,5 mA : après 20 s, U = 4,4 V. Calculer Q et C.',
                                                           'Solution : Q = I t = 0,5·10⁻³ × 20 = 10⁻² C ; C = Q/U = 10⁻²/4,4 ≈ 2,3·10⁻³ F.']},
                                                {'h': 'Application 2',
                                                 'lines': ['Un condensateur plan à air a des armatures de 200 cm² distantes de 1 mm. Calculer sa capacité ; puis avec du mica (ε_r '
                                                           '= 8).',
                                                           'Solution : C = 8,84·10⁻¹² × 0,02/10⁻³ ≈ 1,77·10⁻¹⁰ F = 177 pF ; avec le mica : 8 × 177 ≈ 1,4 nF.']},
                                                {'h': 'Application 3',
                                                 'lines': ['C₁ = 2 μF et C₂ = 3 μF sont en série sous 10 V. Calculer C_éq, la charge Q et l’énergie emmagasinée.',
                                                           'Solution : C_éq = 6/5 = 1,2 μF ; Q = C_éq U = 12 μC ; W = ½ C_éq U² = ½ × 1,2·10⁻⁶ × 100 = 6·10⁻⁵ J.']}],
 'Physique – Chapitre IX : Courant alternatif, oscilloscope et transformateur': [{'h': 'Situation de départ',
                                                                                  'lines': ['La prise de courant donne 220 V, mais le chargeur du téléphone ne donne que 5 V. '
                                                                                            'Comment caractériser la tension du secteur et comment la réduire ?']},
                                                                                 {'h': 'I. L’oscilloscope',
                                                                                  'lines': ['Il visualise une tension en fonction du temps ; il se branche en dérivation (comme un '
                                                                                            'voltmètre). La courbe obtenue est l’oscillogramme.',
                                                                                            'Sensibilité verticale S_v (V/div) : U = S_v × nombre de divisions verticales.',
                                                                                            'Sensibilité horizontale (balayage) S_h (s/div, ms/div) : durée = S_h × nombre de '
                                                                                            'divisions horizontales.'],
                                                                                  'fig': {'page': 148,
                                                                                          'rect': [0.174, 0.333, 0.894, 0.634],
                                                                                          'caption': 'Face avant d’un oscilloscope et ses réglages'}},
                                                                                 {'h': 'II. Tension continue et tension alternative',
                                                                                  'lines': ['Continue (DC, =) : constante dans le temps (pile, batterie) : trait horizontal à '
                                                                                            'l’écran.',
                                                                                            'Alternative (AC, ~) : varie périodiquement en prenant des valeurs positives et '
                                                                                            'négatives (secteur, GBF).']},
                                                                                 {'h': 'III. Tension et intensité sinusoïdales',
                                                                                  'lines': ['u(t) = U_m cos(ω t + φ) ; i(t) = I_m cos(ω t + φ’) (U_m, I_m : valeurs maximales ; ω '
                                                                                            ': pulsation en rad·s⁻¹ ; φ : phase initiale).',
                                                                                            'Période : T = 2π/ω (s) ; fréquence : N = 1/T = ω/2π (Hz).',
                                                                                            'Valeurs efficaces (lues sur voltmètre et ampèremètre en mode AC) : U_eff = U_m/√2 ; '
                                                                                            'I_eff = I_m/√2.',
                                                                                            'Expérience : sortie 12 V : U_m = 17,5 V et le voltmètre indique 12,5 V ⇒ U_m/U ≈ 1,42 '
                                                                                            '≈ √2.']},
                                                                                 {'h': 'IV. Le transformateur',
                                                                                  'lines': ['Il modifie la valeur d’une tension alternative sans changer sa fréquence ni sa forme.',
                                                                                            'Deux bobines (primaire N₁ spires, reliée à la source ; secondaire N₂ spires, reliée '
                                                                                            'au récepteur) sur un noyau de fer feuilleté.',
                                                                                            'En courant continu, il ne fonctionne pas (tension secondaire nulle).',
                                                                                            'Principe : le courant variable du primaire crée un flux variable, conduit par le '
                                                                                            'noyau jusqu’au secondaire, où il induit une tension.',
                                                                                            'Rapport de transformation : m = U₂/U₁ = N₂/N₁ ; N₂ > N₁ : élévateur ; N₂ < N₁ : '
                                                                                            'abaisseur.',
                                                                                            'Transformateur parfait : U₁ I₁ = U₂ I₂ ⇒ I₂/I₁ = N₁/N₂ ; puissance apparente P₂ = U₂ '
                                                                                            'I₂ (VA).'],
                                                                                  'fig': {'page': 155,
                                                                                          'rect': [0.196, 0.35, 0.812, 0.485],
                                                                                          'caption': 'Tensions au primaire (Y1) et au secondaire (Y2) d’un transformateur'}},
                                                                                 {'h': 'À retenir',
                                                                                  'lines': ['U = S_v × divisions ; T = S_h × divisions ; N = 1/T.',
                                                                                            'U_eff = U_m/√2.',
                                                                                            'Transformateur : U₂/U₁ = N₂/N₁ = I₁/I₂ (parfait).']},
                                                                                 {'h': 'Application 1',
                                                                                  'lines': ['Un oscillogramme sinusoïdal occupe 2 divisions au maximum avec S_v = 5 V/div, et une '
                                                                                            'période s’étend sur 4 divisions avec S_h = 5 ms/div. Calculer U_m, U_eff, T et N.',
                                                                                            'Solution : U_m = 5 × 2 = 10 V ; U_eff = 10/1,41 ≈ 7,1 V ; T = 4 × 5 = 20 ms ; N = '
                                                                                            '1/0,02 = 50 Hz.']},
                                                                                 {'h': 'Application 2',
                                                                                  'lines': ['Un transformateur a 600 spires au primaire et 50 au secondaire ; il est alimenté sous '
                                                                                            '220 V. Calculer le rapport de transformation et U₂.',
                                                                                            'Solution : m = 50/600 ≈ 0,083 ; U₂ = m U₁ = 0,083 × 220 ≈ 18,3 V : transformateur '
                                                                                            'abaisseur.']},
                                                                                 {'h': 'Application 3',
                                                                                  'lines': ['Un transformateur parfait (m = 0,127) est alimenté sous 220 V ; le secondaire débite '
                                                                                            'I₂ = 2 A. Calculer U₂, I₁ et la puissance transmise.',
                                                                                            'Solution : U₂ = 0,127 × 220 ≈ 28 V ; I₁ = m I₂ = 0,254 A ; P = U₂ I₂ ≈ 56 VA.']}]}
