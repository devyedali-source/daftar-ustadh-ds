# سبورة كاملة لكل درس (نفس محتوى كتاب 7C، والرسوم من صفحات كتاب 7D)
BOARDS = {'Physique – Chapitre I : Cinématique du point — vitesse et accélération': [{'h': 'Situation de départ',
                                                                             'lines': ['Un passager assis dans un train qui roule est-il en mouvement ou au repos ? Tout dépend du '
                                                                                       'corps de référence choisi.']},
                                                                            {'h': 'I. Référentiel et repères',
                                                                             'lines': ['Le mouvement d’un corps est toujours décrit par rapport à un autre corps appelé '
                                                                                       'référentiel.',
                                                                                       'Référentiel terrestre : lié à la Terre (mouvements au voisinage du sol).',
                                                                                       'Référentiel géocentrique : centre de la Terre + trois étoiles lointaines (satellites, '
                                                                                       'Lune).',
                                                                                       'Référentiel héliocentrique (de Copernic) : centre du Soleil + trois étoiles lointaines '
                                                                                       '(planètes).',
                                                                                       'Repère d’espace (O, i⃗, j⃗, k⃗) lié au référentiel ; repère de temps : une origine des '
                                                                                       'dates et une unité (la seconde).',
                                                                                       'Point matériel : corps dont les dimensions sont négligeables devant les distances '
                                                                                       'parcourues.']},
                                                                            {'h': 'II. Vecteur position et équations horaires',
                                                                             'lines': ['Position du mobile M à la date t : OM⃗ = x i⃗ + y j⃗ + z k⃗.',
                                                                                       'x = f(t), y = g(t), z = h(t) sont les équations horaires (équations paramétriques) du '
                                                                                       'mouvement.',
                                                                                       'Trajectoire : ensemble des positions successives occupées par M ; son équation s’obtient '
                                                                                       'en éliminant t entre x(t) et y(t).'],
                                                                             'fig': {'page': 10,
                                                                                     'rect': [0.575, 0.605, 0.983, 0.935],
                                                                                     'caption': 'Repère d’espace (O, i⃗, j⃗, k⃗) et coordonnées de M'}},
                                                                            {'h': 'III. Vitesse',
                                                                             'lines': ['Vitesse moyenne entre t₁ et t₂ : V⃗m = (OM⃗₂ − OM⃗₁)/(t₂ − t₁) = ΔOM⃗/Δt.',
                                                                                       'Vitesse instantanée : V⃗ = dOM⃗/dt ; Vx = dx/dt, Vy = dy/dt, Vz = dz/dt ; V = √(Vx² + Vy² '
                                                                                       '+ Vz²).',
                                                                                       'Caractéristiques de V⃗ : origine M, direction tangente à la trajectoire, sens du '
                                                                                       'mouvement, valeur V en m·s⁻¹.'],
                                                                             'fig': {'page': 11,
                                                                                     'rect': [0.524, 0.391, 0.923, 0.621],
                                                                                     'caption': 'Vitesse moyenne entre M(t₁) et M(t₂)'}},
                                                                            {'h': 'IV. Accélération',
                                                                             'lines': ['Accélération moyenne : a⃗m = ΔV⃗/Δt ; accélération instantanée : a⃗ = dV⃗/dt = d²OM⃗/dt².',
                                                                                       'ax = dVx/dt = d²x/dt², ay = dVy/dt, az = dVz/dt ; unité : m·s⁻².',
                                                                                       'Repère de Frenet (M, τ⃗, n⃗) : a⃗ = aₜ τ⃗ + aₙ n⃗ avec aₜ = dV/dt et aₙ = V²/r (r : rayon '
                                                                                       'de courbure).',
                                                                                       'Mouvement accéléré si a⃗ · V⃗ > 0 ; retardé (décéléré) si a⃗ · V⃗ < 0 ; uniforme si a⃗ · '
                                                                                       'V⃗ = 0.']},
                                                                            {'h': 'V. Mouvements rectilignes',
                                                                             'lines': ['Mouvement rectiligne uniforme (MRU) : a = 0, V = constante, x = V t + X₀.',
                                                                                       'Mouvement rectiligne uniformément varié (MRUV) : a = constante, V = a t + V₀, x = ½ a t² + '
                                                                                       'V₀ t + X₀.',
                                                                                       'Relation indépendante du temps : V_B² − V_A² = 2 a (x_B − x_A).']},
                                                                            {'h': 'VI. Exploitation d’un enregistrement',
                                                                             'lines': ['Points enregistrés à intervalles de temps égaux T.',
                                                                                       'Vitesse au point n : Vₙ = (xₙ₊₁ − xₙ₋₁)/2T ; accélération : aₙ = (Vₙ₊₁ − Vₙ₋₁)/2T.',
                                                                                       'Pour un MRUV, la différence de deux distances successives est constante : r = a T².']},
                                                                            {'h': 'À retenir',
                                                                             'lines': ['V⃗ = dOM⃗/dt est tangente à la trajectoire ; a⃗ = dV⃗/dt.',
                                                                                       'Frenet : aₜ = dV/dt, aₙ = V²/r.',
                                                                                       'MRUV : V = a t + V₀ ; x = ½ a t² + V₀ t + X₀ ; V² − V₀² = 2a(x − X₀).']},
                                                                            {'h': 'Application 1',
                                                                             'lines': ['Les équations horaires d’un mobile sont x = 2t et y = t² (SI). Trouver l’équation de la '
                                                                                       'trajectoire, puis V⃗ et a⃗ à t = 1 s.',
                                                                                       'Solution : t = x/2 ⇒ y = x²/4 (parabole). Vx = 2, Vy = 2t ⇒ à t = 1 s : V = √(4 + 4) = 2√2 '
                                                                                       '≈ 2,83 m·s⁻¹. ax = 0, ay = 2 ⇒ a = 2 m·s⁻² (constante).']},
                                                                            {'h': 'Application 2',
                                                                             'lines': ['Une voiture part du repos avec une accélération constante a = 2 m·s⁻². Calculer sa vitesse '
                                                                                       'et la distance parcourue après 5 s, puis la distance nécessaire pour atteindre 20 m·s⁻¹.',
                                                                                       'Solution : V = a t = 2 × 5 = 10 m·s⁻¹ ; x = ½ a t² = ½ × 2 × 25 = 25 m. V² − 0 = 2 a d ⇒ d '
                                                                                       '= 400/4 = 100 m.']},
                                                                            {'h': 'Application 3',
                                                                             'lines': ['Un mobile décrit un cercle de rayon r = 2 m ; à un instant V = 4 m·s⁻¹ et dV/dt = 3 m·s⁻². '
                                                                                       'Calculer aₜ, aₙ et a.',
                                                                                       'Solution : aₜ = dV/dt = 3 m·s⁻² ; aₙ = V²/r = 16/2 = 8 m·s⁻² ; a = √(3² + 8²) = √73 ≈ 8,5 '
                                                                                       'm·s⁻². a⃗ · V⃗ > 0 : mouvement accéléré.']}],
 'Physique – Chapitre I : Relation fondamentale de la dynamique': [{'h': 'Situation de départ',
                                                                    'lines': ['Pourquoi un passager est-il projeté vers l’avant quand le bus freine brusquement ?']},
                                                                   {'h': 'I. Système mécanique',
                                                                    'lines': ['Un système est un ensemble de points matériels en interaction.',
                                                                              'Il peut être déformable ou indéformable ; s’il est indéformable (distances constantes), on '
                                                                              'l’appelle un solide.',
                                                                              'Masse du système : M = m₁ + m₂ + … + mₙ = Σ mᵢ (unité SI : le kilogramme, kg).',
                                                                              'Centre d’inertie G : point où s’applique le poids du système ; OG⃗ = (Σ mᵢ OMᵢ⃗) / M.',
                                                                              'Tout ce qui n’appartient pas au système constitue le milieu extérieur.']},
                                                                   {'h': 'II. Forces intérieures – forces extérieures',
                                                                    'lines': ['Force intérieure : force exercée par une partie du système sur une autre partie du même système.',
                                                                              'Force extérieure : force exercée par un agent extérieur sur le système.',
                                                                              'Une force peut être une force de contact ou une force à distance.',
                                                                              'Le caractère « intérieur » ou « extérieur » d’une force dépend du choix du système.']},
                                                                   {'h': 'Exemple 1 : camion et remorque',
                                                                    'lines': ['Système {remorque R} : la force F⃗ exercée par le camion C est une force extérieure (comme les '
                                                                              'actions de l’air, de la route et de la Terre).',
                                                                              'Système {remorque + camion} : la même force F⃗ devient une force intérieure.'],
                                                                    'fig': {'page': 19,
                                                                            'rect': [0.517, 0.697, 0.896, 0.838],
                                                                            'caption': '(a) Le camion C tire la remorque R ; (b) force F⃗ exercée sur la remorque'}},
                                                                   {'h': 'Exemple 2 : Terre, Lune et Soleil',
                                                                    'lines': ['Système 1 {Terre + Lune} : F⃗₁ et F⃗₂ sont intérieures ; F⃗₁S et F⃗₂S (actions du Soleil) sont '
                                                                              'extérieures.',
                                                                              'Système 2 {Terre + Lune + Soleil} : toutes ces forces sont intérieures.'],
                                                                    'fig': {'page': 20, 'rect': [0.601, 0.14, 0.981, 0.335], 'caption': 'Interactions Terre – Lune – Soleil'}},
                                                                   {'h': 'III. Relation fondamentale de la dynamique (R.F.D)',
                                                                    'lines': ['Énoncé : dans un repère galiléen, si des forces F⃗₁, F⃗₂, …, F⃗ₙ agissent sur un corps de masse m, '
                                                                              'on a à chaque instant :',
                                                                              'Σ F⃗ext = m · a⃗   (m en kg, a en m·s⁻², F en N)',
                                                                              'Remarque : la R.F.D ne s’applique qu’aux corps dont la vitesse est très petite devant celle de la '
                                                                              'lumière.']},
                                                                   {'h': 'Méthode d’application de la R.F.D',
                                                                    'lines': ['1) Préciser le système étudié.',
                                                                              '2) Faire l’inventaire des forces extérieures appliquées au système.',
                                                                              '3) Choisir le repère (galiléen) d’étude du mouvement.',
                                                                              '4) Faire un schéma clair : système, forces, repère.',
                                                                              '5) Écrire Σ F⃗ext = m a⃗ puis projeter sur les axes du repère.']},
                                                                   {'h': 'Repères galiléens',
                                                                    'lines': ['Ce sont les repères dans lesquels la R.F.D est vérifiée : repère de Copernic, repère de Kepler, '
                                                                              'repère géocentrique, repère terrestre (pour des mouvements de courte durée).']},
                                                                   {'h': 'IV. Principe de l’inertie',
                                                                    'lines': ['Dans un repère galiléen, si Σ F⃗ext = 0⃗, le centre d’inertie G est :',
                                                                              'au repos si v⃗ = 0⃗ (équilibre),',
                                                                              'en mouvement rectiligne uniforme si v⃗ = constante.',
                                                                              'Réponse à la situation de départ : quand le bus freine, aucune force ne freine le passager ; par '
                                                                              'inertie il garde sa vitesse et part vers l’avant.']},
                                                                   {'h': 'À retenir',
                                                                    'lines': ['Système = ensemble de points matériels ; solide = système indéformable.',
                                                                              'Intérieure / extérieure : cela dépend du système choisi.',
                                                                              'R.F.D : Σ F⃗ext = m a⃗ (repère galiléen).',
                                                                              'Inertie : Σ F⃗ext = 0⃗ ⇔ repos ou mouvement rectiligne uniforme.']},
                                                                   {'h': 'Application 1',
                                                                    'lines': ['Une caisse de 10 kg est tirée horizontalement par une force de 30 N, sans frottement. Calculer son '
                                                                              'accélération.',
                                                                              'Solution : système {caisse} ; forces : poids P⃗, réaction R⃗, traction F⃗. Projection sur l’axe '
                                                                              'horizontal : F = m a ⇒ a = F/m = 30/10 = 3 m·s⁻².']},
                                                                   {'h': 'Application 2',
                                                                    'lines': ['Un solide de 2 kg, initialement au repos sur un plan horizontal, est soumis à une force horizontale '
                                                                              'F = 10 N ; les frottements équivalent à une force f = 4 N opposée au mouvement.',
                                                                              '1) Calculer l’accélération.  2) Quelle distance parcourt-il en 2 s ?',
                                                                              'Solution : 1) F − f = m a ⇒ a = (10 − 4)/2 = 3 m·s⁻².  2) Mouvement uniformément accéléré partant '
                                                                              'du repos : x = ½ a t² = ½ × 3 × 2² = 6 m.']},
                                                                   {'h': 'Application 3',
                                                                    'lines': ['Un ascenseur de masse 500 kg monte avec une accélération de 1 m·s⁻². Calculer la tension T du câble '
                                                                              '(g = 10 m·s⁻²).',
                                                                              'Solution : système {ascenseur} ; forces : poids P⃗ (vers le bas), tension T⃗ (vers le haut). Sur '
                                                                              'l’axe vertical ascendant : T − m g = m a ⇒ T = m (g + a) = 500 × 11 = 5 500 N.']}],
 'Physique – Chapitre II : Mouvement d’un projectile dans le champ de pesanteur': [{'h': 'Situation de départ',
                                                                                    'lines': ['Sous quel angle un joueur doit-il lancer un ballon pour l’envoyer le plus loin '
                                                                                              'possible ?']},
                                                                                   {'h': 'I. Conditions initiales',
                                                                                    'lines': ['Un solide de masse m, de centre d’inertie G, est lancé à t = 0 du point O (origine '
                                                                                              'du repère) avec une vitesse V⃗₀ faisant l’angle α avec l’horizontale.',
                                                                                              'À t = 0 : x₀ = 0, y₀ = 0 ; V₀x = V₀ cos α, V₀y = V₀ sin α.',
                                                                                              'Frottements de l’air négligés : la seule force est le poids P⃗.',
                                                                                              'R.F.D : Σ F⃗ext = m a⃗ ⇒ P⃗ = m a⃗ ⇒ a⃗ = g⃗.'],
                                                                                    'fig': {'page': 26,
                                                                                            'rect': [0.541, 0.097, 0.882, 0.256],
                                                                                            'caption': 'Trajectoire d’un projectile lancé de O avec V⃗₀'}},
                                                                                   {'h': 'II. Équations horaires',
                                                                                    'lines': ['Sur (Ox) : ax = 0 ⇒ mouvement rectiligne uniforme : Vx = V₀ cos α ; x = V₀ cos α · '
                                                                                              't   (1)',
                                                                                              'Sur (Oy) : ay = −g ⇒ mouvement rectiligne uniformément varié : Vy = −g t + V₀ sin α '
                                                                                              '; y = −½ g t² + V₀ sin α · t   (2)']},
                                                                                   {'h': 'III. Équation de la trajectoire',
                                                                                    'lines': ['De (1) : t = x / (V₀ cos α), on remplace dans (2) :',
                                                                                              'y = − g x² / (2 V₀² cos² α) + x tan α',
                                                                                              'La trajectoire est une parabole tangente en O au vecteur V⃗₀.']},
                                                                                   {'h': 'IV. Points particuliers',
                                                                                    'lines': ['Sommet S : V_Sy = 0 (ou dy/dx = 0) ⇒ t_S = V₀ sin α / g ; V_S = V₀ cos α.',
                                                                                              'x_S = V₀² sin 2α / (2g) ; y_S = V₀² sin² α / (2g) : c’est la flèche.',
                                                                                              'Point de chute M (même niveau que O, y_M = 0) : x_M = V₀² sin 2α / g : c’est la '
                                                                                              'portée.',
                                                                                              'Portée maximale pour sin 2α = 1 ⇒ α = π/4 = 45° : X_max = V₀²/g.',
                                                                                              'Flèche maximale pour α = π/2 (tir vertical) : Y_max = V₀²/(2g).',
                                                                                              'Remarque : les conditions initiales changent d’un exercice à l’autre ; il faut '
                                                                                              'toujours les écrire à partir de la figure.']},
                                                                                   {'h': 'V. Parabole de sûreté',
                                                                                    'lines': ['V₀ fixé, α variable : un point N(X, Y) est atteint si l’équation du second degré en '
                                                                                              'tan α a des solutions (Δ ≥ 0).',
                                                                                              'On trouve : Y ≤ − g X² / (2 V₀²) + V₀² / (2g).',
                                                                                              'La parabole Y = − g X²/(2V₀²) + V₀²/(2g) est l’enveloppe de toutes les trajectoires '
                                                                                              ': parabole de sûreté.'],
                                                                                    'fig': {'page': 29,
                                                                                            'rect': [0.522, 0.07, 0.882, 0.27],
                                                                                            'caption': 'Parabole de sûreté : enveloppe des trajectoires de même V₀'}},
                                                                                   {'h': 'À retenir',
                                                                                    'lines': ['a⃗ = g⃗ : MRU sur l’horizontale, MRUV sur la verticale.',
                                                                                              'y = − g x²/(2V₀² cos² α) + x tan α.',
                                                                                              'Flèche y_S = V₀² sin² α/(2g) ; portée x_M = V₀² sin 2α/g ; portée maximale à 45°.']},
                                                                                   {'h': 'Application 1',
                                                                                    'lines': ['Un ballon est lancé du sol avec V₀ = 20 m·s⁻¹ sous α = 30° (g = 10 m·s⁻²). Calculer '
                                                                                              'la flèche, la portée et la durée du vol.',
                                                                                              'Solution : y_S = 400 × 0,25 / 20 = 5 m ; x_M = 400 × sin 60° / 10 ≈ 34,6 m ; durée '
                                                                                              '= 2 t_S = 2 V₀ sin α / g = 2 × 20 × 0,5 / 10 = 2 s.']},
                                                                                   {'h': 'Application 2',
                                                                                    'lines': ['Une bille est lancée horizontalement (α = 0) avec V₀ = 5 m·s⁻¹ depuis une table de '
                                                                                              'hauteur h = 1,25 m. Où touche-t-elle le sol ?',
                                                                                              'Solution : origine au point de lancement, axe Oy vers le bas : x = 5 t ; y = 5 t². '
                                                                                              'Au sol y = 1,25 ⇒ t² = 0,25 ⇒ t = 0,5 s ; x = 5 × 0,5 = 2,5 m du pied de la '
                                                                                              'table.']},
                                                                                   {'h': 'Application 3',
                                                                                    'lines': ['Avec V₀ = 10 m·s⁻¹ (g = 10 m·s⁻²), quelle est la portée maximale ? Peut-on '
                                                                                              'atteindre le point N(5 m ; 4 m) ?',
                                                                                              'Solution : X_max = V₀²/g = 100/10 = 10 m. Parabole de sûreté en X = 5 : Y = −10 × '
                                                                                              '25/200 + 100/20 = −1,25 + 5 = 3,75 m. Or 4 > 3,75 : le point N ne peut pas être '
                                                                                              'atteint.']}],
 'Physique – Chapitre II : Solide sur un plan incliné et sur une piste circulaire': [{'h': 'Situation de départ',
                                                                                      'lines': ['Pourquoi un skieur va-t-il de plus en plus vite sur une pente, et pourquoi la '
                                                                                                'piste « pousse » moins fort au sommet d’une bosse ?']},
                                                                                     {'h': 'I. Solide sur un plan incliné rugueux',
                                                                                      'lines': ['Système : le solide S de centre d’inertie G, qui descend une piste faisant '
                                                                                                'l’angle α avec l’horizontale.',
                                                                                                'Forces : le poids P⃗, la réaction normale R⃗n, la force de frottement f⃗ (opposée '
                                                                                                'au mouvement).',
                                                                                                'Repère (G, x, y) : Gx suivant la ligne de plus grande pente, Gy perpendiculaire à '
                                                                                                'la piste.',
                                                                                                'R.F.D : P⃗ + R⃗n + f⃗ = m a⃗.'],
                                                                                      'fig': {'page': 36,
                                                                                              'rect': [0.635, 0.145, 0.857, 0.306],
                                                                                              'caption': 'Forces sur un solide qui descend un plan incliné rugueux'}},
                                                                                     {'h': '1. Nature du mouvement',
                                                                                      'lines': ['Projection sur Gx : P sin α − f = m a ⇒ a = (m g sin α − f)/m = constante.',
                                                                                                'Le mouvement est rectiligne uniformément varié (R.U.V).',
                                                                                                'Autre méthode (théorème de l’énergie cinétique) : ½ m v² − ½ m V₀² = m g (x − X₀) '
                                                                                                'sin α − f (x − X₀) ; en dérivant par rapport au temps on retrouve a = (m g sin α '
                                                                                                '− f)/m.',
                                                                                                'Sans frottement (f = 0) : a = g sin α.']},
                                                                                     {'h': '2. Réaction de la piste',
                                                                                      'lines': ['R⃗ = R⃗n + f⃗ ⇒ R = √(Rn² + f²).',
                                                                                                'Projection sur Gy (pas de mouvement) : −P cos α + Rn = 0 ⇒ Rn = m g cos α.',
                                                                                                'Projection sur Gx : f = m g sin α − m a.',
                                                                                                'Donc R = √((m g cos α)² + (m g sin α − m a)²).']},
                                                                                     {'h': 'II. Solide sur une piste circulaire lisse',
                                                                                      'lines': ['Un solide ponctuel de masse m glisse sans frottement sur une piste circulaire de '
                                                                                                'centre O et de rayon r ; sa position M est repérée par l’angle θ.',
                                                                                                'Forces : le poids P⃗ et la réaction normale R⃗n (piste lisse : R = Rn).',
                                                                                                'On utilise la normale centripète n⃗ (dirigée de M vers O).'],
                                                                                      'fig': {'page': 37,
                                                                                              'rect': [0.63, 0.323, 0.862, 0.472],
                                                                                              'caption': 'Solide sur une piste circulaire : position M repérée par θ'}},
                                                                                     {'h': '1. Vitesse au point M',
                                                                                      'lines': ['Théorème de l’énergie cinétique entre A et M : ½ m V_M² − ½ m V_A² = W(P⃗) + '
                                                                                                'W(R⃗n).',
                                                                                                'W(R⃗n) = 0 (R⃗n ⊥ déplacement) ; W(P⃗) = m g h avec h = r sin θ.',
                                                                                                'V_M = √(V_A² + 2 g r sin θ).']},
                                                                                     {'h': '2. Réaction de la piste en M',
                                                                                      'lines': ['R.F.D en M : P⃗ + R⃗n = m a⃗ ; projection sur n⃗ : −P sin θ + R = m a_n = m '
                                                                                                'V_M²/r.',
                                                                                                'R = m g sin θ + m V_M²/r = 3 m g sin θ + m V_A²/r.',
                                                                                                'Le solide quitte la piste quand R s’annule (R = 0).']},
                                                                                     {'h': 'À retenir',
                                                                                      'lines': ['Plan incliné : a = g sin α − f/m ; Rn = m g cos α ; R = √(Rn² + f²).',
                                                                                                'Piste circulaire lisse : V_M² = V_A² + 2 g h ; R − (composante normale du poids) '
                                                                                                '= m V²/r.']},
                                                                                     {'h': 'Application 1',
                                                                                      'lines': ['Un solide de 2 kg glisse sur un plan incliné de 30° ; la force de frottement vaut '
                                                                                                'f = 4 N (g = 10 m·s⁻²). Calculer a, Rn et R.',
                                                                                                'Solution : a = g sin α − f/m = 10 × 0,5 − 4/2 = 3 m·s⁻². Rn = m g cos α = 20 × '
                                                                                                '0,866 ≈ 17,3 N. R = √(17,3² + 4²) ≈ 17,8 N.']},
                                                                                     {'h': 'Application 2',
                                                                                      'lines': ['Le même solide part du repos sans frottement sur une pente de 30° de longueur 2,5 '
                                                                                                'm. Quelle est sa vitesse en bas ?',
                                                                                                'Solution : a = g sin α = 5 m·s⁻² ; V² = 2 a L = 2 × 5 × 2,5 = 25 ⇒ V = 5 m·s⁻¹ '
                                                                                                '(même résultat par l’énergie : V² = 2 g h avec h = 1,25 m).']},
                                                                                     {'h': 'Application 3',
                                                                                      'lines': ['Une bille de 0,1 kg part de A avec V_A = 2 m·s⁻¹ sur une piste circulaire lisse '
                                                                                                'de rayon r = 0,5 m. Calculer V_M et R pour θ = 90° (point le plus bas B). g = 10 '
                                                                                                'm·s⁻².',
                                                                                                'Solution : V_M² = 4 + 2 × 10 × 0,5 × 1 = 14 ⇒ V_M ≈ 3,74 m·s⁻¹. R = 3 m g sin θ + '
                                                                                                'm V_A²/r = 3 × 0,1 × 10 × 1 + 0,1 × 4/0,5 = 3 + 0,8 = 3,8 N.']}],
 'Physique – Chapitre II : Particule chargée dans un champ électrique uniforme': [{'h': 'Situation de départ',
                                                                                   'lines': ['Dans un ancien téléviseur ou un oscilloscope, comment dirige-t-on le faisceau '
                                                                                             'd’électrons vers un point précis de l’écran ?']},
                                                                                  {'h': 'I. Particule chargée',
                                                                                   'lines': ['Particule de l’ordre de l’atome portant une charge : ion, proton ou électron.',
                                                                                             'Proton : m_p = 1,67·10⁻²⁷ kg ; q = +e = 1,6·10⁻¹⁹ C.',
                                                                                             'Électron : m_e = 9,1·10⁻³¹ kg ; q = −e = −1,6·10⁻¹⁹ C.',
                                                                                             'Ion ᴬXⁿ⁺ : m ≈ A·m_p ; q = +n e.  Ion ᴬXⁿ⁻ : m ≈ A·m_p ; q = −n e.']},
                                                                                  {'h': 'II. Champ électrique uniforme et force électrostatique',
                                                                                   'lines': ['Condensateur plan : deux plaques conductrices parallèles portant +Q et −Q ; tension '
                                                                                             'U_AB = V_A − V_B.',
                                                                                             'Entre les plaques règne un champ E⃗ uniforme (même direction, même sens, même '
                                                                                             'valeur), perpendiculaire aux plaques, dirigé de la plaque + vers la plaque −.',
                                                                                             'Valeur : E = U/d (U en V, d en m, E en V·m⁻¹).',
                                                                                             'Force électrostatique : F⃗ = q E⃗ ; F = |q| E. Si q > 0, F⃗ et E⃗ ont le même sens ; '
                                                                                             'si q < 0, sens opposés.',
                                                                                             'Le poids de la particule est négligeable devant F⃗.']},
                                                                                  {'h': 'III. Mouvement dans un accélérateur',
                                                                                   'lines': ['La particule (q > 0) entre en T sans vitesse et sort en T’ ; tension U₀ = V_A − V_C '
                                                                                             '> 0 entre les plaques A et C distantes de d₀.',
                                                                                             'R.F.D : q E⃗₀ = m a⃗ ⇒ a = q E₀/m = q U₀/(m d₀) = constante : mouvement rectiligne '
                                                                                             'uniformément accéléré.',
                                                                                             'Théorème de l’énergie cinétique entre T et T’ : ½ m V² − 0 = q U₀ ⇒ V_T’ = √(2 q U₀ '
                                                                                             '/ m).'],
                                                                                   'fig': {'page': 44,
                                                                                           'rect': [0.645, 0.159, 0.865, 0.33],
                                                                                           'caption': 'Accélérateur : la particule entre en T sans vitesse'}},
                                                                                  {'h': 'IV. Mouvement dans un déviateur',
                                                                                   'lines': ['Entre T’ et O : aucune force ⇒ mouvement rectiligne uniforme, V₀ = V_T’.',
                                                                                             'En O, la particule entre perpendiculairement à E⃗ entre deux plaques P₁, P₂ '
                                                                                             '(longueur l, distance d, tension U).',
                                                                                             'Conditions initiales : x₀ = 0, y₀ = 0 ; V₀x = V₀, V₀y = 0.',
                                                                                             'R.F.D : a⃗ = (q/m) E⃗ ⇒ ax = 0 ; ay = q U/(m d).',
                                                                                             'Sur Ox (MRU) : x = V₀ t   (1)   Sur Oy (MRUV) : Vy = q U t/(m d) ; y = q U t²/(2 m '
                                                                                             'd)   (2)',
                                                                                             'Trajectoire : y = q U x² / (2 m d V₀²) pour 0 ≤ x ≤ l : arc de parabole.',
                                                                                             'Avec V₀² = 2 q U₀/m : y = U x²/(4 d U₀) : la trajectoire ne dépend ni de q ni de m.'],
                                                                                   'fig': {'page': 45,
                                                                                           'rect': [0.437, 0.065, 0.886, 0.236],
                                                                                           'caption': 'Accélérateur puis déviateur : trajectoire parabolique entre P₁ et P₂'}},
                                                                                  {'h': 'V. Sortie du déviateur et déviation',
                                                                                   'lines': ['Durée de passage : t_S = l/V₀ ; ordonnée de sortie : y_S = q U l² / (2 m d V₀²).',
                                                                                             'Vitesse de sortie : V_Sx = V₀ ; V_Sy = q U l / (m d V₀).',
                                                                                             'Déviation angulaire α (entre V⃗₀ et V⃗_S) : tan α = V_Sy/V_Sx = (dy/dx)_S = q U l / '
                                                                                             '(m d V₀²).',
                                                                                             'La tangente en S coupe l’axe Ox au milieu des plaques (x = l/2) ⇒ tan α = 2 y_S / l.',
                                                                                             'Après S : plus de force ⇒ mouvement rectiligne uniforme suivant la tangente en S.',
                                                                                             'Déflexion sur un écran placé à la distance D des plaques : O’I = (D + l/2) tan α.'],
                                                                                   'fig': {'page': 46,
                                                                                           'rect': [0.33, 0.2, 0.86, 0.45],
                                                                                           'caption': 'Déviation angulaire α et déflexion O’I sur l’écran'}},
                                                                                  {'h': 'À retenir',
                                                                                   'lines': ['E = U/d ; F⃗ = q E⃗ ; a = q U/(m d).',
                                                                                             'Accélérateur : V = √(2 q U₀/m).',
                                                                                             'Déviateur : y = q U x²/(2 m d V₀²) ; tan α = q U l/(m d V₀²) ; O’I = (D + l/2) tan '
                                                                                             'α.']},
                                                                                  {'h': 'Application 1',
                                                                                   'lines': ['Un proton est accéléré sans vitesse initiale sous U₀ = 1 000 V. Calculer sa vitesse '
                                                                                             'de sortie (m_p = 1,67·10⁻²⁷ kg, e = 1,6·10⁻¹⁹ C).',
                                                                                             'Solution : V = √(2 e U₀/m) = √(2 × 1,6·10⁻¹⁹ × 1 000 / 1,67·10⁻²⁷) = √(1,92·10¹¹) ≈ '
                                                                                             '4,4·10⁵ m·s⁻¹.']},
                                                                                  {'h': 'Application 2',
                                                                                   'lines': ['Des plaques distantes de d = 2 cm sont soumises à U = 400 V. Calculer E et la force '
                                                                                             'subie par un électron.',
                                                                                             'Solution : E = U/d = 400/0,02 = 2·10⁴ V·m⁻¹ ; F = e E = 1,6·10⁻¹⁹ × 2·10⁴ = '
                                                                                             '3,2·10⁻¹⁵ N, de sens opposé à E⃗ (charge négative).']},
                                                                                  {'h': 'Application 3',
                                                                                   'lines': ['Une particule accélérée sous U₀ = 1 000 V entre dans un déviateur : l = 4 cm, d = 2 '
                                                                                             'cm, U = 200 V. Calculer y_S et tan α ; puis la déflexion sur un écran à D = 20 cm.',
                                                                                             'Solution : y = U x²/(4 d U₀) ⇒ y_S = 200 × 0,04² / (4 × 0,02 × 1 000) = 0,32/80 = '
                                                                                             '4·10⁻³ m = 4 mm. tan α = 2 y_S/l = 0,008/0,04 = 0,2. O’I = (0,20 + 0,02) × 0,2 = '
                                                                                             '0,044 m = 4,4 cm.']}],
 'Physique – Chapitre II : Satellites et gravitation': [{'h': 'Situation de départ',
                                                         'lines': ['Pourquoi un satellite de télévision semble-t-il immobile dans le ciel, alors qu’il tourne autour de la Terre '
                                                                   '?']},
                                                        {'h': 'I. Mouvement circulaire uniforme (rappel)',
                                                         'lines': ['Mouvement sur un cercle de rayon R avec une vitesse de valeur constante.',
                                                                   'Abscisse angulaire θ(t) ; abscisse curviligne s = R θ ; vitesse angulaire ω = dθ/dt ; vitesse linéaire v = '
                                                                   'ds/dt = R ω.',
                                                                   'Repère de Frenet : a⃗ = aₜ t⃗ + aₙ n⃗ avec aₜ = dv/dt et aₙ = v²/R.',
                                                                   'Dans un M.C.U : aₜ = 0 ⇒ a = aₙ = v²/R = R ω² : accélération centripète.',
                                                                   'Équations horaires : θ = ω t + θ₀ ; s = v t + s₀ ; période T = 2π/ω.'],
                                                         'fig': {'page': 55,
                                                                 'rect': [0.643, 0.711, 0.882, 0.911],
                                                                 'caption': 'Repère de Frenet (t⃗, n⃗) dans un mouvement circulaire'}},
                                                        {'h': 'II. Loi de la gravitation universelle',
                                                         'lines': ['Deux corps de masses m₁ et m₂ dont les centres sont distants de d s’attirent : F₁/₂ = F₂/₁ = G m₁ m₂ / d².',
                                                                   'G = 6,67·10⁻¹¹ S.I (constante de gravitation universelle).',
                                                                   'Satellite de masse m sur une orbite de rayon r = R + h autour de la Terre (masse M, rayon R), étudié dans le '
                                                                   'référentiel géocentrique.',
                                                                   'Seule force : F⃗ = G m M / r² · n⃗ (n⃗ : vecteur unitaire centripète).'],
                                                         'fig': {'page': 57,
                                                                 'rect': [0.5, 0.106, 0.87, 0.356],
                                                                 'caption': 'Satellite sur une orbite circulaire de rayon r = R + h'}},
                                                        {'h': 'III. Pesanteur à l’altitude h',
                                                         'lines': ['Le poids est la force de gravitation : m g = G m M / r² ⇒ g = G M / (R + h)².',
                                                                   'Au sol : g₀ = G M / R² ⇒ G M = g₀ R².',
                                                                   'Donc g = g₀ R² / r².']},
                                                        {'h': 'IV. Nature du mouvement et vitesses',
                                                         'lines': ['R.F.D : F⃗ = m a⃗. Sur la tangente : 0 = m aₜ ⇒ v = constante. Sur la normale : G m M/r² = m v²/r.',
                                                                   'Le mouvement du satellite est circulaire uniforme.',
                                                                   'Vitesse linéaire : v = √(G M / r) = R √(g₀ / r).',
                                                                   'Vitesse angulaire : ω = v/r = √(G M / r³).',
                                                                   'Période : T = 2π/ω = 2π r / v.']},
                                                        {'h': 'V. Troisième loi de Kepler',
                                                         'lines': ['Pour tous les satellites d’une même planète : r³ / T² = G M / (4π²) = constante.',
                                                                   'Ce rapport ne dépend pas de la masse du satellite.']},
                                                        {'h': 'VI. Satellite géostationnaire',
                                                         'lines': ['Il paraît immobile pour un observateur terrestre :',
                                                                   'son orbite est dans le plan de l’équateur ; il tourne dans le même sens que la Terre ;',
                                                                   'sa période est celle de la rotation de la Terre : T₀ = 24 h = 86 400 s.',
                                                                   'r = ∛(T₀² R² g₀ / 4π²) ⇒ altitude H = r − R ≈ 36 000 km.'],
                                                         'fig': {'page': 58, 'rect': [0.534, 0.368, 0.944, 0.508], 'caption': 'Satellite géostationnaire dans le plan équatorial'}},
                                                        {'h': 'VII. Énergie du système {satellite + Terre}',
                                                         'lines': ['Énergie cinétique : Ec = ½ m v² = G m M / (2r).',
                                                                   'Énergie potentielle : Ep = − G m M / r + K (K = 0 si la référence est à l’infini).',
                                                                   'Énergie mécanique : E = − G m M / (2r) + K.',
                                                                   'Vitesse de satellisation (orbite rasante, r = R) : V₁ = √(G M / R) ≈ 7,9 km·s⁻¹.',
                                                                   'Vitesse de libération (pour échapper à l’attraction) : V_L = √(2 G M / R) ≈ 11,2 km·s⁻¹.']},
                                                        {'h': 'À retenir',
                                                         'lines': ['v = √(G M/r) ; T = 2π r/v ; r³/T² = G M/4π² ; g = g₀ R²/r².',
                                                                   'Géostationnaire : plan équatorial, T₀ = 24 h, altitude ≈ 36 000 km.',
                                                                   'V₁ = √(GM/R) ; V_L = √(2GM/R) = √2 · V₁.']},
                                                        {'h': 'Application 1',
                                                         'lines': ['Calculer g à l’altitude h = 6 400 km (R = 6 400 km, g₀ = 9,8 m·s⁻²).',
                                                                   'Solution : r = R + h = 2R ⇒ g = g₀ R²/(2R)² = g₀/4 = 9,8/4 ≈ 2,45 m·s⁻².']},
                                                        {'h': 'Application 2',
                                                         'lines': ['Un satellite tourne à h = 600 km. Calculer sa vitesse et sa période (R = 6 400 km, g₀ = 9,8 m·s⁻²).',
                                                                   'Solution : r = 7 000 km = 7·10⁶ m. v = R √(g₀/r) = 6,4·10⁶ × √(9,8/7·10⁶) = 6,4·10⁶ × 1,18·10⁻³ ≈ 7,57·10³ '
                                                                   'm·s⁻¹. T = 2π r/v = 2π × 7·10⁶ / 7,57·10³ ≈ 5 810 s ≈ 1 h 37 min.']},
                                                        {'h': 'Application 3',
                                                         'lines': ['La Lune tourne autour de la Terre en T ≈ 27,3 jours à r ≈ 384 000 km. En utilisant la loi de Kepler, retrouver '
                                                                   'l’altitude d’un satellite géostationnaire (T₀ = 1 jour, R = 6 400 km).',
                                                                   'Solution : r³/T² = constante ⇒ r_géo = r_Lune × (T₀/T)^(2/3) = 384 000 × (1/27,3)^(2/3) ≈ 384 000 / 9,07 ≈ 42 '
                                                                   '300 km ⇒ H = 42 300 − 6 400 ≈ 36 000 km.']}],
 'Physique – Chapitre II : Particule chargée dans un champ magnétique — force de Lorentz': [{'h': 'Situation de départ',
                                                                                             'lines': ['Quand on approche un aimant d’un tube à électrons, le spot lumineux se '
                                                                                                       'déplace sur l’écran. Quelle force dévie les électrons ?']},
                                                                                            {'h': 'I. Mise en évidence',
                                                                                             'lines': ['Expérience 1 : un faisceau d’électrons va en ligne droite vers l’écran ; '
                                                                                                       'en approchant le pôle nord d’un aimant le spot monte, avec le pôle sud il '
                                                                                                       'descend.',
                                                                                                       'Expérience 2 (bobines de Helmholtz, champ B⃗ uniforme) : si B⃗ ⊥ V⃗ la '
                                                                                                       'trajectoire est un cercle ; si B⃗ // V⃗ ou B⃗ = 0⃗ elle est rectiligne.',
                                                                                                       'Le rayon diminue quand B augmente et augmente avec la vitesse.',
                                                                                                       'Interprétation : une force magnétique, perpendiculaire à V⃗ et à B⃗, dévie '
                                                                                                       'constamment les électrons ; elle est nulle si V⃗ // B⃗.']},
                                                                                            {'h': 'II. Force de Lorentz',
                                                                                             'lines': ['Une particule de charge q, de vitesse V⃗, dans un champ B⃗ subit : F⃗ = q '
                                                                                                       'V⃗ ∧ B⃗.',
                                                                                                       'Point d’application : la particule. Direction : perpendiculaire au plan '
                                                                                                       '(V⃗, B⃗).',
                                                                                                       'Sens : le trièdre (qV⃗, B⃗, F⃗) est direct (règle de la main droite, des '
                                                                                                       'trois doigts ou de l’observateur d’Ampère).',
                                                                                                       'Règle des trois doigts de la main droite : pouce → qV⃗ ; index → B⃗ ; '
                                                                                                       'majeur → F⃗.',
                                                                                                       'Si q < 0, qV⃗ est de sens contraire à V⃗.',
                                                                                                       'Intensité : F = |q| V B |sin(V⃗, B⃗)| ; si V⃗ // B⃗ alors F = 0.',
                                                                                                       'Conventions : ⊗ vecteur entrant dans le plan de la figure ; ⊙ vecteur '
                                                                                                       'sortant.'],
                                                                                             'fig': {'page': 66,
                                                                                                     'rect': [0.686, 0.383, 0.816, 0.503],
                                                                                                     'caption': 'Règle de la main droite pour le sens de F⃗'}},
                                                                                            {'h': 'III. Mouvement dans un champ uniforme (V⃗₀ ⊥ B⃗)',
                                                                                             'lines': ['En O, à t = 0 : V⃗₀ // Ox, B⃗ // Oz ; poids négligeable devant F⃗.',
                                                                                                       'R.F.D : a⃗ = (q/m) V⃗ ∧ B⃗.',
                                                                                                       'a⃗ ⊥ B⃗ ⇒ a_z = 0 ⇒ z = 0 : le mouvement est plan, dans le plan '
                                                                                                       'perpendiculaire à B⃗.',
                                                                                                       'a⃗ ⊥ V⃗ ⇒ aₜ = dV/dt = 0 ⇒ V = V₀ : le mouvement est uniforme.',
                                                                                                       'a = aₙ ⇒ |q| V₀ B / m = V₀² / r ⇒ r = m V₀ / (|q| B) = constante.',
                                                                                                       'La trajectoire est un cercle : mouvement circulaire uniforme ; le centre C '
                                                                                                       'est sur la perpendiculaire à V⃗₀ en O.'],
                                                                                             'fig': {'page': 67,
                                                                                                     'rect': [0.58, 0.19, 0.879, 0.45],
                                                                                                     'caption': 'Trajectoire circulaire d’une particule (q > 0) dans B⃗ entrant'}},
                                                                                            {'h': 'Grandeurs du mouvement',
                                                                                             'lines': ['Vitesse : V = |q| r B / m ; vitesse angulaire : ω = V/r = |q| B / m.',
                                                                                                       'Période : T = 2π m / (|q| B) ; fréquence : f = |q| B / (2π m).',
                                                                                                       'ω, T et f ne dépendent ni du rayon ni de la vitesse.',
                                                                                                       'Étude énergétique : F⃗ ⊥ V⃗ ⇒ puissance P = F⃗·V⃗ = 0 ⇒ W(F⃗) = 0 ⇒ '
                                                                                                       'l’énergie cinétique reste constante.']},
                                                                                            {'h': 'IV. Déflexion magnétique',
                                                                                             'lines': ['Une particule entre en O dans une zone de champ B⃗ de largeur l, décrit un '
                                                                                                       'arc de cercle de rayon r et sort en S.',
                                                                                                       'Déviation angulaire α : sin α = l / r = l |q| B / (m V₀). Si r = l : α = '
                                                                                                       'π/2 (quart de cercle).',
                                                                                                       'Après S : mouvement rectiligne uniforme ; sur un écran à la distance D : '
                                                                                                       'O’I = y_S + D tan α avec y_S = r − r cos α.']},
                                                                                            {'h': 'V. Spectrographe de masse',
                                                                                             'lines': ['Il sert à séparer les isotopes d’un élément : chambre d’ionisation, '
                                                                                                       'chambre d’accélération, chambre de déviation.',
                                                                                                       'Accélération sous la tension U : ½ m V₀² = q U ⇒ V₀ = √(2 q U / m).',
                                                                                                       'Déviation : demi-cercle de rayon r = m V₀/(q B) = (1/B) √(2 m U / q).',
                                                                                                       'Les ions lourds décrivent un plus grand cercle : ils arrivent en des '
                                                                                                       'points différents A₁, A₂.',
                                                                                                       'Distance entre les impacts : A₁A₂ = 2(r₁ − r₂) = √(8U/(q B²)) (√m₁ − '
                                                                                                       '√m₂).'],
                                                                                             'fig': {'page': 69,
                                                                                                     'rect': [0.413, 0.292, 0.874, 0.583],
                                                                                                     'caption': 'Spectrographe de masse : séparation des ions de masses m₁ et m₂'}},
                                                                                            {'h': 'À retenir',
                                                                                             'lines': ['F⃗ = q V⃗ ∧ B⃗ ; F = |q| V B sin α ; F⃗ ne travaille pas.',
                                                                                                       'V⃗₀ ⊥ B⃗ : mouvement circulaire uniforme de rayon r = m V₀/(|q| B) ; T = '
                                                                                                       '2π m/(|q| B).',
                                                                                                       'Spectrographe : r = (1/B) √(2 m U / q).']},
                                                                                            {'h': 'Application 1',
                                                                                             'lines': ['Un électron (V = 2·10⁷ m·s⁻¹) entre perpendiculairement dans B = 10⁻³ T. '
                                                                                                       'Calculer F et le rayon (e = 1,6·10⁻¹⁹ C, m = 9,1·10⁻³¹ kg).',
                                                                                                       'Solution : F = e V B = 1,6·10⁻¹⁹ × 2·10⁷ × 10⁻³ = 3,2·10⁻¹⁵ N. r = m V/(e '
                                                                                                       'B) = 9,1·10⁻³¹ × 2·10⁷ / (1,6·10⁻¹⁹ × 10⁻³) ≈ 0,114 m = 11,4 cm.']},
                                                                                            {'h': 'Application 2',
                                                                                             'lines': ['Calculer la période et la fréquence du mouvement d’un proton dans B = 0,5 '
                                                                                                       'T (m_p = 1,67·10⁻²⁷ kg).',
                                                                                                       'Solution : T = 2π m/(e B) = 2π × 1,67·10⁻²⁷ / (1,6·10⁻¹⁹ × 0,5) ≈ '
                                                                                                       '1,31·10⁻⁷ s ; f = 1/T ≈ 7,6·10⁶ Hz. Ces valeurs ne dépendent pas de la '
                                                                                                       'vitesse.']},
                                                                                            {'h': 'Application 3',
                                                                                             'lines': ['Dans un spectrographe, des ions ⁶Li⁺ et ⁷Li⁺ sont accélérés sous U = 1 000 '
                                                                                                       'V puis déviés par B = 0,1 T. Calculer r₁ et r₂ et la distance A₁A₂ (m ≈ A '
                                                                                                       '× 1,67·10⁻²⁷ kg).',
                                                                                                       'Solution : r = (1/B) √(2 m U/e). ⁶Li⁺ : m = 1,0·10⁻²⁶ kg ⇒ r₁ = 10 × √(2 × '
                                                                                                       '1,0·10⁻²⁶ × 1 000 / 1,6·10⁻¹⁹) ≈ 10 × 0,0112 = 0,112 m. ⁷Li⁺ : m = '
                                                                                                       '1,17·10⁻²⁶ kg ⇒ r₂ ≈ 0,121 m. A₁A₂ = 2 (r₂ − r₁) ≈ 0,018 m = 1,8 cm.']}],
 'Physique – Chapitre III : Pendule élastique (oscillateur harmonique libre)': [{'h': 'Situation de départ',
                                                                                 'lines': ['Une masse accrochée à un ressort, écartée puis lâchée, monte et descend sans cesse. '
                                                                                           'Comment décrire ce mouvement et prévoir sa durée d’oscillation ?']},
                                                                                {'h': 'I. Mouvement rectiligne sinusoïdal (M.R.S)',
                                                                                 'lines': ['Trajectoire : un segment de droite ; abscisse x = X_m cos(ω t + φ).',
                                                                                           'X_m : amplitude (m, toujours positive) ; ω : pulsation (rad·s⁻¹) ; ω t + φ : phase ; φ '
                                                                                           ': phase à l’origine (dépend des conditions initiales).',
                                                                                           'Le mobile oscille entre −X_m et +X_m, autour de O (segment de longueur 2X_m).',
                                                                                           'Vitesse : v = dx/dt = −ω X_m sin(ω t + φ).',
                                                                                           'Accélération : a = dv/dt = −ω² X_m cos(ω t + φ) = −ω² x.',
                                                                                           'Équation différentielle : x’’ + ω² x = 0 ; sa solution est x = X_m cos(ω t + φ).']},
                                                                                {'h': 'Période, fréquence et relation indépendante du temps',
                                                                                 'lines': ['Oscillation : mouvement entre deux passages successifs, dans le même sens, par la même '
                                                                                           'position.',
                                                                                           'Période : T = 2π/ω (s) ; fréquence : N = 1/T (Hz).',
                                                                                           'R.I.T : v² = ω² (X_m² − x²).',
                                                                                           'Aux extrémités (x = ±X_m) : v = 0 ; au centre (x = 0) : v = ±ω X_m = ±V_max.'],
                                                                                 'fig': {'page': 90,
                                                                                         'rect': [0.425, 0.68, 0.874, 0.88],
                                                                                         'caption': 'Variations de x(t) et v(t) pour x = X_m cos ωt'}},
                                                                                {'h': 'II. Pendule élastique vertical',
                                                                                 'lines': ['Solide de masse m accroché à un ressort de raideur k, de longueur à vide l₀ ; axe x’x '
                                                                                           'vertical, origine à l’équilibre.',
                                                                                           'Équilibre : P⃗ + T⃗₀ = 0⃗ ⇒ m g = k Δl (condition d’équilibre).',
                                                                                           'Mouvement : à la date t l’allongement est Δl + x ; R.F.D sur x’x : m g − k(Δl + x) = m '
                                                                                           'a ⇒ −k x = m a.',
                                                                                           'Équation différentielle : x’’ + (k/m) x = 0 : mouvement rectiligne sinusoïdal.',
                                                                                           'Pulsation propre ω₀ = √(k/m) ; période propre T₀ = 2π √(m/k).'],
                                                                                 'fig': {'page': 91,
                                                                                         'rect': [0.5, 0.246, 0.87, 0.576],
                                                                                         'caption': 'Pendule vertical : à vide, à l’équilibre, en mouvement'}},
                                                                                {'h': 'Étude énergétique {solide + ressort + Terre}',
                                                                                 'lines': ['Ec = ½ m v² = ½ k (X_m² − x²).',
                                                                                           'Ep (élastique + pesanteur, référence à l’équilibre) = ½ k Δl² + ½ k x².',
                                                                                           'Em = Ec + Ep = ½ k X_m² + ½ k Δl² = constante : le système est conservatif.',
                                                                                           'Aux extrémités : Ec = 0, Ep maximale ; au centre : Ec maximale = ½ m V_max².',
                                                                                           'Méthode énergétique : dEm/dt = 0 ⇒ v (m a + k x) = 0 ⇒ a + (k/m) x = 0.']},
                                                                                {'h': 'III. Pendule élastique horizontal',
                                                                                 'lines': ['Forces : poids P⃗, réaction R⃗n, tension T⃗ du ressort (frottements négligés).',
                                                                                           'Projection sur x’x : −k x = m a ⇒ x’’ + (k/m) x = 0 ; même solution x = X_m cos(ω₀ t + '
                                                                                           'φ).',
                                                                                           'Énergie : Ec = ½ m v² ; Ep = ½ k x² ; Em = ½ k X_m² = ½ m V_max² = constante.',
                                                                                           'Ec et Ep s’échangent : quand l’une augmente, l’autre diminue ; elles varient avec la '
                                                                                           'période T₀/2.'],
                                                                                 'fig': {'page': 93,
                                                                                         'rect': [0.493, 0.417, 0.872, 0.578],
                                                                                         'caption': 'Pendule élastique horizontal'}},
                                                                                {'h': 'Diagrammes des énergies',
                                                                                 'lines': ['En fonction de x : Ep est une parabole, Ec une parabole renversée, Em une droite '
                                                                                           'horizontale. En fonction de t : Ec et Ep oscillent en opposition, Em reste constante.'],
                                                                                 'fig': {'page': 93,
                                                                                         'rect': [0.089, 0.108, 0.899, 0.337],
                                                                                         'caption': 'Énergies en fonction de x et en fonction de t'}},
                                                                                {'h': 'À retenir',
                                                                                 'lines': ['x’’ + (k/m) x = 0 ; x = X_m cos(ω₀ t + φ) ; ω₀ = √(k/m) ; T₀ = 2π √(m/k).',
                                                                                           'v² = ω₀² (X_m² − x²) ; V_max = ω₀ X_m.',
                                                                                           'Em = ½ k X_m² = ½ m V_max² (horizontal) : constante en l’absence de frottements.']},
                                                                                {'h': 'Application 1',
                                                                                 'lines': ['Un solide de 200 g est fixé à un ressort de raideur k = 20 N·m⁻¹. Calculer ω₀, T₀ et '
                                                                                           'N₀.',
                                                                                           'Solution : ω₀ = √(k/m) = √(20/0,2) = 10 rad·s⁻¹ ; T₀ = 2π/ω₀ ≈ 0,628 s ; N₀ = 1/T₀ ≈ '
                                                                                           '1,59 Hz.']},
                                                                                {'h': 'Application 2',
                                                                                 'lines': ['Ce pendule horizontal est écarté de 4 cm puis lâché sans vitesse à t = 0. Écrire x(t), '
                                                                                           'puis calculer V_max et Em.',
                                                                                           'Solution : à t = 0, x = X_m ⇒ cos φ = 1 ⇒ φ = 0 : x = 0,04 cos(10 t). V_max = ω₀ X_m = '
                                                                                           '10 × 0,04 = 0,4 m·s⁻¹. Em = ½ k X_m² = ½ × 20 × 0,04² = 0,016 J.']},
                                                                                {'h': 'Application 3',
                                                                                 'lines': ['Pour le même pendule, calculer la vitesse quand x = 2 cm, puis Ec et Ep à cet instant.',
                                                                                           'Solution : v² = ω₀² (X_m² − x²) = 100 × (0,0016 − 0,0004) = 0,12 ⇒ |v| ≈ 0,346 m·s⁻¹. '
                                                                                           'Ep = ½ × 20 × 0,02² = 0,004 J ; Ec = Em − Ep = 0,012 J.']}],
 'Physique – Chapitre IV : Force de Laplace': [{'h': 'Situation de départ', 'lines': ['Comment un moteur électrique transforme-t-il le courant en mouvement de rotation ?']},
                                               {'h': 'I. Mise en évidence : les rails de Laplace',
                                                'lines': ['Une tige conductrice posée sur deux rails reliés à un générateur est placée dans le champ d’un aimant en U.',
                                                          'Observation : quand le courant passe, la tige roule ; le sens du mouvement change si on inverse le courant ou le champ.',
                                                          'Interprétation : chaque électron du courant subit une force de Lorentz ; retenus par le métal, ils entraînent tout le '
                                                          'conducteur : c’est la force de Laplace.'],
                                                'fig': {'page': 104,
                                                        'rect': [0.164, 0.197, 0.744, 0.417],
                                                        'caption': 'Rails de Laplace : la tige parcourue par I se déplace dans B⃗'}},
                                               {'h': 'II. Expression de la force de Laplace',
                                                'lines': ['Les N électrons libres de vitesse V⃗ subissent chacun f⃗ = q V⃗ ∧ B⃗ ⇒ F⃗ = N q V⃗ ∧ B⃗.',
                                                          'On pose l⃗ : vecteur porté par le conducteur, de longueur l, dans le sens du courant ; V⃗ = −l⃗/Δt et q = −e.',
                                                          'F⃗ = (N e/Δt) l⃗ ∧ B⃗ avec N e/Δt = Q/Δt = I.',
                                                          'Force de Laplace : F⃗ = I l⃗ ∧ B⃗.'],
                                                'fig': {'page': 105,
                                                        'rect': [0.186, 0.337, 0.756, 0.588],
                                                        'caption': 'La force de Laplace est la résultante des forces de Lorentz sur les électrons'}},
                                               {'h': 'Caractéristiques de F⃗',
                                                'lines': ['Point d’application : milieu de la partie du conducteur placée dans le champ et parcourue par le courant.',
                                                          'Direction : perpendiculaire au plan formé par le conducteur et B⃗.',
                                                          'Sens : le trièdre (I l⃗, B⃗, F⃗) est direct. Règle des trois doigts de la main droite : pouce → I ; index → B⃗ ; majeur '
                                                          '→ F⃗ (ou bonhomme d’Ampère, ou main droite).',
                                                          'Intensité : F = I l B |sin(l⃗, B⃗)| (I en A, l en m, B en T, F en N).',
                                                          'F est maximale quand le conducteur est perpendiculaire à B⃗ ; nulle quand il est parallèle à B⃗.']},
                                               {'h': 'III. Application : le moteur électrique',
                                                'lines': ['Un cadre (rotor) mobile autour d’un axe est placé dans le champ magnétique radial des électro-aimants fixes (stator).',
                                                          'Les forces de Laplace sur les deux côtés du cadre forment un couple qui le fait tourner.',
                                                          'Le commutateur (balais + demi-cylindres) inverse le courant à chaque demi-tour : le couple garde le même sens et la '
                                                          'rotation continue.'],
                                                'fig': {'page': 107, 'rect': [0.275, 0.109, 0.657, 0.309], 'caption': 'Principe du moteur électrique à courant continu'}},
                                               {'h': 'À retenir',
                                                'lines': ['F⃗ = I l⃗ ∧ B⃗ ; F = I l B sin α.',
                                                          'Sens par la règle des trois doigts de la main droite (I, B⃗, F⃗).',
                                                          'Moteur : couple de forces de Laplace + commutateur.']},
                                               {'h': 'Application 1',
                                                'lines': ['Une tige de longueur l = 10 cm, parcourue par I = 5 A, est perpendiculaire à un champ B = 0,2 T. Calculer F.',
                                                          'Solution : F = I l B sin 90° = 5 × 0,1 × 0,2 × 1 = 0,1 N.']},
                                               {'h': 'Application 2',
                                                'lines': ['La même tige fait maintenant un angle de 30° avec B⃗. Calculer F. Pour quel angle la force est-elle nulle ?',
                                                          'Solution : F = 5 × 0,1 × 0,2 × sin 30° = 0,05 N. F = 0 quand sin α = 0, c’est-à-dire quand la tige est parallèle à '
                                                          'B⃗.']},
                                               {'h': 'Application 3',
                                                'lines': ['Une tige de masse m = 20 g et de longueur 10 cm glisse sans frottement sur des rails horizontaux, dans B = 0,4 T '
                                                          'vertical, avec I = 2 A. Calculer son accélération et sa vitesse après 0,5 s (départ du repos).',
                                                          'Solution : F = I l B = 2 × 0,1 × 0,4 = 0,08 N ; R.F.D : a = F/m = 0,08/0,02 = 4 m·s⁻² ; v = a t = 4 × 0,5 = 2 m·s⁻¹.']}],
 'Physique – Chapitre V : Induction électromagnétique': [{'h': 'Situation de départ',
                                                          'lines': ['Une dynamo de vélo allume la lampe dès que la roue tourne, sans pile. D’où vient ce courant ?']},
                                                         {'h': 'I. Vecteur surface et flux magnétique',
                                                          'lines': ['À une surface plane S on associe le vecteur S⃗ = S n⃗ (n⃗ : vecteur unitaire normal).',
                                                                    'Sens de n⃗ : on oriente le contour ; règle de la main droite : doigts courbés dans le sens positif du '
                                                                    'contour, le pouce indique n⃗.',
                                                                    'Flux d’un champ uniforme B⃗ à travers S : Φ = B⃗ · S⃗ = B S cos(B⃗, n⃗), en weber (Wb).',
                                                                    'Si B⃗ ⊥ à la surface (B⃗ // n⃗) : Φ = ± B S ; si B⃗ parallèle à la surface : Φ = 0.',
                                                                    'Bobine de N spires : Φ = N B S cos(B⃗, n⃗).'],
                                                          'fig': {'page': 117,
                                                                  'rect': [0.621, 0.725, 0.901, 0.884],
                                                                  'caption': 'Flux de B⃗ à travers une surface orientée par n⃗'}},
                                                         {'h': 'II. Mise en évidence de l’induction',
                                                          'lines': ['Expérience 1 : en approchant un aimant d’une bobine reliée à un galvanomètre, un courant apparaît pendant le '
                                                                    'mouvement ; il change de sens quand on éloigne l’aimant ; il s’annule quand l’aimant s’arrête.',
                                                                    'Expérience 2 : une boucle placée dans un aimant en U est agrandie puis comprimée : un courant apparaît, de '
                                                                    'sens opposé dans les deux cas.',
                                                                    'Expérience 3 : un aimant tournant près d’une bobine produit une tension sinusoïdale (courant alternatif).',
                                                                    'Conclusion : un courant induit apparaît dans un circuit chaque fois que le flux magnétique qui le traverse '
                                                                    'varie. L’aimant est l’inducteur, le circuit est l’induit.',
                                                                    'Circuit ouvert : il apparaît seulement une tension à ses bornes.'],
                                                          'fig': {'page': 118,
                                                                  'rect': [0.425, 0.366, 0.874, 0.526],
                                                                  'caption': 'Aimant approché d’une bobine reliée à un ampèremètre'}},
                                                         {'h': 'III. Loi de Lenz',
                                                          'lines': ['Le courant induit circule dans un sens tel qu’il s’oppose, par ses effets, à la cause qui lui donne '
                                                                    'naissance.',
                                                                    'Si le flux inducteur augmente, le champ induit B⃗ᵢ est opposé à B⃗ ; s’il diminue, B⃗ᵢ est dans le sens de '
                                                                    'B⃗.']},
                                                         {'h': 'IV. Force électromotrice induite (loi de Faraday)',
                                                          'lines': ['f.é.m. induite moyenne : e_m = − ΔΦ/Δt (V, Wb, s).',
                                                                    'Elle est d’autant plus grande que l’aimant est puissant et que la variation est rapide.',
                                                                    'f.é.m. induite instantanée : e = − dΦ/dt.',
                                                                    'Circuit fermé de résistance totale r : i = e/r (i > 0 ⇔ e > 0 : courant dans le sens positif).',
                                                                    'Quantité d’électricité induite : Q = |ΔΦ| / r.']},
                                                         {'h': 'V. Application : l’alternateur',
                                                          'lines': ['Une bobine de N spires tourne à vitesse angulaire ω constante dans un champ uniforme B⃗ : θ = ω t + φ.',
                                                                    'Flux : Φ = N B S cos(ω t + φ).',
                                                                    'f.é.m. : e = − dΦ/dt = N B S ω sin(ω t + φ) = E_m sin(ω t + φ) avec E_m = N B S ω.',
                                                                    'La f.é.m. est alternative sinusoïdale, de même fréquence que la rotation ; un voltmètre indique la valeur '
                                                                    'efficace E = E_m/√2.'],
                                                          'fig': {'page': 122,
                                                                  'rect': [0.374, 0.106, 0.874, 0.265],
                                                                  'caption': 'Spire tournant dans un champ magnétique uniforme'}},
                                                         {'h': 'À retenir',
                                                          'lines': ['Φ = N B S cos θ ; e = − dΦ/dt ; i = e/r ; Q = |ΔΦ|/r.',
                                                                    'Loi de Lenz : le courant induit s’oppose à la cause qui le produit.',
                                                                    'Alternateur : e = N B S ω sin(ω t + φ).']},
                                                         {'h': 'Application 1',
                                                          'lines': ['Une bobine de 100 spires de surface 20 cm² est perpendiculaire à un champ qui passe de 0,1 T à 0,5 T en 0,2 '
                                                                    's. Calculer ΔΦ et e_m.',
                                                                    'Solution : Φ₁ = 100 × 0,1 × 20·10⁻⁴ = 0,02 Wb ; Φ₂ = 0,1 Wb ; ΔΦ = 0,08 Wb ; e_m = −ΔΦ/Δt = −0,08/0,2 = −0,4 '
                                                                    'V.']},
                                                         {'h': 'Application 2',
                                                          'lines': ['Cette bobine est fermée sur une résistance totale r = 8 Ω. Calculer le courant moyen et la quantité '
                                                                    'd’électricité induite.',
                                                                    'Solution : |i| = |e_m|/r = 0,4/8 = 0,05 A ; Q = |ΔΦ|/r = 0,08/8 = 0,01 C (ou Q = |i| Δt = 0,05 × 0,2 = 0,01 '
                                                                    'C).']},
                                                         {'h': 'Application 3',
                                                          'lines': ['Un alternateur : N = 200 spires, S = 50 cm², B = 0,1 T, tourne à 50 tours par seconde. Calculer E_m et la '
                                                                    'tension efficace E.',
                                                                    'Solution : ω = 2π × 50 ≈ 314 rad·s⁻¹ ; E_m = N B S ω = 200 × 0,1 × 5·10⁻³ × 314 ≈ 31,4 V ; E = E_m/√2 ≈ 22,2 '
                                                                    'V.']}],
 'Physique – Chapitre VI : Propagation d’un mouvement vibratoire (milieu unidimensionnel)': [{'h': 'Situation de départ',
                                                                                              'lines': ['Une pierre tombe dans une eau calme : une ride circulaire s’élargit, mais '
                                                                                                        'un bouchon posé sur l’eau ne fait que monter et descendre. Qu’est-ce qui '
                                                                                                        'se déplace vraiment ?']},
                                                                                             {'h': 'I. Phénomènes périodiques',
                                                                                              'lines': ['Un phénomène est périodique s’il se reproduit identique à lui-même à '
                                                                                                        'intervalles de temps (ou d’espace) égaux.',
                                                                                                        'Période T (s) : durée d’un cycle ; fréquence N = 1/T (Hz ; 1 kHz = 10³ Hz '
                                                                                                        '; 1 MHz = 10⁶ Hz).',
                                                                                                        'Phénomène sinusoïdal : f(t) = a cos(ω t + φ) ; tout phénomène sinusoïdal '
                                                                                                        'est périodique, la réciproque est fausse.',
                                                                                                        'Mouvement vibratoire : mouvement sinusoïdal rapide (grande fréquence).',
                                                                                                        'Moyens d’étude : enregistrement graphique, oscilloscope, stroboscopie.']},
                                                                                             {'h': 'II. La stroboscopie',
                                                                                              'lines': ['Le stroboscope émet des éclairs brefs de fréquence N’ réglable ; il donne '
                                                                                                        'une image ralentie d’un phénomène rapide (fréquence N).',
                                                                                                        'Persistance rétinienne (≈ 1/15 à 1/20 s) : sans stroboscope, un disque '
                                                                                                        'qui tourne vite montre une traînée grise.',
                                                                                                        'Immobilité apparente : N = k N’ (k entier) : le disque fait k tours entre '
                                                                                                        'deux éclairs.',
                                                                                                        'k repères immobiles : N’ = k N.',
                                                                                                        'Mouvement ralenti dans le sens direct : N légèrement > N’ ; fréquence '
                                                                                                        'apparente n = N − N’.',
                                                                                                        'Mouvement ralenti dans le sens inverse : N légèrement < N’ ; n = N’ − N.'],
                                                                                              'fig': {'page': 135,
                                                                                                      'rect': [0.15, 0.05, 0.85, 0.27],
                                                                                                      'caption': 'Stroboscope mécanique éclairant un disque marqué d’une tache'}},
                                                                                             {'h': 'III. Ébranlement et onde',
                                                                                              'lines': ['Milieu élastique : il reprend sa forme après une déformation (corde, '
                                                                                                        'ressort, eau).',
                                                                                                        'Ébranlement (signal) : déformation brève d’un point du milieu (la source) '
                                                                                                        'qui se propage de proche en proche.',
                                                                                                        'Onde transversale : la vibration est perpendiculaire à la direction de '
                                                                                                        'propagation (corde, surface de l’eau).',
                                                                                                        'Onde longitudinale : la vibration est dans la direction de propagation '
                                                                                                        '(compression d’un ressort, son).',
                                                                                                        'La propagation transporte de l’énergie, sans transport de matière.'],
                                                                                              'fig': {'page': 139,
                                                                                                      'rect': [0.43, 0.325, 0.838, 0.485],
                                                                                                      'caption': 'Propagation d’un ébranlement transversal le long d’une corde'}},
                                                                                             {'h': 'Célérité, longueur d’onde et déphasage',
                                                                                              'lines': ['Dans un milieu homogène, la célérité V est constante. Corde tendue : V = '
                                                                                                        '√(F/μ) (F tension en N ; μ = m/l masse linéique en kg·m⁻¹).',
                                                                                                        'Longueur d’onde : distance parcourue pendant une période : λ = V T = V/N.',
                                                                                                        'Déphasage Δφ = φ₂ − φ₁ : en phase si Δφ = 2kπ ; en opposition si Δφ = (2k '
                                                                                                        '+ 1)π ; en quadrature si Δφ = (2k + 1)π/2.']},
                                                                                             {'h': 'IV. Onde progressive sur une corde',
                                                                                              'lines': ['Dispositif : lame vibrante (source S), corde, récipient d’eau pour '
                                                                                                        'absorber l’énergie (pas de réflexion).',
                                                                                                        'À l’œil nu : une bande floue ; au stroboscope (N’ = N) : une sinusoïde '
                                                                                                        'immobile.',
                                                                                                        'Source : y_S = a cos(ω t + φ_S). Un point M à la distance x reproduit ce '
                                                                                                        'mouvement avec le retard θ = x/V.',
                                                                                                        'Équation de l’onde : y_M(x, t) = a cos(ω t − 2π x/λ + φ_S), valable pour '
                                                                                                        't ≥ x/V (avant : y = 0).',
                                                                                                        'Double périodicité : période T dans le temps, période λ dans l’espace.'],
                                                                                              'fig': {'page': 142,
                                                                                                      'rect': [0.171, 0.082, 0.872, 0.241],
                                                                                                      'caption': 'Corde reliée à une lame vibrante : onde progressive '
                                                                                                                 'sinusoïdale'}},
                                                                                             {'h': 'Déphasage entre deux points M₁ et M₂',
                                                                                              'lines': ['Δφ = 2π (x₂ − x₁)/λ.',
                                                                                                        'En phase si x₂ − x₁ = k λ ; en opposition de phase si x₂ − x₁ = (2k + 1) '
                                                                                                        'λ/2 ; en quadrature si x₂ − x₁ = (2k + 1) λ/4.']},
                                                                                             {'h': 'À retenir',
                                                                                              'lines': ['λ = V T = V/N ; V = √(F/μ).',
                                                                                                        'y_M = a cos(ω t − 2π x/λ + φ_S) ; Δφ = 2π d/λ.',
                                                                                                        'Stroboscope : immobilité si N = k N’ ; ralenti apparent n = |N − N’|.']},
                                                                                             {'h': 'Application 1',
                                                                                              'lines': ['Une corde de masse linéique μ = 10 g·m⁻¹ est tendue par F = 4 N et vibre '
                                                                                                        'à N = 50 Hz. Calculer V et λ.',
                                                                                                        'Solution : V = √(F/μ) = √(4/0,01) = 20 m·s⁻¹ ; λ = V/N = 20/50 = 0,4 m.']},
                                                                                             {'h': 'Application 2',
                                                                                              'lines': ['Sur cette corde, comment vibrent les points situés à 0,8 m, 0,6 m et 0,5 '
                                                                                                        'm de la source par rapport à S ?',
                                                                                                        'Solution : 0,8 m = 2λ ⇒ en phase ; 0,6 m = 1,5 λ = 3λ/2 ⇒ en opposition '
                                                                                                        'de phase ; 0,5 m = 1,25 λ = 5λ/4 ⇒ en quadrature.']},
                                                                                             {'h': 'Application 3',
                                                                                              'lines': ['Un disque tourne à N = 50 tr·s⁻¹. Qu’observe-t-on avec un stroboscope '
                                                                                                        'réglé sur N’ = 25 Hz, 100 Hz puis 49 Hz ?',
                                                                                                        'Solution : N’ = 25 Hz : N = 2N’ ⇒ disque apparemment immobile (une '
                                                                                                        'tache). N’ = 100 Hz = 2N ⇒ deux taches immobiles opposées. N’ = 49 Hz : N '
                                                                                                        '> N’ ⇒ ralenti dans le sens direct, n = 1 tr·s⁻¹.']}],
 'Physique – Chapitre VII : Interférences mécaniques à la surface d’un liquide': [{'h': 'Situation de départ',
                                                                                   'lines': ['Deux pointes frappent l’eau en même temps : certains points de la surface restent '
                                                                                             'immobiles alors que d’autres vibrent très fort. Comment est-ce possible ?']},
                                                                                  {'h': 'I. Onde à la surface de l’eau',
                                                                                   'lines': ['Une pointe liée à un vibreur frappe périodiquement la surface en S : il naît des '
                                                                                             'ondes circulaires transversales (crêtes et creux).',
                                                                                             'Source : y_S = a cos(ω t + φ_S) ; point M à la distance d : y_M = a cos(ω t − 2π d/λ '
                                                                                             '+ φ_S).'],
                                                                                   'fig': {'page': 152,
                                                                                           'rect': [0.104, 0.116, 0.865, 0.368],
                                                                                           'caption': 'Ondes circulaires créées par une pointe vibrante en S'}},
                                                                                  {'h': 'II. Expérience d’interférences',
                                                                                   'lines': ['Une fourche à deux pointes fixée au vibreur frappe l’eau en S₁ et S₂ : deux sources '
                                                                                             'cohérentes (même fréquence, en phase).',
                                                                                             'Au stroboscope : deux systèmes d’ondes circulaires qui se superposent.',
                                                                                             'En lumière ordinaire : des lignes en forme d’hyperboles, les franges '
                                                                                             'd’interférence.'],
                                                                                   'fig': {'page': 153,
                                                                                           'rect': [0.461, 0.615, 0.792, 0.836],
                                                                                           'caption': 'Point M à d₁ de S₁ et d₂ de S₂ dans le champ d’interférences'}},
                                                                                  {'h': 'III. Étude théorique',
                                                                                   'lines': ['y_M1 = a cos(ω t − 2π d₁/λ + φ_S) ; y_M2 = a cos(ω t − 2π d₂/λ + φ_S).',
                                                                                             'y_M = y_M1 + y_M2 = 2a cos(π (d₂ − d₁)/λ) · cos(ω t − π (d₁ + d₂)/λ + φ_S).',
                                                                                             'Différence de marche : δ = d₂ − d₁ ; amplitude en M : A = 2a |cos(π δ/λ)|.']},
                                                                                  {'h': 'IV. Points particuliers',
                                                                                   'lines': ['Amplitude maximale (2a) : ondes en phase ⇒ δ = d₂ − d₁ = k λ (k entier, ordre de la '
                                                                                             'frange).',
                                                                                             'k = 0 : médiatrice de [S₁S₂] ; k ≠ 0 : hyperboles de foyers S₁ et S₂.',
                                                                                             'Amplitude nulle (points immobiles) : ondes en opposition ⇒ δ = (2k + 1) λ/2 : autre '
                                                                                             'famille d’hyperboles.',
                                                                                             'Les franges d’amplitude maximale et nulle alternent ; sur le segment S₁S₂ elles sont '
                                                                                             'distantes de λ/2.',
                                                                                             'Le nombre de franges est limité : −S₁S₂ ≤ d₂ − d₁ ≤ S₁S₂.']},
                                                                                  {'h': 'À retenir',
                                                                                   'lines': ['Deux sources cohérentes ⇒ interférences ; δ = d₂ − d₁.',
                                                                                             'Maximum : δ = k λ ; immobile : δ = (2k + 1) λ/2.',
                                                                                             'Les franges sont des hyperboles de foyers S₁ et S₂.']},
                                                                                  {'h': 'Application 1',
                                                                                   'lines': ['Deux pointes vibrent à N = 20 Hz ; la célérité des ondes est V = 0,4 m·s⁻¹. Calculer '
                                                                                             'λ. Un point M est à d₁ = 5 cm et d₂ = 9 cm. Comment vibre-t-il ?',
                                                                                             'Solution : λ = V/N = 0,02 m = 2 cm. δ = 9 − 5 = 4 cm = 2λ ⇒ amplitude maximale '
                                                                                             '(frange d’ordre 2).']},
                                                                                  {'h': 'Application 2',
                                                                                   'lines': ['Même expérience : un point P est à d₁ = 6 cm et d₂ = 9 cm. Comment vibre-t-il ?',
                                                                                             'Solution : δ = 3 cm = 1,5 λ = (2 × 1 + 1) λ/2 ⇒ P est immobile (amplitude nulle).']},
                                                                                  {'h': 'Application 3',
                                                                                   'lines': ['S₁S₂ = 5 cm et λ = 2 cm. Combien de franges d’amplitude maximale coupent le segment '
                                                                                             'S₁S₂ ?',
                                                                                             'Solution : −5 < k λ < 5 ⇒ −2,5 < k < 2,5 ⇒ k ∈ {−2, −1, 0, 1, 2} : 5 franges (la '
                                                                                             'médiatrice et 4 hyperboles).']}],
 'Physique – Chapitre VIII : Interférences lumineuses (fentes de Young)': [{'h': 'Situation de départ',
                                                                            'lines': ['Peut-on obtenir de l’obscurité en ajoutant de la lumière à de la lumière ? L’expérience de '
                                                                                      'Young répond oui.']},
                                                                           {'h': 'I. Généralités sur la lumière',
                                                                            'lines': ['Un prisme décompose la lumière blanche en radiations colorées, du violet (le plus dévié) au '
                                                                                      'rouge : la lumière blanche est polychromatique.',
                                                                                      'Diffraction : un trou fin éclairé donne sur l’écran une tache brillante entourée d’anneaux '
                                                                                      'sombres et brillants : la lumière a un comportement ondulatoire.',
                                                                                      'La lumière est formée de photons ; chaque radiation est caractérisée par sa longueur d’onde '
                                                                                      'λ dans le vide.',
                                                                                      'Ultraviolet : λ < 0,4 μm ; visible : 0,4 μm ≤ λ ≤ 0,8 μm ; infrarouge : λ > 0,8 μm.',
                                                                                      'Célérité dans le vide : c = 3·10⁸ m·s⁻¹ ; dans un milieu d’indice n : V = c/n.',
                                                                                      'Fréquence : ν = c/λ ; énergie d’un photon : E = h ν (h = 6,62·10⁻³⁴ J·s).'],
                                                                            'fig': {'page': 164,
                                                                                    'rect': [0.181, 0.499, 0.891, 0.708],
                                                                                    'caption': 'Diffraction de la lumière par un trou fin'}},
                                                                           {'h': 'II. Dispositif de Young',
                                                                            'lines': ['Une fente source F éclaire deux fentes fines F₁ et F₂ (distance a) ; un écran est placé à '
                                                                                      'la distance D.',
                                                                                      'Dans la zone commune aux deux faisceaux diffractés, on observe des franges alternativement '
                                                                                      'brillantes et sombres : franges d’interférence.'],
                                                                            'fig': {'page': 165,
                                                                                    'rect': [0.1, 0.67, 0.88, 0.915],
                                                                                    'caption': 'Fentes de Young : zone d’interférence sur l’écran'}},
                                                                           {'h': 'III. Différence de marche',
                                                                            'lines': ['M point de l’écran d’abscisse x (origine O au centre) ; d₁ = F₁M, d₂ = F₂M.',
                                                                                      'd₂² − d₁² = 2 a x et d₁ + d₂ ≈ 2D (car a et x ≪ D).',
                                                                                      'Différence de marche : δ = d₂ − d₁ = a x / D.'],
                                                                            'fig': {'page': 166,
                                                                                    'rect': [0.42, 0.369, 0.79, 0.559],
                                                                                    'caption': 'Chemins d₁ et d₂ des rayons issus de F₁ et F₂'}},
                                                                           {'h': 'IV. Franges et interfrange',
                                                                            'lines': ['Frange brillante : δ = k λ ⇒ x = k λ D/a (k entier ; k = 0 : frange centrale brillante).',
                                                                                      'Frange sombre : δ = (2k + 1) λ/2 ⇒ x = (2k + 1) λ D/(2a).',
                                                                                      'Interfrange (distance entre deux franges consécutives de même nature) : i = λ D / a.',
                                                                                      'Ordre d’interférence p = δ/λ = x/i : entier pour une frange brillante, demi-entier pour une '
                                                                                      'frange sombre.']},
                                                                           {'h': 'V. Deux radiations monochromatiques',
                                                                            'lines': ['Deux systèmes de franges décalés ; la frange centrale est commune.',
                                                                                      'Coïncidence des franges brillantes : k₁ λ₁ = k₂ λ₂ ⇒ k₁/k₂ = λ₂/λ₁ (première coïncidence : '
                                                                                      'plus petites valeurs de k₁ et k₂).',
                                                                                      'Coïncidence des franges sombres : (2k₁ + 1) λ₁ = (2k₂ + 1) λ₂.'],
                                                                            'fig': {'page': 168,
                                                                                    'rect': [0.493, 0.405, 0.853, 0.745],
                                                                                    'caption': 'Franges d’une radiation rouge et d’une radiation verte'}},
                                                                           {'h': 'VI. Lumière blanche',
                                                                            'lines': ['On observe une frange centrale blanche entourée de quelques franges irisées, puis un blanc '
                                                                                      'd’ordre supérieur.',
                                                                                      'Chaque radiation donne son propre système de franges (i dépend de λ) ; au centre, δ = 0 '
                                                                                      'pour toutes.',
                                                                                      'En un point x, les radiations donnant une frange brillante vérifient λ = a x/(k D) avec 0,4 '
                                                                                      'μm ≤ λ ≤ 0,8 μm.']},
                                                                           {'h': 'À retenir',
                                                                            'lines': ['δ = a x/D ; brillante : x = k λD/a ; sombre : x = (k + ½) λD/a.',
                                                                                      'i = λ D/a ; p = δ/λ = x/i.',
                                                                                      'Coïncidence : k₁ λ₁ = k₂ λ₂.']},
                                                                           {'h': 'Application 1',
                                                                            'lines': ['Fentes de Young : a = 1 mm, D = 2 m, λ = 0,6 μm. Calculer l’interfrange et la position de '
                                                                                      'la 3ᵉ frange brillante.',
                                                                                      'Solution : i = λ D/a = 0,6·10⁻⁶ × 2 / 10⁻³ = 1,2·10⁻³ m = 1,2 mm ; x₃ = 3 i = 3,6 mm.']},
                                                                           {'h': 'Application 2',
                                                                            'lines': ['Avec le même dispositif, quelle est la nature du point d’abscisse x = 3 mm ?',
                                                                                      'Solution : p = x/i = 3/1,2 = 2,5 : demi-entier ⇒ frange sombre (entre les franges '
                                                                                      'brillantes d’ordre 2 et 3).']},
                                                                           {'h': 'Application 3',
                                                                            'lines': ['On éclaire avec λ₁ = 0,6 μm et λ₂ = 0,45 μm. À quelle distance du centre les franges '
                                                                                      'brillantes coïncident-elles pour la première fois ?',
                                                                                      'Solution : k₁/k₂ = λ₂/λ₁ = 0,45/0,6 = 3/4 ⇒ k₁ = 3, k₂ = 4. x = 3 λ₁ D/a = 3 × 1,2 mm = 3,6 '
                                                                                      'mm.']}],
 'Physique – Chapitre IX : Niveaux d’énergie de l’atome d’hydrogène': [{'h': 'Situation de départ',
                                                                        'lines': ['Pourquoi une lampe à hydrogène n’émet-elle que quelques couleurs bien précises, et non toutes '
                                                                                  'les couleurs comme le Soleil ?']},
                                                                       {'h': 'I. Structure de l’atome',
                                                                        'lines': ['Noyau formé de nucléons : Z protons (charge +e, m_p ≈ 1,007276 u) et N neutrons (charge nulle, '
                                                                                  'm_n ≈ 1,008665 u) ; A = Z + N.',
                                                                                  'Notation : ᴬ_Z X ; unité de masse atomique : 1 u = 1,66·10⁻²⁷ kg.',
                                                                                  'Électrons : Z électrons (charge −e, m_e = 5,5·10⁻⁴ u) répartis en couches K, L, M, … ; la '
                                                                                  'couche n contient au plus 2n² électrons.',
                                                                                  'Isotopes : même Z, A différent (¹H, ²H, ³H ; ¹²C, ¹³C, ¹⁴C).']},
                                                                       {'h': 'II. Énergie de l’atome d’hydrogène',
                                                                        'lines': ['Énergie de l’atome : E = Ec + Ep ; par convention E = 0 pour l’atome ionisé (électron à '
                                                                                  'l’infini, au repos) ⇒ E < 0.',
                                                                                  'L’énergie est quantifiée : Eₙ = −13,6/n² (eV), n = 1, 2, 3, … (nombre quantique principal) ; 1 '
                                                                                  'eV = 1,6·10⁻¹⁹ J.',
                                                                                  'n = 1 : état fondamental (−13,6 eV) ; n > 1 : états excités ; n → ∞ : état ionisé (E = 0).',
                                                                                  'E₂ = −3,4 eV ; E₃ = −1,51 eV ; E₄ = −0,85 eV ; E₅ = −0,54 eV.'],
                                                                        'fig': {'page': 181,
                                                                                'rect': [0.176, 0.224, 0.727, 0.477],
                                                                                'caption': 'Diagramme des niveaux d’énergie de l’atome d’hydrogène'}},
                                                                       {'h': 'III. Transitions électroniques',
                                                                        'lines': ['Excitation : passage d’un niveau bas à un niveau haut par absorption d’un photon.',
                                                                                  'Désexcitation : retour vers un niveau plus bas avec émission d’un photon.',
                                                                                  'Ionisation : passage d’un niveau vers l’infini (l’électron quitte l’atome) ; depuis le '
                                                                                  'fondamental il faut 13,6 eV.',
                                                                                  'Énergie du photon : h ν = |E_p − E_n| = 13,6 |1/n² − 1/p²| (eV).',
                                                                                  'Longueur d’onde : 1/λ = R_H |1/p² − 1/n²| avec R_H = 1,09·10⁷ m⁻¹ (constante de Rydberg).',
                                                                                  'L’atome n’absorbe que les photons d’énergie exactement égale à une différence entre deux '
                                                                                  'niveaux (sauf l’ionisation : l’excès devient énergie cinétique de l’électron).']},
                                                                       {'h': 'IV. Spectre d’émission',
                                                                        'lines': ['Spectre discontinu : quelques raies de longueurs d’onde bien déterminées.',
                                                                                  'Série de Lyman : retour au niveau p = 1 (ultraviolet) : 1/λ = R_H (1 − 1/n²).',
                                                                                  'Série de Balmer : retour au niveau p = 2 (raies visibles) : 1/λ = R_H (1/4 − 1/n²).',
                                                                                  'Séries de Paschen (p = 3), Brackett (p = 4), Pfund (p = 5) : infrarouge.'],
                                                                        'fig': {'page': 183,
                                                                                'rect': [0.171, 0.316, 0.882, 0.656],
                                                                                'caption': 'Transitions d’émission : séries de Lyman, Balmer, Paschen…'}},
                                                                       {'h': 'À retenir',
                                                                        'lines': ['Eₙ = −13,6/n² eV ; énergie d’ionisation 13,6 eV.',
                                                                                  'h ν = E_n − E_p ; λ = h c / ΔE ; 1/λ = R_H (1/p² − 1/n²).',
                                                                                  'Lyman → n = 1 ; Balmer → n = 2 (visible).']},
                                                                       {'h': 'Application 1',
                                                                        'lines': ['Calculer l’énergie et la longueur d’onde du photon émis lors de la transition n = 3 → n = 2 (h '
                                                                                  '= 6,62·10⁻³⁴ J·s ; c = 3·10⁸ m·s⁻¹).',
                                                                                  'Solution : ΔE = E₃ − E₂ = −1,51 + 3,4 = 1,89 eV = 3,02·10⁻¹⁹ J ; λ = h c/ΔE = 6,62·10⁻³⁴ × '
                                                                                  '3·10⁸ / 3,02·10⁻¹⁹ ≈ 6,57·10⁻⁷ m = 657 nm (rouge, série de Balmer).']},
                                                                       {'h': 'Application 2',
                                                                        'lines': ['Un atome à l’état fondamental reçoit un photon de 10,2 eV, puis un photon de 11 eV. Sont-ils '
                                                                                  'absorbés ?',
                                                                                  'Solution : E₁ + 10,2 = −3,4 eV = E₂ ⇒ absorbé (passage au niveau 2). E₁ + 11 = −2,6 eV ne '
                                                                                  'correspond à aucun niveau ⇒ non absorbé.']},
                                                                       {'h': 'Application 3',
                                                                        'lines': ['Un atome à l’état fondamental reçoit un photon de 15 eV. Que se passe-t-il ? Calculer l’énergie '
                                                                                  'cinétique de l’électron libéré.',
                                                                                  'Solution : 15 eV > 13,6 eV ⇒ l’atome est ionisé ; Ec = 15 − 13,6 = 1,4 eV = 2,24·10⁻¹⁹ J.']}],
 'Physique – Chapitre X : Effet photoélectrique': [{'h': 'Situation de départ',
                                                    'lines': ['Une porte automatique s’ouvre quand on coupe un faisceau lumineux, et un panneau solaire produit du courant au '
                                                              'soleil. Comment la lumière peut-elle arracher des électrons ?']},
                                                   {'h': 'I. Mise en évidence (expérience de Hertz)',
                                                    'lines': ['Une lame de zinc posée sur un électroscope est éclairée par une lampe riche en ultraviolet.',
                                                              'Électroscope chargé négativement : il se décharge ; chargé positivement : il ne se décharge pas.',
                                                              'Avec une plaque de verre (qui arrête l’ultraviolet) : plus de décharge.',
                                                              'Conclusion : le zinc éclairé par une lumière convenable émet des électrons.',
                                                              'Définition : l’effet photoélectrique est l’émission d’électrons par un métal exposé à un rayonnement '
                                                              'électromagnétique convenable.'],
                                                    'fig': {'page': 191,
                                                            'rect': [0.606, 0.224, 0.886, 0.434],
                                                            'caption': 'Expérience de Hertz : lame de zinc sur un électroscope'}},
                                                   {'h': 'II. Cellule photoélectrique',
                                                    'lines': ['Ampoule vide contenant une cathode C (métal photosensible) et une anode A.',
                                                              'U_AC > 0 : les électrons émis sont accélérés vers l’anode ⇒ courant I.',
                                                              'U_AC < 0 : les électrons sont freinés ; seuls les plus rapides atteignent l’anode.'],
                                                    'fig': {'page': 192, 'rect': [0.493, 0.475, 0.884, 0.656], 'caption': 'Montage d’étude d’une cellule photoélectrique'}},
                                                   {'h': '1. Seuil photoélectrique',
                                                    'lines': ['L’émission n’a lieu que si ν ≥ ν₀ (ou λ ≤ λ₀) : ν₀ fréquence seuil, λ₀ longueur d’onde seuil, caractéristiques du '
                                                              'métal.',
                                                              'Exemples de λ₀ : césium 650 nm ; potassium 540 nm ; sodium 520 nm ; zinc 370 nm (ultraviolet).',
                                                              'Énergie d’extraction (travail de sortie) : W₀ = h ν₀ = h c/λ₀.',
                                                              '1ʳᵉ loi : l’émission ne se produit que si ν > ν₀ ; elle est instantanée.']},
                                                   {'h': '2. Caractéristique I = f(U_AC)',
                                                    'lines': ['Quand U_AC augmente, I augmente jusqu’à l’intensité de saturation I_s (tous les électrons émis arrivent à l’anode).',
                                                              'Pour U_AC = 0, I ≠ 0 ; le courant s’annule pour U_AC = −U₀ : U₀ est le potentiel d’arrêt.',
                                                              'Théorème de l’énergie cinétique : ½ m V_max² = e U₀.'],
                                                    'fig': {'page': 194,
                                                            'rect': [0.541, 0.181, 0.882, 0.321],
                                                            'caption': 'Caractéristique I = f(U_AC) : saturation I_s et potentiel d’arrêt U₀'}},
                                                   {'h': '3. Influence de la puissance et de la fréquence',
                                                    'lines': ['2ᵉ loi : I_s est proportionnelle à la puissance P du faisceau ; U₀ n’en dépend pas.',
                                                              '3ᵉ loi : l’énergie cinétique maximale des électrons ne dépend que de ν et croît de façon affine avec ν (U₀ = f(ν) '
                                                              'est une droite).'],
                                                    'fig': {'page': 195, 'rect': [0.51, 0.67, 0.879, 0.831], 'caption': 'Potentiel d’arrêt U₀ en fonction de la fréquence ν'}},
                                                   {'h': 'III. Interprétation d’Einstein (1905)',
                                                    'lines': ['La théorie ondulatoire ne peut pas expliquer l’existence d’une fréquence seuil.',
                                                              'La lumière est formée de photons d’énergie E = h ν (h = 6,62·10⁻³⁴ J·s).',
                                                              'Un photon cède toute son énergie à un seul électron : h ν = W₀ + Ec_max.',
                                                              'Donc Ec_max = h (ν − ν₀) = e U₀ ⇒ U₀ = (h/e)(ν − ν₀).',
                                                              'I_s = n’ e/Δt est proportionnelle au nombre de photons reçus, donc à P (rendement quantique r = n’/n).']},
                                                   {'h': 'IV. Applications',
                                                    'lines': ['Cellules photoélectriques : portes automatiques, escaliers roulants, alarmes incendie.',
                                                              'Photomultiplicateur : détection des photons un par un.',
                                                              'Cellules photovoltaïques (photopiles) : production directe d’électricité (satellites, panneaux solaires).']},
                                                   {'h': 'À retenir',
                                                    'lines': ['Effet seulement si ν ≥ ν₀ ; W₀ = h ν₀ = h c/λ₀.',
                                                              'h ν = W₀ + ½ m V_max² ; ½ m V_max² = e U₀.',
                                                              'I_s ∝ puissance lumineuse ; U₀ dépend seulement de ν.']},
                                                   {'h': 'Application 1',
                                                    'lines': ['Le seuil du césium est λ₀ = 650 nm. Calculer ν₀ et W₀ en J et en eV.',
                                                              'Solution : ν₀ = c/λ₀ = 3·10⁸ / 650·10⁻⁹ ≈ 4,6·10¹⁴ Hz ; W₀ = h ν₀ = 6,62·10⁻³⁴ × 4,6·10¹⁴ ≈ 3,05·10⁻¹⁹ J ≈ 1,9 '
                                                              'eV.']},
                                                   {'h': 'Application 2',
                                                    'lines': ['On éclaire cette cathode avec λ = 400 nm. Calculer l’énergie du photon, Ec_max et le potentiel d’arrêt.',
                                                              'Solution : E = h c/λ = 6,62·10⁻³⁴ × 3·10⁸ / 4·10⁻⁷ ≈ 4,97·10⁻¹⁹ J ≈ 3,1 eV ; Ec_max = 3,1 − 1,9 = 1,2 eV ; U₀ = 1,2 '
                                                              'V.']},
                                                   {'h': 'Application 3',
                                                    'lines': ['Une cathode de zinc (λ₀ = 370 nm) est éclairée par une lumière visible de 500 nm très intense. Y a-t-il émission '
                                                              'd’électrons ?',
                                                              'Solution : λ = 500 nm > λ₀ = 370 nm ⇒ ν < ν₀ : chaque photon n’a pas assez d’énergie ; aucune émission, quelle que '
                                                              'soit l’intensité de la lumière.']}],
 'Physique – Chapitre XI : Réactions nucléaires': [{'h': 'Situation de départ',
                                                    'lines': ['Comment une centrale nucléaire produit-elle autant d’énergie avec quelques kilogrammes d’uranium, et comment '
                                                              'date-t-on un objet ancien grâce au carbone 14 ?']},
                                                   {'h': 'I. Le noyau',
                                                    'lines': ['Rayon : r = r₀ A^(1/3) avec r₀ = 1,2·10⁻¹⁵ m.',
                                                              'Unité de masse atomique : 1 u = 1,66·10⁻²⁷ kg = 931,5 MeV/c² ; masse du noyau ≈ A u.',
                                                              'm_p = 1,007 u ; m_n = 1,009 u ; m_e = 5,5·10⁻⁴ u.',
                                                              'Cohésion : l’interaction forte, attractive et de très courte portée (≈ 10⁻¹⁵ m), l’emporte sur la répulsion '
                                                              'électrique des protons.']},
                                                   {'h': 'II. Énergie du noyau',
                                                    'lines': ['La masse d’un noyau est inférieure à la somme des masses de ses nucléons.',
                                                              'Défaut de masse : Δm = Z m_p + (A − Z) m_n − m_noyau > 0.',
                                                              'Relation d’Einstein : E = m c² ; ΔE = Δm c².',
                                                              'Énergie de liaison : E_l = Δm c² (énergie à fournir pour séparer les nucléons).',
                                                              'Énergie de liaison par nucléon E_l/A : plus elle est grande, plus le noyau est stable (Fe 56 : 8,79 MeV ; U 238 : '
                                                              '7,57 MeV).']},
                                                   {'h': 'III. Réactions nucléaires et lois de conservation',
                                                    'lines': ['Noyau(x) père(s) → noyau(x) fils.',
                                                              'Conservation du nombre de charge Z, du nombre de masse A et de l’énergie.',
                                                              'Symboles : proton ¹₁p ; neutron ¹₀n ; électron ⁰₋₁e ; positon ⁰₁e.',
                                                              'Énergie libérée : E = (Σ m_pères − Σ m_fils) c² > 0 pour une réaction exoénergétique.']},
                                                   {'h': 'IV. Radioactivité (réaction spontanée)',
                                                    'lines': ['Un noyau instable se transforme spontanément en émettant un rayonnement ; c’est une propriété du noyau, '
                                                              'indépendante des conditions physiques et du composé chimique.',
                                                              'Dans un champ électrique, le rayonnement se sépare en trois : α (charge +), β⁻ (charge −), γ (non dévié).'],
                                                    'fig': {'page': 210, 'rect': [0.447, 0.149, 0.867, 0.26], 'caption': 'Séparation des rayonnements α, β et γ par un champ'}},
                                                   {'h': 'Types de radioactivité',
                                                    'lines': ['α : ᴬ_Z X → ᴬ⁻⁴_{Z−2} Y + ⁴₂He (ex. ²³⁸₉₂U → ²³⁴₉₀Th + ⁴₂He).',
                                                              'β⁻ : ᴬ_Z X → ᴬ_{Z+1} Y + ⁰₋₁e ; un neutron devient proton (ex. ⁶⁰₂₇Co → ⁶⁰₂₈Ni + ⁰₋₁e).',
                                                              'β⁺ : ᴬ_Z X → ᴬ_{Z−1} Y + ⁰₁e ; un proton devient neutron.',
                                                              'γ : désexcitation du noyau fils Y* → Y + γ (photon).']},
                                                   {'h': 'V. Réactions provoquées',
                                                    'lines': ['Transmutation : ¹⁴₇N + ⁴₂He → ¹⁷₈O + ¹₁H.',
                                                              'Fission : un noyau lourd frappé par un neutron se brise en deux noyaux plus légers en libérant des neutrons '
                                                              '(réaction en chaîne, exoénergétique) : ²³⁵₉₂U + ¹₀n → ¹⁴⁰₅₄Xe + ⁹⁴₃₈Sr + 2 ¹₀n.',
                                                              'Fusion : deux noyaux légers s’unissent (exoénergétique) : ²₁H + ³₁H → ⁴₂He + ¹₀n.']},
                                                   {'h': 'VI. Loi de décroissance radioactive',
                                                    'lines': ['dN = −λ N dt ⇒ N = N₀ e^(−λt) (λ : constante radioactive, en s⁻¹).',
                                                              'De même : n = n₀ e^(−λt) et m = m₀ e^(−λt).',
                                                              'Activité : A = −dN/dt = λ N = A₀ e^(−λt) (en becquerel, Bq ; 1 Ci = 3,7·10¹⁰ Bq).',
                                                              'Période (demi-vie) : N(T) = N₀/2 ⇒ T = ln 2/λ ; après n périodes, N = N₀/2ⁿ.'],
                                                    'fig': {'page': 214, 'rect': [0.49, 0.655, 0.89, 0.87], 'caption': 'Décroissance de N(t) : N₀/2 à t = T, N₀/4 à t = 2T'}},
                                                   {'h': 'VII. Applications',
                                                    'lines': ['Médecine : scintigraphie, radiothérapie, traceurs.',
                                                              'Datation (carbone 14), géologie, centrales nucléaires (fission), industrie et agriculture.',
                                                              'Risques : irradiation (externe) et contamination (interne) ; il faut se protéger.']},
                                                   {'h': 'À retenir',
                                                    'lines': ['Conservation de A et de Z ; E = (Σm_pères − Σm_fils) c².',
                                                              'E_l = Δm c² ; stabilité ↗ avec E_l/A.',
                                                              'N = N₀ e^(−λt) ; A = λ N ; T = ln 2/λ.']},
                                                   {'h': 'Application 1',
                                                    'lines': ['Compléter les équations : ²²⁶₈₈Ra → ²²²₈₆Rn + ? et ¹⁴₆C → ¹⁴₇N + ?. Nommer le type de radioactivité.',
                                                              'Solution : 226 = 222 + A ⇒ A = 4 ; 88 = 86 + Z ⇒ Z = 2 : ⁴₂He, radioactivité α. Pour le carbone : A = 0, Z = −1 : '
                                                              '⁰₋₁e, radioactivité β⁻.']},
                                                   {'h': 'Application 2',
                                                    'lines': ['Calculer l’énergie de liaison du deutérium ²₁H (m = 2,01345 u ; m_p = 1,007276 u ; m_n = 1,008665 u ; 1 u = 931,5 '
                                                              'MeV/c²).',
                                                              'Solution : Δm = 1,007276 + 1,008665 − 2,01345 = 0,002491 u ; E_l = 0,002491 × 931,5 ≈ 2,32 MeV ; E_l/A ≈ 1,16 '
                                                              'MeV/nucléon.']},
                                                   {'h': 'Application 3',
                                                    'lines': ['L’iode 131 a une période T = 8 jours. Un échantillon contient 4·10²⁰ noyaux. Combien en reste-t-il après 24 jours ? '
                                                              'Calculer λ.',
                                                              'Solution : 24 j = 3T ⇒ N = N₀/2³ = 4·10²⁰/8 = 5·10¹⁹ noyaux. λ = ln 2/T = 0,693/(8 × 86 400 s) ≈ 1,0·10⁻⁶ s⁻¹.']}]}
