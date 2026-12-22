# Série d'exercices de fin de chapitre — Physique 7C.
# k = "book" : exercice du manuel (src = page et numéro) ; "extra" : exercice du même type ; "int" : situation d'intégration.
SERIES = {}

SERIES["Physique – Chapitre I : Relation fondamentale de la dynamique"] = [
 {"k": "book", "src": "p. 20, ex. 1", "q": "Une automobile de 5 m roulant à 90 km/h double un camion de 10 m roulant à 72 km/h. Le dépassement commence quand l’avant de l’auto est à 20 m de l’arrière du camion et finit quand l’arrière de l’auto est à 30 m de l’avant du camion. 1) Durée du dépassement. 2) Montrer que l’auto parcourt 325 m.",
  "a": "1) Vitesse relative 25 − 20 = 5 m/s ; distance relative 20 + 10 + 5 + 30 = 65 m ⇒ t = 13 s.\n2) d = 25 × 13 = 325 m."},
 {"k": "book", "src": "p. 20, ex. 2", "q": "Deux autos A et B roulent à 72 km/h, A derrière B à 25 m. À t = 0, A accélère (a = 1 m/s²) et se rabat devant B quand elle a 30 m d’avance. 1) Équations horaires. 2) Distance parcourue par B pendant la manœuvre.",
  "a": "1) Origine en A : xA = 0,5t² + 20t ; xB = 25 + 20t.\n2) xA − xB = 30 ⇒ 0,5t² = 55 ⇒ t ≈ 10,5 s ; B parcourt 20 × 10,5 ≈ 210 m."},
 {"k": "book", "src": "p. 20, ex. 3", "q": "Deux voitures se suivent à 108 km/h, à la distance d. M₁ freine à t = 0 (6 m/s²) ; M₂ freine 1 s plus tard (5 m/s²). 1) Condition sur d pour éviter le choc. 2) Si d = 30 m : instant et vitesses au choc. 3) Si d = 55 m : distance entre les voitures à l’arrêt.",
  "a": "1) M₁ s’arrête en 75 m ; M₂ parcourt 30 m + 90 m = 120 m. L’écart diminue constamment : il faut d > 45 m.\n2) Pour t ≥ 1 s l’écart vaut d − 0,5t² − 5t + 2,5 ; avec d = 30 m il s’annule pour t ≈ 4,49 s : v₁ ≈ 3,1 m/s, v₂ ≈ 12,6 m/s.\n3) D = 55 − 45 = 10 m."},
 {"k": "book", "src": "p. 21, ex. 5", "q": "Un voyageur à 25 m de la portière court à 24 km/h quand le train démarre (a = 1,2 m/s²). Peut-il rattraper le train ? Sinon, à quelle distance minimale arrive-t-il ?",
  "a": "Écart e(t) = 25 + 0,6t² − 6,67t, minimal pour t = 6,67/1,2 ≈ 5,6 s : e ≈ 6,5 m > 0. Il ne rattrape pas le train et en reste au mieux à 6,5 m."},
 {"k": "book", "src": "p. 21, ex. 6", "q": "Une voiture à 144 km/h voit un obstacle à 130 m ; elle freine et passe à 108 km/h en 1 s. 1) Décélération. 2) Distance d’arrêt par rapport à l’obstacle. 3) Si le conducteur réagit 1,5 s après l’apparition de l’obstacle ?",
  "a": "1) a = (30 − 40)/1 = −10 m/s².\n2) Distance de freinage 40²/20 = 80 m : elle s’arrête à 50 m de l’obstacle.\n3) 1,5 × 40 = 60 m puis 80 m : 140 m > 130 m, elle heurte l’obstacle à v = √(1600 − 2 × 10 × 70) ≈ 14 m/s."},
 {"k": "extra", "src": "", "q": "Un solide de 2 kg est tiré sur un sol horizontal par une force horizontale de 10 N ; les frottements valent 4 N. Accélération ? Vitesse après 5 s s’il part du repos ?",
  "a": "RFD : ma = F − f ⇒ a = 3 m/s² ; v = 15 m/s."},
 {"k": "int", "src": "", "q": "Un ascenseur de 800 kg monte : il accélère à 1 m/s² pendant 2 s, monte à vitesse constante, puis freine à 1 m/s² pendant 2 s (g = 10 N/kg).\n1) Tension du câble dans chaque phase.\n2) Une personne de 60 kg est sur une balance : que lit-elle pendant chaque phase ?",
  "a": "1) T = m(g + a) = 8800 N ; T = mg = 8000 N ; T = m(g − a) = 7200 N.\n2) Elle lit l’équivalent de 66 kg, 60 kg puis 54 kg (réaction R = m(g ± a))."},
]

SERIES["Physique – Chapitre II : Particule chargée dans un champ magnétique — force de Lorentz"] = [
 {"k": "book", "src": "p. 72, ex. 1", "q": "Un solide de 400 g est lancé à 4 m/s vers le haut d’un plan incliné de 30° (AB = 0,7 m ; g = 10 m/s²). 1) Sans frottement : accélération, vitesse en B, durée. 2) En réalité vB = 2 m/s : frottement et réaction du plan. 3) Équation de la trajectoire après B et sommet.",
  "a": "1) a = −g sin 30° = −5 m/s² ; vB² = 16 − 7 = 9 ⇒ vB = 3 m/s ; t = 0,2 s.\n2) a = (4 − 16)/1,4 ≈ −8,57 m/s² ⇒ f = m(8,57 − 5) ≈ 1,43 N ; R = mg cos 30° ≈ 3,46 N.\n3) Départ à 2 m/s incliné de 30° : y = −1,67x² + 0,577x (repère en B) ; sommet x ≈ 0,17 m, y = 0,05 m."},
 {"k": "book", "src": "p. 72, ex. 2", "q": "Un solide de 2 g est lancé de O à v₀ = 2 m/s sous l’angle β (g = 10 m/s²). 1) Hauteur maximale pour β = 90° et sommet M′ pour β = 45°. 2) β = 0 et le solide porte q : avec q = 2 × 10⁻⁶ C le mouvement est rectiligne uniforme : champ E⃗ ? Avec q = 6 × 10⁻⁶ C : trajectoire ; passe-t-elle par M′ ?",
  "a": "1) YM = v₀²/(2g) = 0,2 m ; pour 45° : YM′ = 0,1 m et M′(0,2 m ; 0,1 m).\n2) qE = mg ⇒ E = 10⁴ V/m vertical vers le haut. Avec 6 × 10⁻⁶ C : force nette 0,04 N vers le haut, a = 20 m/s² : x = 2t, y = 10t² ⇒ y = 2,5x² ; pour x = 0,2 : y = 0,1 : elle passe par M′."},
 {"k": "book", "src": "p. 88, ex. 31", "q": "Satellite géostationnaire (R = 6400 km ; G = 6,67 × 10⁻¹¹ SI ; g₀ = 9,8 m/s²). 1) Expression de sa vitesse. 2) Plan de l’orbite, altitude, vitesse angulaire et linéaire. 3) Masse de la Terre.",
  "a": "1) v = √(g₀R²/r) = √(GM/r).\n2) Plan équatorial ; T = 86 164 s ⇒ r = (g₀R²T²/4π²)^(1/3) ≈ 42 260 km, altitude ≈ 35 900 km ; ω ≈ 7,29 × 10⁻⁵ rad/s ; v ≈ 3,08 km/s.\n3) M = g₀R²/G ≈ 6,0 × 10²⁴ kg."},
 {"k": "book", "src": "p. 89, ex. 32", "q": "Un satellite de 1020 kg est en orbite circulaire à h = 400 km (g₀ = 9,8 m/s² ; R = 6400 km). Vitesse, période et énergie cinétique.",
  "a": "v = √(g₀R²/(R + h)) ≈ 7,68 km/s ; T = 2π(R + h)/v ≈ 5560 s (≈ 1 h 33 min) ; Ec ≈ 3,0 × 10¹⁰ J."},
 {"k": "book", "src": "p. 90, ex. 34", "q": "1) Un satellite tourne à r = 42,3 × 10³ km autour de la Terre (M = 5,98 × 10²⁴ kg) : période ? 2) La Terre décrit en 365,25 jours une orbite de rayon 1,496 × 10⁸ km : masse du Soleil.",
  "a": "1) T = 2π√(r³/GM) ≈ 24 h : satellite géostationnaire s’il est dans le plan de l’équateur.\n2) M = 4π²r³/(GT²) ≈ 2,0 × 10³⁰ kg."},
 {"k": "extra", "src": "", "q": "Un proton (m = 1,67 × 10⁻²⁷ kg) entre à 2 × 10⁶ m/s perpendiculairement à un champ magnétique de 0,1 T. Rayon de sa trajectoire et période.",
  "a": "R = mv/(eB) = 1,67 × 10⁻²⁷ × 2 × 10⁶/(1,6 × 10⁻²⁰) ≈ 0,21 m ; T = 2πm/(eB) ≈ 6,6 × 10⁻⁷ s."},
 {"k": "extra", "src": "", "q": "Spectrographe de masse : des ions ³⁹K⁺ et ⁴¹K⁺, accélérés sous la même tension U, entrent dans un champ B. Montrer que R = √(2mU/(qB²)) et calculer le rapport des rayons.",
  "a": "½mv² = qU et R = mv/(qB) ⇒ R = √(2mU/q)/B. R₄₁/R₃₉ = √(41/39) ≈ 1,025."},
 {"k": "int", "src": "", "q": "Un téléviseur à tube dévie ses électrons (accélérés sous 20 kV) avec un champ magnétique. Pour que le faisceau tourne sur un arc de rayon 20 cm, quel champ faut-il ? (mₑ = 9,1 × 10⁻³¹ kg)",
  "a": "v = √(2eU/m) ≈ 8,4 × 10⁷ m/s ; B = mv/(eR) ≈ 2,4 × 10⁻³ T."},
]

SERIES["Physique – Chapitre III : Pendule élastique (oscillateur harmonique libre)"] = [
 {"k": "book", "src": "p. 105, ex. 1", "q": "x = A cos ωt, y = A sin ωt avec A = 10 cm et ω = 10 rad/s. Vitesse, accélération, trajectoire.",
  "a": "v = Aω = 1 m/s constante ; a = Aω² = 10 m/s², dirigée vers O (centripète) ; trajectoire : cercle de centre O et de rayon A."},
 {"k": "book", "src": "p. 105, ex. 4", "q": "Un mouvement rectiligne sinusoïdal a une accélération maximale de 800 m/s² et une vitesse maximale de 4 m/s. Fréquence et amplitude.",
  "a": "ω²Xm = 800 et ωXm = 4 ⇒ ω = 200 rad/s, Xm = 2 cm, N ≈ 31,8 Hz."},
 {"k": "book", "src": "p. 105, ex. 5", "q": "x = 2 × 10⁻² cos(40πt + φ). Nature du mouvement, amplitude, pulsation, période, fréquence, longueur du segment, vitesse maximale.",
  "a": "Rectiligne sinusoïdal ; Xm = 2 cm ; ω = 40π rad/s ; T = 0,05 s ; f = 20 Hz ; segment de 4 cm ; vmax = Xmω ≈ 2,5 m/s."},
 {"k": "extra", "src": "", "q": "Un solide de 200 g est accroché à un ressort de raideur 20 N/m sur un plan horizontal sans frottement ; on l’écarte de 4 cm et on le lâche. Équation différentielle, période, équation horaire et vitesse maximale.",
  "a": "mẍ + kx = 0 ; ω₀ = √(k/m) = 10 rad/s ; T₀ ≈ 0,63 s ; x = 0,04 cos(10t) ; vmax = 0,4 m/s."},
 {"k": "extra", "src": "", "q": "Pour l’oscillateur précédent, calculer l’énergie mécanique et montrer qu’elle se conserve.",
  "a": "E = ½kx² + ½mv² = ½kXm² = 0,016 J ; dE/dt = v(kx + mẍ) = 0."},
 {"k": "int", "src": "", "q": "La suspension d’une voiture (masse supportée par une roue : 300 kg) se comporte comme un ressort de raideur 3 × 10⁴ N/m.\n1) Période des oscillations libres.\n2) La voiture passe sur des dos d’âne espacés de 5 m : à quelle vitesse les oscillations risquent-elles d’être amplifiées ? Rôle des amortisseurs ?",
  "a": "1) T = 2π√(m/k) ≈ 0,63 s.\n2) Quand la durée entre deux bosses vaut T : v = 5/0,63 ≈ 8 m/s (29 km/h) ; les amortisseurs dissipent l’énergie et évitent la résonance."},
]

SERIES["Physique – Chapitre IV : Force de Laplace"] = [
 {"fig": {"page": 120, "rect": [0.64, 0.13, 0.88, 0.30], "caption": "Tige MN suspendue à deux ressorts, en partie dans le champ B"}, "k": "book", "src": "p. 120, ex. 1", "q": "Une tige de cuivre de 20 g est suspendue à deux ressorts (k = 5 N/m chacun, l₀ = 15 cm) ; un courant de 5 A la traverse ; le champ B = 0,6 T agit sur 8 cm (g = 10 m/s²). 1) Longueur des ressorts sans courant. 2) Force de Laplace et longueur si B est parallèle à la tige, perpendiculaire « rentrant » ou « sortant ». 3) Valeur de B pour que la force compense le poids.",
  "a": "1) Allongement mg/(2k) = 2 cm : 17 cm.\n2) F = IℓB = 0,24 N. B parallèle à la tige : F = 0, 17 cm. Force vers le bas : (0,2 + 0,24)/10 = 4,4 cm ⇒ 19,4 cm ; vers le haut : −0,4 cm ⇒ 14,6 cm.\n3) IℓB = mg ⇒ B = 0,5 T ; ressorts à leur longueur à vide, 15 cm."},
 {"k": "book", "src": "p. 120, ex. 2", "q": "Une tige de 10 cm et 10 g roule sans frottement sur deux rails horizontaux ; I = 0,5 A ; B = 0,8 T vertical. 1) Force. 2) Nature et équation du mouvement. 3) Angle d’inclinaison des rails pour l’équilibre.",
  "a": "1) F = IℓB = 0,04 N, horizontale, perpendiculaire à la tige.\n2) a = F/m = 4 m/s² : x = 2t² (m.r.u.a.).\n3) mg sin α = F ⇒ sin α = 0,4 ⇒ α ≈ 23,6°."},
 {"k": "extra", "src": "", "q": "Un cadre de 50 spires (4 cm × 3 cm) parcouru par 2 A est placé dans un champ de 0,5 T, son plan parallèle au champ. Moment du couple de Laplace.",
  "a": "Γ = NIBS = 50 × 2 × 0,5 × 1,2 × 10⁻³ = 0,06 N·m."},
 {"k": "extra", "src": "", "q": "Expliquer le principe du haut-parleur électrodynamique.",
  "a": "La bobine solidaire de la membrane, parcourue par un courant variable, est placée dans le champ radial d’un aimant : la force de Laplace variable fait vibrer la membrane, qui émet un son."},
 {"k": "int", "src": "", "q": "Les rails de Laplace servent à étudier un « canon électromagnétique ». Une tige de 50 g et de 20 cm est parcourue par 50 A dans un champ de 1 T, sur 1 m de rails.\n1) Force et accélération.\n2) Vitesse de sortie (sans frottement).",
  "a": "1) F = 50 × 0,2 × 1 = 10 N ; a = 200 m/s².\n2) v = √(2ad) = 20 m/s."},
]

SERIES["Physique – Chapitre V : Induction électromagnétique"] = [
 {"fig": {"page": 136, "rect": [0.71, 0.39, 0.89, 0.535], "caption": "Circuit inducteur (générateur, rhéostat, bobine) et bobine induite reliée au galvanomètre"}, "k": "book", "src": "p. 136, ex. 2", "q": "Bobine inductrice : E = 6 V, rhéostat 1 Ω, bobine de 20 cm, r = 2 Ω, 100 spires. Bobine induite (à l’intérieur) : 1000 spires de section 2 cm², R = 3 Ω. 1) Courant inducteur. 2) Champ dans l’inductrice. 3) Flux dans la bobine induite. 4) f.é.m. moyenne et courant induit si le courant inducteur s’annule en 50 ms.",
  "a": "1) I = 6/3 = 2 A.\n2) B = μ₀NI/ℓ ≈ 1,26 × 10⁻³ T.\n3) Φ = N₂BS₂ ≈ 2,5 × 10⁻⁴ Wb.\n4) e = ΔΦ/Δt ≈ 5,0 × 10⁻³ V ; i = e/R ≈ 1,7 mA, dans un sens qui crée un champ de même sens que le champ inducteur qui disparaît (loi de Lenz)."},
 {"k": "extra", "src": "", "q": "Une tige de 20 cm glisse à 2 m/s sur des rails dans un champ vertical de 0,5 T ; le circuit a une résistance de 0,4 Ω. f.é.m., courant induit et force de Laplace.",
  "a": "e = Bℓv = 0,2 V ; i = 0,5 A ; F = iℓB = 0,05 N, opposée au déplacement (Lenz)."},
 {"k": "extra", "src": "", "q": "Un cadre de 100 spires et de 50 cm² tourne à 50 tr/s dans un champ de 0,1 T. Expression de la f.é.m. et valeur maximale.",
  "a": "Φ = NBS cos ωt ⇒ e = NBSω sin ωt ; ω = 100π rad/s : Emax = 100 × 0,1 × 5 × 10⁻³ × 314 ≈ 15,7 V."},
 {"k": "extra", "src": "", "q": "Énoncer la loi de Lenz et l’appliquer : on approche le pôle nord d’un aimant d’une bobine fermée ; quelle face de la bobine devient une face nord ?",
  "a": "Le courant induit s’oppose par ses effets à la cause qui lui donne naissance : la face tournée vers l’aimant devient une face nord, qui repousse l’aimant."},
 {"k": "int", "src": "", "q": "Une dynamo de vélo comporte un aimant tournant devant une bobine.\n1) Pourquoi la lampe brille-t-elle davantage quand on roule vite ?\n2) Pourquoi sent-on une résistance au pédalage quand la lampe est allumée ?",
  "a": "1) La f.é.m. induite est proportionnelle à la vitesse de variation du flux, donc à la vitesse de rotation.\n2) Le courant induit crée des forces qui s’opposent à la rotation (Lenz) : l’énergie électrique vient du travail du cycliste."},
]

SERIES["Physique – Chapitre VI : Auto-induction et circuit RL"] = [
 {"fig": {"page": 155, "rect": [0.53, 0.14, 0.86, 0.265], "caption": "Aimant droit approché d’une bobine reliée à un microampèremètre"}, "k": "book", "src": "p. 155, ex. 1", "q": "On approche un aimant d’une bobine reliée à un microampèremètre. 1) Phénomène observé. 2) Inducteur et induit. 3) Avec un GBF triangulaire, montrer que la tension aux bornes d’une bobine idéale vaut u = L di/dt.",
  "a": "1) Induction : un courant traverse le circuit pendant le mouvement.\n2) Inducteur : l’aimant ; induit : la bobine.\n3) Le courant variable crée un flux propre variable Φ = Li ; la f.é.m. d’auto-induction est e = −L di/dt et, pour une bobine sans résistance, u = L di/dt (une tension en créneaux pour un courant triangulaire)."},
 {"k": "extra", "src": "", "q": "Une bobine (L = 0,5 H ; r = 10 Ω) est en série avec R = 40 Ω sous E = 10 V. Constante de temps, intensité en régime permanent et énergie emmagasinée.",
  "a": "τ = L/(R + r) = 0,01 s ; I = 10/50 = 0,2 A ; W = ½LI² = 0,01 J."},
 {"k": "extra", "src": "", "q": "Établir l’équation différentielle de l’établissement du courant dans un circuit RL et donner sa solution.",
  "a": "E = Ri + L di/dt ⇒ i(t) = (E/R)(1 − e^(−t/τ)) avec τ = L/R."},
 {"k": "extra", "src": "", "q": "Une bobine de 0,2 H voit son courant passer de 2 A à 0 en 1 ms. f.é.m. d’auto-induction moyenne ? Danger ?",
  "a": "|e| = LΔi/Δt = 400 V : à l’ouverture du circuit apparaissent des surtensions (étincelles), d’où les diodes de roue libre."},
 {"k": "int", "src": "", "q": "Dans une voiture, la bobine d’allumage transforme la tension de 12 V en une très haute tension pour la bougie.\n1) Pourquoi coupe-t-on brusquement le courant dans la bobine ?\n2) Avec L = 5 mH, I = 4 A coupé en 10 μs, quelle tension obtient-on au primaire ?",
  "a": "1) La variation très rapide du courant crée une forte f.é.m. d’auto-induction (amplifiée par le secondaire).\n2) e = LΔi/Δt = 5 × 10⁻³ × 4/10⁻⁵ = 2000 V."},
]

SERIES["Physique – Chapitre VII : Condensateur et circuit RC"] = [
 {"k": "book", "src": "p. 179, ex. 1", "q": "Capacité équivalente : a) 10 μF, 10 μF et 22 μF en série ; b) 10, 10, 33 et 33 pF en parallèle ; c) 100 pF et 220 pF en parallèle, en série avec 220 pF.",
  "a": "a) 1/C = 0,1 + 0,1 + 1/22 ⇒ C ≈ 4,07 μF. b) 86 pF. c) 320 pF en série avec 220 pF : ≈ 130 pF."},
 {"k": "book", "src": "p. 179, ex. 2", "q": "Un condensateur de 100 μF est chargé sous 30 V. Charge et énergie.",
  "a": "Q = CU = 3,0 × 10⁻³ C ; W = ½CU² = 0,045 J."},
 {"k": "book", "src": "p. 179, ex. 3", "q": "47 μF et 33 μF supportent chacun au plus 25 V. En série puis en parallèle : capacité équivalente, tension maximale du groupement, énergie.",
  "a": "Série : C ≈ 19,4 μF ; la charge commune est limitée par 33 μF sous 25 V (q = 825 μC), d’où Umax ≈ 42,6 V et W ≈ 17,6 mJ. Parallèle : 80 μF ; Umax = 25 V ; W = 25 mJ."},
 {"k": "extra", "src": "", "q": "Un condensateur de 10 μF se charge à travers R = 10 kΩ sous E = 12 V. Constante de temps, expression de uC(t), tension à t = τ et durée pour être chargé à 99 %.",
  "a": "τ = RC = 0,1 s ; uC = 12(1 − e^(−t/τ)) ; uC(τ) ≈ 7,6 V ; 99 % au bout de ≈ 5τ = 0,5 s (4,6τ exactement)."},
 {"k": "extra", "src": "", "q": "Le condensateur précédent, chargé sous 12 V, se décharge dans R. Expression de i(t) et énergie dissipée dans la résistance.",
  "a": "uC = 12e^(−t/τ) ; i = −(12/R)e^(−t/τ) (valeur initiale 1,2 mA). Énergie dissipée = ½CE² = 7,2 × 10⁻⁴ J."},
 {"k": "int", "src": "", "q": "Une minuterie d’escalier éteint la lumière quand la tension aux bornes d’un condensateur (C = 1000 μF), qui se décharge dans R, tombe à 37 % de sa valeur initiale.\n1) Quelle résistance faut-il pour une durée d’éclairage de 1 min ?\n2) Comment allonger la durée ?",
  "a": "1) 37 % correspond à t = τ = RC ⇒ R = 60/10⁻³ = 60 kΩ.\n2) Augmenter R ou C."},
]

SERIES["Physique – Chapitre VIII : Oscillations électriques libres (LC et RLC)"] = [
 {"k": "book", "src": "p. 193, ex. 2", "q": "Un condensateur de 2 μF chargé sous U₀ se décharge dans une bobine (L = 0,5 H) ; le courant a une intensité maximale de 0,01 A. 1) Équation différentielle. 2) Charge maximale et U₀. 3) Période propre.",
  "a": "1) d²q/dt² + q/(LC) = 0.\n2) Qm = Im/ω₀ = Im√(LC) = 10⁻⁵ C ; U₀ = Qm/C = 5 V.\n3) T₀ = 2π√(LC) ≈ 6,3 ms."},
 {"k": "book", "src": "p. 193, ex. 1 (4, 8)", "q": "Établir l’équation différentielle d’un circuit LC et la correspondance entre grandeurs mécaniques (m, k, x) et électriques (L, C, q).",
  "a": "L d²q/dt² + q/C = 0 : oscillations sinusoïdales de période 2π√(LC). Correspondance : m ↔ L ; k ↔ 1/C ; x ↔ q ; v ↔ i."},
 {"k": "extra", "src": "", "q": "Montrer que l’énergie totale d’un circuit LC idéal se conserve et l’exprimer en fonction de Qm et C.",
  "a": "E = q²/(2C) + ½Li² ; dE/dt = i(q/C + L di/dt) = 0 ; E = Qm²/(2C)."},
 {"k": "extra", "src": "", "q": "Dans un circuit RLC série libre, comment évoluent les oscillations ? Que se passe-t-il si R est très grande ?",
  "a": "L’amplitude décroît (régime pseudo-périodique) car R dissipe de l’énergie par effet Joule ; si R est grande, il n’y a plus d’oscillations (régime apériodique)."},
 {"k": "int", "src": "", "q": "Un émetteur radio utilise un circuit LC pour produire des oscillations de 1 MHz avec C = 100 pF.\n1) Quelle inductance faut-il ?\n2) Pourquoi faut-il entretenir les oscillations ?",
  "a": "1) L = 1/(4π²f²C) ≈ 2,5 × 10⁻⁴ H.\n2) Les résistances (fils, bobine) amortissent les oscillations ; un dispositif fournit l’énergie perdue."},
]

SERIES["Physique – Chapitre IX : Oscillations électriques forcées — circuit RLC en régime sinusoïdal"] = [
 {"k": "book", "src": "p. 215, ex. 1", "q": "U = 6,3 V ; f = 50 Hz ; R = 11 Ω ; L = 270 mH ; C = 45 μF en série. Impédance, intensité efficace, déphasage.",
  "a": "Lω ≈ 84,8 Ω ; 1/(Cω) ≈ 70,7 Ω ; Z = √(11² + 14,1²) ≈ 17,9 Ω ; I ≈ 0,35 A ; tan φ = 14,1/11 ⇒ φ ≈ +52° (tension en avance)."},
 {"k": "book", "src": "p. 215, ex. 2", "q": "R = 50 Ω ; bobine L = 45 mH, r = 10 Ω ; C = 10 μF ; U = 6 V ; N = 100 Hz. Impédance, intensité, tensions efficaces, déphasage.",
  "a": "Lω ≈ 28,3 Ω ; 1/(Cω) ≈ 159,2 Ω ; Z = √(60² + 130,9²) ≈ 144 Ω ; I ≈ 41,7 mA ; UR ≈ 2,1 V ; U_bobine ≈ 1,25 V ; UC ≈ 6,6 V ; φ ≈ −65° (circuit capacitif)."},
 {"k": "book", "src": "p. 215, ex. 3", "q": "R = 22 Ω ; L = 550 mH ; C = 0,80 μF ; U = 5 V à la résonance. N₀, facteur de qualité, énergie stockée, énergie consommée en 25 s, facteur de puissance.",
  "a": "N₀ = 1/(2π√(LC)) ≈ 240 Hz ; Q = Lω₀/R ≈ 37,7 ; I = U/R ≈ 0,227 A ; énergie stockée LI² ≈ 0,028 J ; W = RI²t ≈ 28,4 J ; cos φ = 1."},
 {"k": "extra", "src": "", "q": "À la résonance, montrer que UC = Q × U. Danger pour le condensateur avec les valeurs de l’exercice précédent ?",
  "a": "UC = I/(Cω₀) = (U/R)(Lω₀) = QU ≈ 188 V : le condensateur doit supporter une tension bien supérieure à celle du générateur."},
 {"k": "int", "src": "", "q": "Pour capter une station à 200 kHz, un poste radio utilise une bobine de 1 mH et un condensateur variable.\n1) Quelle capacité faut-il ?\n2) Pourquoi le circuit doit-il avoir une faible résistance ?",
  "a": "1) C = 1/(4π²f²L) ≈ 6,3 × 10⁻¹⁰ F.\n2) Pour que la résonance soit aiguë (grand facteur de qualité) et ne sélectionne que cette station."},
]

SERIES["Physique – Chapitre X : Propagation d’un mouvement vibratoire (milieu unidimensionnel)"] = [
 {"k": "book", "src": "p. 240, ex. 1", "q": "Un disque portant une tache blanche tourne à 3600 tr/min. Observation au stroboscope pour Ne = 61, 58, 180, 120, 30 et 20 Hz. Quelle est la vitesse d’un disque pour lequel 50 Hz est la plus grande fréquence donnant une tache unique immobile ?",
  "a": "N = 60 Hz. 61 Hz : tache tournant lentement en sens inverse (1 tr/s) ; 58 Hz : lentement dans le sens réel (2 tr/s) ; 180 Hz : 3 taches immobiles ; 120 Hz : 2 taches immobiles ; 30 et 20 Hz : une tache immobile. Deuxième cas : N = 50 Hz = 3000 tr/min."},
 {"k": "book", "src": "p. 240, ex. 4", "q": "Un stroboscope mécanique à 4 trous tourne à 10 tr/s. 1) Fréquence et période des éclairs. 2) Vitesses du disque D pour que le secteur paraisse immobile. 3) D tourne à 41 tr/s : observation.",
  "a": "1) Ne = 40 Hz ; Te = 25 ms.\n2) N = 40k tr/s (k entier).\n3) Mouvement apparent ralenti dans le sens réel, à 1 tr/s."},
 {"k": "book", "src": "p. 251, ex. 1", "q": "Une corde vibre à 65 Hz ; le premier point en opposition de phase avec la source est à 30 cm. Célérité ; points vibrant en phase avec M.",
  "a": "λ/2 = 30 cm ⇒ λ = 60 cm ; c = λf = 39 m/s ; points d’abscisses 30 + 60k cm."},
 {"k": "book", "src": "p. 251, ex. 2", "q": "Une source vibre à 50 Hz ; la célérité est 10 m/s. Longueur d’onde ; comparer M (à 20 cm) et S.",
  "a": "λ = 0,2 m ; SM = λ : M vibre en phase avec S (avec un retard d’une période)."},
 {"k": "extra", "src": "", "q": "Écrire l’élongation d’un point M situé à la distance x de la source si yS = a sin(ωt).",
  "a": "yM(t) = a sin(ωt − 2πx/λ) pour t ≥ x/c (avant, M est au repos)."},
 {"k": "int", "src": "", "q": "Lors d’un orage, on entend le tonnerre 6 s après avoir vu l’éclair (son : 340 m/s).\n1) À quelle distance est l’orage ?\n2) Un son de 680 Hz a quelle longueur d’onde dans l’air ?",
  "a": "1) d = 340 × 6 ≈ 2 km (la lumière arrive quasi instantanément).\n2) λ = 340/680 = 0,5 m."},
]

SERIES["Physique – Chapitre XI : Interférences mécaniques à la surface d’un liquide"] = [
 {"k": "book", "src": "p. 251, ex. 3", "q": "Ondes circulaires de longueur d’onde 1 cm ; la plus grande fréquence d’éclairs donnant l’immobilité apparente est 15 Hz. 1) Fréquence du vibreur, célérité. 2) Aspect à 30 Hz et à 16 Hz.",
  "a": "1) f = 15 Hz ; c = λf = 0,15 m/s.\n2) 30 Hz : immobilité apparente, mais on voit deux fois plus de rides (crêtes et creux alternent). 16 Hz : mouvement apparent lent vers la source, à 1 Hz, soit une célérité apparente de 1 cm/s."},
 {"k": "book", "src": "p. 252, ex. 4", "q": "Deux pointes S₁ et S₂ distantes de 5 cm vibrent à 20 Hz (amplitude 4 mm ; c = 0,36 m/s). État vibratoire de M₁ (d₁ = 10 ; d₂ = 11,8 cm), M₂ (14,7 ; 16,5 cm), M₃ (8,1 ; 5,4 cm).",
  "a": "λ = 1,8 cm. M₁ et M₂ : δ = 1,8 cm = λ : amplitude maximale (8 mm), sur la même frange. M₃ : δ = 2,7 cm = 1,5λ : point immobile."},
 {"k": "extra", "src": "", "q": "Combien de franges d’amplitude maximale coupent le segment S₁S₂ = 5 cm si λ = 1,8 cm ?",
  "a": "Points tels que |δ| = kλ < 5 cm ⇒ k = −2 à 2 : 5 franges."},
 {"k": "extra", "src": "", "q": "Pourquoi faut-il que les deux sources soient synchrones et cohérentes pour observer des interférences stables ?",
  "a": "Il faut un déphasage constant entre elles pour que les points de vibration maximale et nulle restent fixes."},
 {"k": "int", "src": "", "q": "Dans une piscine, deux bouées agitées ensemble créent des zones d’eau calme. Les bouées sont à 4 m l’une de l’autre et la longueur d’onde est 1 m.\n1) Expliquer la présence de zones calmes.\n2) À quelle distance de la première bouée, sur le segment qui les relie, trouve-t-on la première zone calme ?",
  "a": "1) Interférences destructives : les ondes arrivent en opposition de phase.\n2) δ = |d₁ − d₂| = (2k + 1)λ/2 ; avec d₁ + d₂ = 4 : d₁ = 0,25 m, 0,75 m… La première est à 0,25 m."},
]

SERIES["Physique – Chapitre XII : Interférences lumineuses (fentes de Young)"] = [
 {"k": "book", "src": "p. 268, ex. 1", "q": "Un laser éclaire deux fentes distantes de a = 0,5 mm ; écran à D = 2 m. 6 franges brillantes occupent 12,7 mm. Interfrange, longueur d’onde et fréquence.",
  "a": "6 franges = 5 interfranges : i = 2,54 mm ; λ = ai/D = 635 nm ; f = c/λ ≈ 4,7 × 10¹⁴ Hz. La différence de marche est δ = ax/D ; frange centrale brillante (δ = 0) ; pour espacer les franges, il faut rapprocher les fentes."},
 {"k": "book", "src": "p. 268, ex. 2", "q": "Deux trous de Young distants de 500 μm, laser de 633 nm, écran à 4 m. Nature de la frange en O et interfrange.",
  "a": "En O, δ = 0 : frange brillante. i = λD/a ≈ 5,1 mm."},
 {"k": "extra", "src": "", "q": "Avec les données précédentes, à quelle distance de O se trouve la 3e frange sombre ?",
  "a": "Franges sombres : x = (k + ½)i ; la 3e (k = 2) est à 2,5 × 5,06 ≈ 12,7 mm."},
 {"k": "extra", "src": "", "q": "Qu’observe-t-on si l’on remplace le laser par une lumière blanche ?",
  "a": "Une frange centrale blanche, entourée de quelques franges irisées (chaque couleur a son interfrange), puis un blanc d’ordre supérieur."},
 {"k": "int", "src": "", "q": "Pour mesurer l’écartement a de deux fentes inconnues, on utilise un laser de 650 nm et un écran à 1,5 m ; on mesure 10 interfranges sur 19,5 mm.\nCalculer a.",
  "a": "i = 1,95 mm ; a = λD/i = 650 × 10⁻⁹ × 1,5/1,95 × 10⁻³ = 0,5 mm."},
]

SERIES["Physique – Chapitre XIII : Niveaux d’énergie de l’atome d’hydrogène"] = [
 {"k": "book", "src": "p. 281, ex. 1", "q": "L’énergie d’ionisation de l’hydrogène est 13,6 eV. Longueur d’onde maximale permettant de l’ioniser ?",
  "a": "λ = hc/E = 6,62 × 10⁻³⁴ × 3 × 10⁸/(13,6 × 1,6 × 10⁻¹⁹) ≈ 91 nm (ultraviolet)."},
 {"k": "book", "src": "p. 281, ex. 2 et 3", "q": "En = −13,6/n² eV. 1) Énergie minimale pour passer de l’état fondamental à un état excité et longueur d’onde associée. 2) Plus grande longueur d’onde émise lors d’une transition vers n = 2.",
  "a": "1) E₂ − E₁ = 10,2 eV ; λ ≈ 122 nm.\n2) Transition 3 → 2 : 13,6(1/4 − 1/9) ≈ 1,89 eV ; λ ≈ 657 nm (raie rouge Hα)."},
 {"k": "extra", "src": "", "q": "Un atome d’hydrogène à l’état fondamental reçoit un photon de 12,75 eV. Est-il absorbé ? Sur quel niveau arrive l’atome ?",
  "a": "E₄ − E₁ = 13,6(1 − 1/16) = 12,75 eV : le photon est absorbé et l’atome passe au niveau n = 4."},
 {"k": "extra", "src": "", "q": "Un photon de 15 eV frappe un atome d’hydrogène dans l’état fondamental. Que se passe-t-il ?",
  "a": "L’atome est ionisé ; l’électron emporte une énergie cinétique de 15 − 13,6 = 1,4 eV."},
 {"k": "int", "src": "", "q": "Les lampes à vapeur d’hydrogène émettent un spectre de raies.\n1) Pourquoi ce spectre est-il discontinu ?\n2) Les raies visibles (série de Balmer) correspondent aux retours vers n = 2. Calculer la longueur d’onde de la raie 4 → 2.",
  "a": "1) Les niveaux d’énergie sont quantifiés : seules certaines énergies de photons sont possibles.\n2) ΔE = 13,6(1/4 − 1/16) = 2,55 eV ⇒ λ ≈ 487 nm (bleu-vert)."},
]

SERIES["Physique – Chapitre XIV : Effet photoélectrique"] = [
 {"k": "book", "src": "p. 296, ex. 1", "q": "Une cellule reçoit une radiation de 0,483 μm ; le courant s’annule pour une tension d’arrêt de 0,87 V. Travail d’extraction, fréquence seuil et longueur d’onde seuil.",
  "a": "W₀ = hc/λ − eU₀ ≈ 4,11 × 10⁻¹⁹ − 1,39 × 10⁻¹⁹ ≈ 2,72 × 10⁻¹⁹ J ≈ 1,70 eV ; ν₀ = W₀/h ≈ 4,1 × 10¹⁴ Hz ; λ₀ ≈ 730 nm."},
 {"k": "book", "src": "p. 296, ex. 2", "q": "Cathode au césium (ν₀ = 4,6 × 10¹⁴ Hz) éclairée par 430 nm, puissance 1 mW. 1) W₀, Ec max, potentiel d’arrêt. 2) Vitesse d’impact sur l’anode sous 10 V. 3) Courant de saturation si le rendement quantique est 0,03.",
  "a": "1) W₀ = hν₀ ≈ 3,05 × 10⁻¹⁹ J ≈ 1,90 eV ; E(photon) ≈ 2,89 eV ⇒ Ec max ≈ 0,98 eV ; U₀ ≈ 0,98 V.\n2) Ec = 0,98 + 10 eV ⇒ v ≈ 2,0 × 10⁶ m/s.\n3) N(photons) = P/E ≈ 2,2 × 10¹⁵ /s ; Is = 0,03 × N × e ≈ 1,0 × 10⁻⁵ A."},
 {"k": "book", "src": "p. 297, ex. 43", "q": "Chaque photon transporte 2,75 eV ; le travail d’extraction vaut 2,25 eV. Longueur d’onde, vitesse d’expulsion ; que faut-il changer pour l’augmenter ?",
  "a": "λ = hc/E ≈ 451 nm ; Ec = 0,5 eV ⇒ v ≈ 4,2 × 10⁵ m/s. Il faut diminuer la longueur d’onde : la puissance lumineuse ne change que le nombre d’électrons émis."},
 {"k": "extra", "src": "", "q": "Pourquoi l’effet photoélectrique est-il une preuve de l’aspect corpusculaire de la lumière ?",
  "a": "L’émission dépend de la fréquence (seuil) et non de l’intensité : chaque photon d’énergie hν arrache un électron ; une onde classique ne l’explique pas."},
 {"k": "int", "src": "", "q": "Une porte automatique utilise une cellule au potassium (W₀ = 2,25 eV).\n1) Fonctionne-t-elle avec une lumière rouge de 700 nm ? avec une lumière bleue de 450 nm ?\n2) Pourquoi l’utilise-t-on souvent avec de l’infrarouge et des métaux à faible W₀ ?",
  "a": "1) 700 nm : 1,77 eV < 2,25 eV : non. 450 nm : 2,76 eV : oui.\n2) Pour détecter un rayonnement invisible, il faut une cathode à très faible travail d’extraction (comme le césium) ou un capteur semi-conducteur."},
]

SERIES["Physique – Chapitre XV : Réactions nucléaires"] = [
 {"k": "book", "src": "p. 315, ex. 1", "q": "Le polonium 210 (Z = 84) émet une particule α et donne du plomb. 1) Équation. 2) Énergie libérée (m(Po) = 210,0482 u ; m(Pb) = 206,0385 u ; m(α) = 4,0039 u ; 1 u = 1,67 × 10⁻²⁷ kg). 3) Masse restante de 20 g après 414 jours (T = 136 jours).",
  "a": "1) ²¹⁰₈₄Po → ²⁰⁶₈₂Pb + ⁴₂He.\n2) Δm = 0,0058 u ⇒ E = Δm c² ≈ 8,7 × 10⁻¹³ J ≈ 5,4 MeV.\n3) m = 20 × 2^(−414/136) ≈ 2,4 g."},
 {"k": "book", "src": "p. 315, ex. 2", "q": "Le bismuth 210 (Z = 83) donne du polonium 210 : type de désintégration et équation.",
  "a": "Z augmente de 1 et A ne change pas : désintégration β⁻. ²¹⁰₈₃Bi → ²¹⁰₈₄Po + ⁰₋₁e (+ antineutrino)."},
 {"k": "book", "src": "p. 315, ex. 3", "q": "L’uranium 238 (Z = 92) donne du radium 226 (Z = 88) après x désintégrations α et y désintégrations β⁻. Trouver x et y.",
  "a": "Nombre de masse : 238 = 226 + 4x ⇒ x = 3. Charge : 92 = 88 + 2x − y ⇒ y = 2."},
 {"k": "extra", "src": "", "q": "Écrire la loi de décroissance radioactive et relier la constante radioactive λ à la demi-vie T. Calculer λ pour le polonium (T = 136 j).",
  "a": "N = N₀e^(−λt) ; λ = ln 2/T ≈ 5,1 × 10⁻³ j⁻¹ ≈ 5,9 × 10⁻⁸ s⁻¹."},
 {"k": "extra", "src": "", "q": "Fusion : ²₁H + ³₁H → ⁴₂He + ¹₀n. Masses : 2,01355 ; 3,01550 ; 4,00150 ; 1,00866 u (1 u = 931,5 MeV/c²). Énergie libérée ?",
  "a": "Δm = 5,02905 − 5,01016 = 0,01889 u ⇒ E ≈ 17,6 MeV."},
 {"k": "int", "src": "", "q": "Pour dater un bois ancien, on mesure son activité en carbone 14 (T = 5730 ans) : elle vaut 25 % de celle d’un bois vivant.\n1) Quel est l’âge du bois ?\n2) Pourquoi ne peut-on pas dater ainsi un objet de 500 000 ans ?",
  "a": "1) 25 % = (1/2)² : âge ≈ 2 × 5730 = 11 460 ans.\n2) Après près de 90 demi-vies, il ne reste pratiquement plus de carbone 14 mesurable."},
]


# Exercices supplémentaires (k = "extra"), 4 par série, communs aux manuels 7C et 7D
# (appliqués par thème : le texte du titre après « Chapitre … : »). Calculs vérifiés numériquement.
_T = "Physique – Chapitre "
EXTRA = {
_T + "I : Relation fondamentale de la dynamique": [
 ("Un solide de masse m = 2 kg est tiré vers le haut d’un plan incliné de 30° par une force F = 20 N parallèle au plan ; la force de frottement vaut f = 2 N (g = 10 m/s²). Il part du repos.\n1) Faire le bilan des forces et appliquer la R.F.D.\n2) Calculer l’accélération.\n3) Vitesse et distance parcourue au bout de 3 s.",
  "1) Forces : poids P⃗, réaction normale R⃗n, force F⃗, frottement f⃗ (vers le bas du plan). R.F.D : P⃗ + R⃗n + F⃗ + f⃗ = m a⃗.\n2) Projection sur l’axe dirigé vers le haut du plan : F − m g sin 30° − f = m a ⇒ a = (20 − 10 − 2)/2 = 4 m/s².\n3) v = a t = 12 m/s ; x = ½ a t² = 18 m."),
 ("Un solide S₁ (m₁ = 3 kg) glisse sans frottement sur une table horizontale ; il est relié par un fil inextensible, passant sur une poulie de masse négligeable, à un solide S₂ (m₂ = 1 kg) qui pend verticalement (g = 10 m/s²).\n1) Appliquer la R.F.D à chaque solide.\n2) Calculer l’accélération du système et la tension du fil.",
  "1) S₁ (axe horizontal) : T = m₁ a ; S₂ (axe vertical descendant) : m₂ g − T = m₂ a.\n2) En additionnant : m₂ g = (m₁ + m₂) a ⇒ a = 10/4 = 2,5 m/s² ; T = m₁ a = 7,5 N (inférieure au poids de S₂, 10 N)."),
 ("Une voiture de 1 000 kg roulant à 72 km/h freine et s’arrête sur 40 m (mouvement rectiligne uniformément retardé).\n1) Calculer la décélération.\n2) Intensité de la force de freinage supposée constante.\n3) Durée du freinage.",
  "1) v₀ = 20 m/s ; 0 − v₀² = 2 a d ⇒ a = −400/80 = −5 m/s².\n2) R.F.D sur l’axe du mouvement : −F = m a ⇒ F = 1 000 × 5 = 5 000 N.\n3) t = −v₀/a = 4 s."),
 ("Une personne de 60 kg est debout sur un pèse-personne dans un ascenseur (g = 10 m/s²). Calculer l’indication N du pèse-personne (réaction du plancher) dans les cas suivants :\na) l’ascenseur monte à vitesse constante ;\nb) il démarre vers le bas avec une accélération de 2 m/s² ;\nc) il s’arrête en descendant avec une décélération de 2 m/s².",
  "R.F.D sur l’axe vertical ascendant : N − m g = m a_z.\na) a_z = 0 ⇒ N = 600 N.\nb) a_z = −2 m/s² ⇒ N = 60 × 8 = 480 N.\nc) En descente qui ralentit, a⃗ est dirigé vers le haut : a_z = +2 m/s² ⇒ N = 60 × 12 = 720 N."),
],
_T + "II : Particule chargée dans un champ magnétique — force de Lorentz": [
 ("Un proton (m = 1,67 × 10⁻²⁷ kg ; q = 1,6 × 10⁻¹⁹ C) pénètre avec la vitesse V₀ = 10⁶ m/s perpendiculairement à un champ magnétique uniforme B = 0,2 T.\n1) Intensité de la force de Lorentz.\n2) Nature du mouvement ; rayon de la trajectoire.\n3) Période du mouvement.",
  "1) F = q V₀ B = 1,6 × 10⁻¹⁹ × 10⁶ × 0,2 = 3,2 × 10⁻¹⁴ N.\n2) Mouvement circulaire uniforme dans le plan perpendiculaire à B⃗ ; r = m V₀/(q B) = 1,67 × 10⁻²¹/3,2 × 10⁻²⁰ ≈ 5,2 × 10⁻² m.\n3) T = 2π m/(q B) ≈ 3,3 × 10⁻⁷ s."),
 ("Des électrons (m = 9,1 × 10⁻³¹ kg ; e = 1,6 × 10⁻¹⁹ C) partent sans vitesse de la cathode et sont accélérés par une tension U = 500 V. Ils pénètrent ensuite perpendiculairement dans un champ B = 2 × 10⁻³ T.\n1) Vitesse des électrons à la sortie de l’accélérateur.\n2) Rayon de leur trajectoire circulaire.\n3) Le travail de la force de Lorentz est-il nul ? Que peut-on dire de l’énergie cinétique ?",
  "1) ½ m V² = e U ⇒ V = √(2 e U/m) = √(2 × 1,6 × 10⁻¹⁹ × 500/9,1 × 10⁻³¹) ≈ 1,33 × 10⁷ m/s.\n2) r = m V/(e B) ≈ 9,1 × 10⁻³¹ × 1,33 × 10⁷/(3,2 × 10⁻²²) ≈ 3,8 × 10⁻² m.\n3) Oui : F⃗ ⊥ V⃗ à chaque instant ; l’énergie cinétique (et la valeur de la vitesse) reste constante."),
 ("Dans un spectrographe de masse, des ions ³⁹K⁺ et ⁴¹K⁺ (m ≈ A × 1,67 × 10⁻²⁷ kg ; q = 1,6 × 10⁻¹⁹ C) sont accélérés sous U = 2 000 V puis déviés par un champ B = 0,5 T ; ils décrivent un demi-cercle avant de frapper la plaque photographique.\n1) Exprimer le rayon r en fonction de m, U, q et B.\n2) Calculer r₁ et r₂.\n3) Distance entre les deux points d’impact.",
  "1) ½ m V₀² = q U et r = m V₀/(q B) ⇒ r = (1/B) √(2 m U/q).\n2) ³⁹K⁺ : r₁ = 2 × √(2 × 6,51 × 10⁻²⁶ × 2 000/1,6 × 10⁻¹⁹) ≈ 8,07 × 10⁻² m ; ⁴¹K⁺ : r₂ ≈ 8,27 × 10⁻² m.\n3) d = 2(r₂ − r₁) ≈ 4,1 × 10⁻³ m ≈ 4,1 mm."),
 ("Un électron de vitesse V₀ = 2 × 10⁷ m/s entre perpendiculairement dans une zone de champ magnétique uniforme B = 10⁻³ T, de largeur l = 2 cm (mₑ = 9,1 × 10⁻³¹ kg ; e = 1,6 × 10⁻¹⁹ C).\n1) Rayon de la trajectoire dans la zone de champ.\n2) Déviation angulaire α à la sortie de la zone.\n3) Nature du mouvement après la sortie.",
  "1) r = m V₀/(e B) = 9,1 × 10⁻³¹ × 2 × 10⁷/(1,6 × 10⁻²²) ≈ 0,114 m.\n2) sin α = l/r = 0,02/0,114 ≈ 0,176 ⇒ α ≈ 10,1°.\n3) Hors du champ la force est nulle (poids négligé) : mouvement rectiligne uniforme suivant la tangente au point de sortie."),
],
_T + "III : Pendule élastique (oscillateur harmonique libre)": [
 ("Un solide de masse m = 0,5 kg, fixé à un ressort horizontal de raideur k = 50 N/m, glisse sans frottement. On l’écarte de 3 cm de sa position d’équilibre et on le lâche sans vitesse à t = 0.\n1) Équation différentielle du mouvement.\n2) Pulsation propre, période propre et équation horaire x(t).\n3) Vitesse maximale et énergie mécanique.",
  "1) R.F.D sur l’axe : −k x = m x’’ ⇒ x’’ + (k/m) x = 0.\n2) ω₀ = √(50/0,5) = 10 rad/s ; T₀ = 2π/ω₀ ≈ 0,628 s. À t = 0, x = X_m = 0,03 m et v = 0 ⇒ φ = 0 : x = 0,03 cos(10 t).\n3) V_max = ω₀ X_m = 0,3 m/s ; Em = ½ k X_m² = ½ × 50 × 0,03² = 0,0225 J."),
 ("On suspend un solide de masse 200 g à un ressort vertical de raideur 40 N/m (g = 10 m/s²).\n1) Allongement du ressort à l’équilibre.\n2) On tire le solide de 2 cm vers le bas et on le lâche : montrer que le mouvement est rectiligne sinusoïdal et calculer sa période.",
  "1) m g = k Δl ⇒ Δl = 0,2 × 10/40 = 0,05 m = 5 cm.\n2) R.F.D (origine à l’équilibre, axe vers le bas) : m g − k(Δl + x) = m x’’ ⇒ x’’ + (k/m) x = 0 : mouvement rectiligne sinusoïdal d’amplitude 2 cm ; T₀ = 2π √(m/k) = 2π √(0,2/40) ≈ 0,444 s."),
 ("Un pendule élastique horizontal (m = 200 g ; k = 20 N/m) est à sa position d’équilibre ; à t = 0 on lui communique la vitesse v₀ = 0,5 m/s dans le sens positif.\n1) Pulsation propre.\n2) Amplitude du mouvement.\n3) Équation horaire x(t).",
  "1) ω₀ = √(20/0,2) = 10 rad/s.\n2) Au passage par l’équilibre v = V_max = ω₀ X_m ⇒ X_m = 0,5/10 = 0,05 m.\n3) x = 0,05 cos(10 t + φ) ; x(0) = 0 ⇒ cos φ = 0 ; v(0) = −0,5 sin φ > 0 ⇒ sin φ < 0 ⇒ φ = −π/2 : x = 0,05 cos(10 t − π/2)."),
 ("On mesure la durée de 20 oscillations d’un pendule élastique de masse m = 100 g : on trouve 12,56 s.\n1) Période propre et pulsation propre.\n2) Raideur du ressort.\n3) Période si l’on remplace le solide par un solide de 400 g.",
  "1) T₀ = 12,56/20 = 0,628 s ; ω₀ = 2π/T₀ = 10 rad/s.\n2) k = m ω₀² = 0,1 × 100 = 10 N/m.\n3) T’ = 2π √(0,4/10) ≈ 1,257 s = 2 T₀ (la période est proportionnelle à √m)."),
],
_T + "IV : Force de Laplace": [
 ("Une tige conductrice horizontale est suspendue par deux fils légers ; une portion de longueur l = 5 cm est placée dans un champ magnétique horizontal B = 0,2 T perpendiculaire à la tige. La tige a une masse m = 10 g et elle est parcourue par I = 5 A (g = 10 N/kg).\n1) Caractéristiques de la force de Laplace.\n2) Angle dont les fils s’écartent de la verticale à l’équilibre.",
  "1) Point d’application : milieu de la portion dans le champ ; direction horizontale, perpendiculaire à la tige et à B⃗ ; sens donné par la règle de la main droite ; F = I l B = 5 × 0,05 × 0,2 = 0,05 N.\n2) Équilibre sous P⃗, F⃗ et les tensions : tan θ = F/P = 0,05/0,1 = 0,5 ⇒ θ ≈ 26,6°."),
 ("Une tige de masse 20 g et de longueur l = 10 cm repose sur deux rails parallèles inclinés de 30° sur l’horizontale ; elle est parcourue par un courant I et placée dans un champ uniforme B = 0,5 T perpendiculaire au plan des rails. On néglige les frottements (g = 10 N/kg).\nQuelle intensité I faut-il pour que la tige reste en équilibre ? Préciser le sens de la force de Laplace.",
  "La force de Laplace est parallèle aux rails ; elle doit être dirigée vers le haut de la pente et compenser la composante du poids : I l B = m g sin 30° ⇒ I = 0,02 × 10 × 0,5/(0,1 × 0,5) = 2 A."),
 ("Un conducteur rectiligne de longueur 20 cm, parcouru par un courant de 3 A, est placé dans un champ magnétique uniforme de 0,4 T.\nCalculer l’intensité de la force de Laplace lorsque le conducteur fait avec B⃗ un angle de : a) 90° ; b) 60° ; c) 0°.",
  "F = I l B sin α : a) F = 3 × 0,2 × 0,4 = 0,24 N ; b) F = 0,24 × sin 60° ≈ 0,21 N ; c) F = 0 (conducteur parallèle au champ)."),
 ("Le cadre rectangulaire d’un moteur comporte N = 100 spires ; ses côtés actifs, de longueur l = 5 cm, sont placés dans un champ magnétique radial B = 0,2 T ; la largeur du cadre est d = 4 cm et il est parcouru par I = 1 A.\n1) Intensité de la force de Laplace sur chaque côté actif.\n2) Moment du couple moteur.\n3) Rôle du commutateur.",
  "1) F = N I l B = 100 × 1 × 0,05 × 0,2 = 1 N sur chaque côté (forces opposées).\n2) Les deux forces forment un couple de moment M = F × d = 1 × 0,04 = 0,04 N·m.\n3) Il inverse le courant à chaque demi-tour pour que le couple garde le même sens et que la rotation continue."),
],
_T + "V : Induction électromagnétique": [
 ("Une bobine de 500 spires de surface 10 cm², de résistance totale (avec le circuit) 10 Ω, est placée dans un champ uniforme B = 0,2 T parallèle à son axe. On annule le champ en 0,05 s.\n1) Variation du flux.\n2) f.é.m. induite moyenne et intensité du courant induit.\n3) Quantité d’électricité induite.",
  "1) Φ₁ = N B S = 500 × 0,2 × 10⁻³ = 0,1 Wb ; Φ₂ = 0 ⇒ ΔΦ = −0,1 Wb.\n2) e_m = −ΔΦ/Δt = 0,1/0,05 = 2 V ; i = e/R = 0,2 A.\n3) Q = |ΔΦ|/R = 0,01 C (= i Δt)."),
 ("Une tige conductrice de longueur l = 10 cm se déplace à vitesse constante v = 2 m/s sur deux rails horizontaux reliés par un résistor ; le circuit, de résistance totale R = 0,5 Ω, est placé dans un champ vertical uniforme B = 0,5 T.\n1) Exprimer la variation de surface du circuit, puis la f.é.m. induite.\n2) Intensité du courant induit.\n3) Caractéristiques de la force de Laplace subie par la tige ; conclure avec la loi de Lenz.",
  "1) Pendant dt la surface varie de dS = l v dt ⇒ |e| = |dΦ/dt| = B l v = 0,5 × 0,1 × 2 = 0,1 V.\n2) i = |e|/R = 0,2 A.\n3) F = i l B = 0,2 × 0,1 × 0,5 = 0,01 N, horizontale, de sens opposé à la vitesse : elle s’oppose au mouvement qui crée le courant (loi de Lenz)."),
 ("Une bobine plate de 100 spires de surface 100 cm² tourne à 10 tours par seconde dans un champ uniforme B = 0,05 T perpendiculaire à son axe de rotation.\n1) Expression du flux Φ(t) (à t = 0 le champ est perpendiculaire au plan de la bobine).\n2) Expression de la f.é.m. induite ; valeur maximale et valeur efficace.",
  "1) ω = 2π × 10 ≈ 62,8 rad/s ; Φ = N B S cos ω t = 100 × 0,05 × 0,01 cos(62,8 t) = 0,05 cos(62,8 t) (Wb).\n2) e = −dΦ/dt = N B S ω sin ω t ; E_m = 0,05 × 62,8 ≈ 3,14 V ; E = E_m/√2 ≈ 2,22 V."),
 ("On approche le pôle nord d’un aimant de la face d’une bobine fermée sur un microampèremètre, puis on l’éloigne.\n1) Quelle face (nord ou sud) la bobine présente-t-elle à l’aimant dans chaque cas ? Justifier par la loi de Lenz.\n2) Y a-t-il attraction ou répulsion ?\n3) Que se passe-t-il si l’aimant reste immobile ?",
  "1) À l’approche le flux augmente : le courant induit crée une face nord face à l’aimant ; à l’éloignement le flux diminue : la bobine présente une face sud.\n2) Approche : répulsion (deux faces nord) ; éloignement : attraction. Dans les deux cas la bobine s’oppose au mouvement de l’aimant.\n3) Le flux ne varie pas : pas de courant induit."),
],
_T + "VI : Auto-induction et circuit RL": [
 ("Un solénoïde de longueur 50 cm et de rayon 2 cm comporte 1 000 spires (μ₀ = 4π × 10⁻⁷ SI).\n1) Calculer son inductance.\n2) Énergie magnétique emmagasinée lorsqu’il est parcouru par un courant de 2 A.",
  "1) L = μ₀ N² π R²/l = 4π × 10⁻⁷ × 10⁶ × π × 4 × 10⁻⁴/0,5 ≈ 3,16 × 10⁻³ H.\n2) E = ½ L i² = ½ × 3,16 × 10⁻³ × 4 ≈ 6,3 × 10⁻³ J."),
 ("Une bobine idéale (L = 0,1 H ; r = 0) est traversée par un courant qui croît linéairement de 0 à 0,5 A en 10 ms puis reste constant.\n1) Tension aux bornes de la bobine pendant chaque phase.\n2) Valeur de la f.é.m. d’auto-induction pendant la première phase ; interpréter son signe.",
  "1) Phase 1 : u = L di/dt = 0,1 × 0,5/0,01 = 5 V ; phase 2 : di/dt = 0 ⇒ u = 0.\n2) e = −L di/dt = −5 V : elle s’oppose à l’augmentation du courant (loi de Lenz)."),
 ("Un dipôle RL (L = 0,2 H ; résistance totale R_T = 100 Ω) est soumis à une tension E = 12 V à t = 0.\n1) Constante de temps et intensité en régime permanent.\n2) À quelle date l’intensité atteint-elle la moitié de sa valeur finale ?",
  "1) τ = L/R_T = 2 × 10⁻³ s = 2 ms ; I_P = E/R_T = 0,12 A.\n2) I_P/2 = I_P(1 − e^(−t/τ)) ⇒ e^(−t/τ) = ½ ⇒ t = τ ln 2 ≈ 1,39 ms."),
 ("Dans le circuit précédent, le régime permanent étant atteint (I₀ = 0,12 A), on supprime le générateur à t = 0 (le circuit reste fermé sur R_T).\n1) Expression de i(t) ; valeur à t = 2τ.\n2) Énergie dissipée par effet Joule pendant toute la rupture.",
  "1) i = I₀ e^(−t/τ) ; i(2τ) = 0,12 e⁻² ≈ 1,6 × 10⁻² A.\n2) Toute l’énergie magnétique est dissipée : W = ½ L I₀² = ½ × 0,2 × 0,12² = 1,44 × 10⁻³ J."),
],
_T + "VII : Condensateur et circuit RC": [
 ("Un condensateur de 470 μF, initialement déchargé, est chargé à travers R = 1 kΩ par un générateur de f.é.m. E = 10 V.\n1) Constante de temps.\n2) Intensité du courant à t = 0.\n3) Tension aux bornes du condensateur à t = 1 s.",
  "1) τ = R C = 10³ × 470 × 10⁻⁶ = 0,47 s.\n2) À t = 0, u_C = 0 ⇒ i₀ = E/R = 10 mA.\n3) u_C = E(1 − e^(−t/τ)) = 10(1 − e^(−1/0,47)) ≈ 8,8 V."),
 ("Un condensateur de 10 μF chargé sous 12 V se décharge dans un résistor de 100 kΩ.\n1) Énergie initialement emmagasinée.\n2) Expression de u_C(t) ; date à laquelle u_C = 6 V.\n3) Que devient l’énergie du condensateur ?",
  "1) E = ½ C U² = ½ × 10⁻⁵ × 144 = 7,2 × 10⁻⁴ J.\n2) τ = R C = 1 s ; u_C = 12 e^(−t) ; u_C = 6 V ⇒ t = τ ln 2 ≈ 0,69 s.\n3) Elle est dissipée par effet Joule dans le résistor."),
 ("Lors de la charge d’un condensateur à travers un résistor R = 2 kΩ, la tangente à l’origine de la courbe u_C(t) coupe l’asymptote u_C = E à t = 20 ms.\n1) Que représente cette date ?\n2) En déduire la capacité C.\n3) Au bout de combien de temps la charge est-elle pratiquement terminée ?",
  "1) La constante de temps τ = R C = 20 ms.\n2) C = τ/R = 0,02/2 000 = 10⁻⁵ F = 10 μF.\n3) Après environ 5τ = 100 ms."),
 ("On charge un condensateur de 100 μF, initialement déchargé, avec un générateur de courant constant I = 0,2 mA.\n1) Charge et tension au bout de 5 s.\n2) Énergie emmagasinée à cet instant.\n3) La tension de claquage est 25 V : au bout de combien de temps faut-il arrêter la charge ?",
  "1) q = I t = 0,2 × 10⁻³ × 5 = 10⁻³ C ; u = q/C = 10 V.\n2) E = ½ C u² = ½ × 10⁻⁴ × 100 = 5 × 10⁻³ J.\n3) q_max = C × 25 = 2,5 × 10⁻³ C ⇒ t = q_max/I = 12,5 s."),
],
_T + "VIII : Oscillations électriques libres (LC et RLC)": [
 ("Un circuit LC est formé d’un condensateur de 1 μF et d’une bobine idéale de 40 mH.\nCalculer la pulsation propre, la période propre et la fréquence propre des oscillations.",
  "ω₀ = 1/√(L C) = 1/√(4 × 10⁻⁸) = 5 000 rad/s ; T₀ = 2π/ω₀ ≈ 1,26 ms ; N₀ = 1/T₀ ≈ 796 Hz."),
 ("Le condensateur du circuit précédent est chargé sous U₀ = 6 V, puis relié à la bobine à t = 0.\n1) Charge maximale et expression de q(t).\n2) Intensité maximale du courant et énergie totale de l’oscillateur.",
  "1) Q_m = C U₀ = 6 × 10⁻⁶ C ; q(0) = Q_m et i(0) = 0 ⇒ q = 6 × 10⁻⁶ cos(5 000 t).\n2) I_m = ω₀ Q_m = 0,03 A ; E = ½ C U₀² = ½ × 10⁻⁶ × 36 = 1,8 × 10⁻⁵ J (= ½ L I_m²)."),
 ("On veut réaliser un oscillateur LC de fréquence propre 1 000 Hz avec un condensateur de 0,25 μF.\nQuelle inductance doit avoir la bobine ?",
  "N₀ = 1/(2π √(L C)) ⇒ L = 1/(4π² N₀² C) = 1/(4π² × 10⁶ × 2,5 × 10⁻⁷) ≈ 0,101 H."),
 ("Un condensateur de 2 μF chargé sous 10 V est relié à une bobine (L = 0,5 H) de résistance r. Après quelques oscillations, la tension maximale aux bornes du condensateur n’est plus que de 6 V.\n1) Énergie initiale et énergie à cet instant (à un maximum de u_C, i = 0).\n2) Que devient l’énergie perdue ?\n3) Calculer la résistance critique du circuit.",
  "1) E₀ = ½ C U₀² = ½ × 2 × 10⁻⁶ × 100 = 10⁻⁴ J ; E₁ = ½ × 2 × 10⁻⁶ × 36 = 3,6 × 10⁻⁵ J.\n2) 6,4 × 10⁻⁵ J ont été dissipés par effet Joule dans la résistance : c’est l’amortissement.\n3) R_C = 2 √(L/C) = 2 √(0,5/2 × 10⁻⁶) = 1 000 Ω."),
],
_T + "IX : Oscillations électriques forcées — circuit RLC en régime sinusoïdal": [
 ("Un circuit RLC série (R = 40 Ω ; L = 0,1 H ; C = 50 μF) est alimenté sous une tension efficace U = 220 V de fréquence 50 Hz.\n1) Impédances de la bobine et du condensateur.\n2) Impédance du circuit et intensité efficace.\n3) Déphasage de u par rapport à i. Le circuit est-il inductif ou capacitif ?",
  "1) ω = 100π ≈ 314 rad/s ; Z_L = L ω ≈ 31,4 Ω ; Z_C = 1/(C ω) ≈ 63,7 Ω.\n2) Z = √(40² + (31,4 − 63,7)²) ≈ 51,4 Ω ; I = U/Z ≈ 4,28 A.\n3) tan φ = (31,4 − 63,7)/40 ≈ −0,81 ⇒ φ ≈ −0,68 rad (≈ −39°) : circuit capacitif (u en retard sur i)."),
 ("Un circuit RLC série (R = 10 Ω ; L = 0,1 H ; C = 10 μF) est alimenté sous U = 5 V efficaces, de fréquence variable.\n1) Fréquence de résonance.\n2) Intensité efficace à la résonance.\n3) Facteur de qualité et tension efficace aux bornes du condensateur à la résonance. Commenter.",
  "1) ω₀ = 1/√(L C) = 1 000 rad/s ⇒ N₀ = ω₀/2π ≈ 159 Hz.\n2) Z = R ⇒ I₀ = U/R = 0,5 A.\n3) Q = L ω₀/R = 100/10 = 10 ; U_C = Q U = 50 V : dix fois la tension du générateur (surtension)."),
 ("Sur l’écran d’un oscilloscope on observe u(t) (voie 1) et u_R(t) (voie 2). La période occupe 10 divisions et le décalage entre les deux courbes 1 division (balayage 1 ms/div) ; u_R atteint son maximum après u.\n1) Période et fréquence.\n2) Déphasage entre u et i. Lequel est en avance ?",
  "1) T = 10 ms ; N = 100 Hz.\n2) |φ| = 2π Δt/T = 2π × 1/10 ≈ 0,63 rad (36°) ; u atteint son maximum le premier : u est en avance sur i (circuit inductif)."),
 ("Une bobine est alimentée sous une tension continue de 12 V : elle est traversée par 0,6 A. Sous une tension alternative de 12 V efficaces et de fréquence 50 Hz, elle est traversée par 0,3 A efficaces.\nCalculer sa résistance r, son impédance Z et son inductance L.",
  "En continu la bobine se comporte comme un conducteur ohmique : r = 12/0,6 = 20 Ω. En alternatif : Z = 12/0,3 = 40 Ω = √(r² + (Lω)²) ⇒ Lω = √(1 600 − 400) ≈ 34,6 Ω ⇒ L = 34,6/(100π) ≈ 0,11 H."),
],
_T + "X : Propagation d’un mouvement vibratoire (milieu unidimensionnel)": [
 ("L’extrémité S d’une corde vibre à 100 Hz avec une amplitude de 3 mm : y_S = 3 × 10⁻³ cos(200π t). La célérité des ondes est 20 m/s et il n’y a pas de réflexion.\n1) Longueur d’onde.\n2) Équation du mouvement d’un point M situé à 0,5 m de S. Comparer avec S.\n3) Comment vibre un point situé à 0,35 m de S par rapport à S ?",
  "1) λ = V/N = 0,2 m.\n2) y_M = 3 × 10⁻³ cos(200π t − 2π × 0,5/0,2) = 3 × 10⁻³ cos(200π t − 5π) = −3 × 10⁻³ cos(200π t), pour t ≥ 0,025 s : M vibre en opposition de phase avec S (0,5 m = 2,5 λ).\n3) 0,35 m = 1,75 λ = 7λ/4 : quadrature de phase."),
 ("Une corde de longueur 2,5 m et de masse 25 g est tendue par une force de 10 N ; une lame vibrante fait vibrer son extrémité à 50 Hz.\n1) Masse linéique et célérité des ondes.\n2) Longueur d’onde.",
  "1) μ = 0,025/2,5 = 0,01 kg/m ; V = √(F/μ) = √(1 000) ≈ 31,6 m/s.\n2) λ = V/N ≈ 0,63 m."),
 ("Un disque portant une seule tache tourne à 30 tours par seconde. On l’éclaire avec un stroboscope de fréquence N’ réglable.\n1) Pour quelles fréquences N’ ≤ 30 Hz voit-on une tache immobile ? Quelle est la plus grande ?\n2) Qu’observe-t-on pour N’ = 60 Hz ? pour N’ = 29 Hz ?",
  "1) Immobilité si N = k N’ : N’ = 30 Hz, 15 Hz, 10 Hz, 7,5 Hz… ; la plus grande est 30 Hz (= N).\n2) N’ = 60 Hz = 2N : deux taches immobiles diamétralement opposées. N’ = 29 Hz : N légèrement supérieur à N’ : la tache semble tourner lentement dans le sens réel, à 1 tour par seconde."),
 ("Le front d’un ébranlement transversal créé à l’extrémité d’une longue corde atteint un point situé à 3 m de la source au bout de 0,15 s. L’ébranlement dure 0,01 s.\n1) Célérité de l’ébranlement.\n2) Longueur de la portion de corde déformée à un instant donné.\n3) Cette propagation transporte-t-elle de la matière ?",
  "1) V = 3/0,15 = 20 m/s.\n2) l = V × θ = 20 × 0,01 = 0,2 m.\n3) Non : chaque point vibre sur place ; seule l’énergie se propage."),
],
_T + "XI : Interférences mécaniques à la surface d’un liquide": [
 ("Deux pointes S₁ et S₂ frappent en phase la surface de l’eau à 25 Hz ; la célérité des ondes est 0,5 m/s.\n1) Longueur d’onde.\n2) Comment vibrent les points M (d₁ = 7 cm ; d₂ = 12 cm) et N (d₁ = 8 cm ; d₂ = 12 cm) ?",
  "1) λ = V/N = 0,02 m = 2 cm.\n2) M : δ = 5 cm = 2,5 λ = (2 × 2 + 1) λ/2 : M est immobile. N : δ = 4 cm = 2 λ : amplitude maximale."),
 ("Pour S₁S₂ = 7 cm et λ = 2 cm, déterminer le nombre de franges d’amplitude maximale et le nombre de franges d’amplitude nulle qui coupent le segment S₁S₂.",
  "Maximum : −7 < k λ < 7 ⇒ −3,5 < k < 3,5 ⇒ k = −3 … 3 : 7 franges (la médiatrice et 6 hyperboles).\nAmplitude nulle : −7 < (2k + 1) λ/2 < 7 ⇒ −4 < k < 3 ⇒ k = −3 … 2 : 6 franges."),
 ("Sur le segment S₁S₂, deux points immobiles consécutifs sont distants de 4 mm ; la fréquence des vibrations est 50 Hz.\nCalculer la longueur d’onde et la célérité des ondes.",
  "Les franges consécutives de même nature sont distantes de λ/2 sur S₁S₂ : λ/2 = 4 mm ⇒ λ = 8 mm ; V = λ N = 0,008 × 50 = 0,4 m/s."),
 ("Les deux sources vibrent avec la même amplitude a = 2 mm ; λ = 1 cm. Calculer l’amplitude de vibration d’un point M tel que d₂ − d₁ = 0,25 cm.",
  "A = 2a |cos(π δ/λ)| = 4 × |cos(π × 0,25)| = 4 × 0,707 ≈ 2,8 mm."),
],
_T + "XII : Interférences lumineuses (fentes de Young)": [
 ("Dans une expérience de Young, a = 0,5 mm et D = 1,5 m. On mesure 18 mm pour 10 interfranges.\nCalculer l’interfrange et la longueur d’onde de la lumière utilisée.",
  "i = 18/10 = 1,8 mm ; λ = i a/D = 1,8 × 10⁻³ × 0,5 × 10⁻³/1,5 = 6 × 10⁻⁷ m = 0,6 μm."),
 ("On éclaire les fentes (a = 1 mm ; D = 2 m) avec une lumière de longueur d’onde 500 nm.\n1) Interfrange.\n2) Nature des points d’abscisses x = 4,5 mm et x = 6 mm.",
  "1) i = λ D/a = 5 × 10⁻⁷ × 2/10⁻³ = 10⁻³ m = 1 mm.\n2) x = 4,5 mm : p = x/i = 4,5 (demi-entier) : frange sombre. x = 6 mm : p = 6 : frange brillante d’ordre 6."),
 ("On éclaire le dispositif (a = 1 mm ; D = 2 m) en lumière blanche (0,4 μm ≤ λ ≤ 0,8 μm). Quelles radiations donnent une frange brillante au point d’abscisse x = 3 mm ?",
  "Frange brillante : a x/D = k λ ⇒ λ = a x/(k D) = 1,5 × 10⁻⁶/k (m). k = 2 : 0,75 μm ; k = 3 : 0,5 μm ; k = 1 (1,5 μm) et k ≥ 4 (≤ 0,375 μm) sont hors du visible. Deux radiations : 0,75 μm et 0,5 μm."),
 ("Les fentes (a = 1 mm ; D = 1 m) sont éclairées simultanément par deux radiations λ₁ = 0,64 μm et λ₂ = 0,48 μm.\nÀ quelle distance de la frange centrale observe-t-on la première coïncidence de franges brillantes ?",
  "k₁ λ₁ = k₂ λ₂ ⇒ k₁/k₂ = 0,48/0,64 = 3/4 ⇒ k₁ = 3 et k₂ = 4. x = 3 λ₁ D/a = 3 × 0,64 × 10⁻⁶ × 1/10⁻³ = 1,92 × 10⁻³ m ≈ 1,9 mm."),
],
_T + "XIII : Niveaux d’énergie de l’atome d’hydrogène": [
 ("Les niveaux d’énergie de l’atome d’hydrogène sont Eₙ = −13,6/n² (eV) ; h = 6,62 × 10⁻³⁴ J·s ; c = 3 × 10⁸ m/s ; 1 eV = 1,6 × 10⁻¹⁹ J.\nCalculer l’énergie et la longueur d’onde du photon émis lors de la transition n = 4 → n = 2. À quelle série appartient cette raie ?",
  "ΔE = E₄ − E₂ = −0,85 + 3,4 = 2,55 eV = 4,08 × 10⁻¹⁹ J ; λ = h c/ΔE ≈ 4,87 × 10⁻⁷ m = 487 nm (visible, série de Balmer)."),
 ("Calculer les longueurs d’onde limites de la série de Lyman (plus courte : n = ∞ → 1 ; plus longue : n = 2 → 1). Dans quel domaine se trouvent ces raies ?",
  "Plus courte : ΔE = 13,6 eV ⇒ λ = h c/ΔE ≈ 9,13 × 10⁻⁸ m = 91,3 nm. Plus longue : ΔE = 10,2 eV ⇒ λ ≈ 1,22 × 10⁻⁷ m = 122 nm. Domaine ultraviolet."),
 ("Un atome d’hydrogène dans l’état fondamental absorbe un photon de 12,09 eV.\n1) Sur quel niveau passe-t-il ?\n2) Combien de raies différentes peut-il émettre en revenant à l’état fondamental ? Les citer.\n3) Calculer la longueur d’onde de la raie 3 → 2 avec la relation 1/λ = R_H (1/p² − 1/n²) (R_H = 1,09 × 10⁷ m⁻¹).",
  "1) E = −13,6 + 12,09 = −1,51 eV = E₃ : niveau n = 3.\n2) Trois raies : 3 → 1, 3 → 2 et 2 → 1.\n3) 1/λ = 1,09 × 10⁷ (1/4 − 1/9) ≈ 1,51 × 10⁶ m⁻¹ ⇒ λ ≈ 661 nm (rouge)."),
 ("Un atome d’hydrogène est sur le niveau n = 2.\n1) Quelle énergie minimale faut-il lui fournir pour l’ioniser ?\n2) Il reçoit un photon de 5 eV : que se passe-t-il ? Énergie cinétique de l’électron libéré.\n3) Reçoit-il un photon de 2 eV ?",
  "1) E_ion = 0 − E₂ = 3,4 eV.\n2) 5 eV > 3,4 eV : l’atome est ionisé ; Ec = 5 − 3,4 = 1,6 eV.\n3) −3,4 + 2 = −1,4 eV ne correspond à aucun niveau (E₃ = −1,51 eV ; E₄ = −0,85 eV) et l’énergie est insuffisante pour l’ionisation : le photon n’est pas absorbé."),
],
_T + "XIV : Effet photoélectrique": [
 ("La longueur d’onde seuil du potassium est λ₀ = 540 nm (h = 6,62 × 10⁻³⁴ J·s ; c = 3 × 10⁸ m/s ; e = 1,6 × 10⁻¹⁹ C ; mₑ = 9,1 × 10⁻³¹ kg). On l’éclaire avec λ = 400 nm.\n1) Travail d’extraction en eV.\n2) Énergie cinétique maximale des électrons et potentiel d’arrêt.\n3) Vitesse maximale des électrons émis.",
  "1) W₀ = h c/λ₀ ≈ 3,68 × 10⁻¹⁹ J ≈ 2,30 eV.\n2) E = h c/λ ≈ 3,10 eV ; Ec_max = 3,10 − 2,30 ≈ 0,80 eV ; U₀ ≈ 0,80 V.\n3) v_max = √(2 Ec_max/m) ≈ √(2 × 1,29 × 10⁻¹⁹/9,1 × 10⁻³¹) ≈ 5,3 × 10⁵ m/s."),
 ("Pour une cellule photoélectrique, on mesure le potentiel d’arrêt pour deux fréquences : ν₁ = 6 × 10¹⁴ Hz ⇒ U₀₁ = 0,58 V ; ν₂ = 8 × 10¹⁴ Hz ⇒ U₀₂ = 1,41 V (e = 1,6 × 10⁻¹⁹ C).\n1) Montrer que U₀ = (h/e)(ν − ν₀).\n2) En déduire une valeur de la constante de Planck et la fréquence seuil.",
  "1) h ν = W₀ + Ec_max et Ec_max = e U₀ ⇒ U₀ = (h/e) ν − h ν₀/e.\n2) h/e = (1,41 − 0,58)/(2 × 10¹⁴) = 4,15 × 10⁻¹⁵ V·s ⇒ h ≈ 6,64 × 10⁻³⁴ J·s. ν₀ = ν₁ − U₀₁/(h/e) = 6 × 10¹⁴ − 0,58/4,15 × 10⁻¹⁵ ≈ 4,6 × 10¹⁴ Hz."),
 ("Une cellule éclairée par une lumière de longueur d’onde 500 nm et de puissance P = 1 mW débite un courant de saturation I_s = 2 μA (h = 6,62 × 10⁻³⁴ J·s ; c = 3 × 10⁸ m/s ; e = 1,6 × 10⁻¹⁹ C).\n1) Nombre d’électrons émis par seconde.\n2) Nombre de photons reçus par seconde.\n3) Rendement quantique de la cellule.",
  "1) n’ = I_s/e = 2 × 10⁻⁶/1,6 × 10⁻¹⁹ = 1,25 × 10¹³ électrons/s.\n2) n = P λ/(h c) = 10⁻³ × 5 × 10⁻⁷/(1,986 × 10⁻²⁵) ≈ 2,5 × 10¹⁵ photons/s.\n3) r = n’/n ≈ 5 × 10⁻³ = 0,5 %."),
 ("Une lame de zinc (λ₀ = 370 nm) est éclairée par un rayonnement ultraviolet de longueur d’onde 250 nm (h = 6,62 × 10⁻³⁴ J·s ; c = 3 × 10⁸ m/s ; e = 1,6 × 10⁻¹⁹ C).\n1) Y a-t-il effet photoélectrique ? Justifier.\n2) Travail d’extraction et énergie des photons (en eV).\n3) Potentiel d’arrêt.",
  "1) Oui : λ = 250 nm < λ₀ = 370 nm.\n2) W₀ = h c/λ₀ ≈ 3,35 eV ; E = h c/λ ≈ 4,97 eV.\n3) e U₀ = E − W₀ ≈ 1,61 eV ⇒ U₀ ≈ 1,61 V."),
],
_T + "XV : Réactions nucléaires": [
 ("Le radium 226 subit une désintégration α : ²²⁶₈₈Ra → ²²²₈₆Rn + ⁴₂He. Masses : m(Ra) = 225,9771 u ; m(Rn) = 221,9703 u ; m(He) = 4,0015 u ; 1 u = 931,5 MeV/c².\n1) Vérifier les lois de conservation.\n2) Énergie libérée par une désintégration.",
  "1) A : 226 = 222 + 4 ; Z : 88 = 86 + 2.\n2) Δm = 225,9771 − 221,9703 − 4,0015 = 0,0053 u ⇒ E = 0,0053 × 931,5 ≈ 4,94 MeV."),
 ("Réaction de fusion : ²₁H + ³₁H → ⁴₂He + ¹₀n. Masses : m(²H) = 2,01355 u ; m(³H) = 3,01550 u ; m(⁴He) = 4,00150 u ; m(n) = 1,00866 u ; 1 u = 931,5 MeV/c².\n1) Calculer la perte de masse.\n2) Énergie libérée par une réaction (en MeV).",
  "1) Δm = (2,01355 + 3,01550) − (4,00150 + 1,00866) = 0,01889 u.\n2) E = 0,01889 × 931,5 ≈ 17,6 MeV."),
 ("Calculer l’énergie de liaison et l’énergie de liaison par nucléon du noyau d’hélium ⁴₂He (m = 4,0015 u ; m_p = 1,007276 u ; m_n = 1,008665 u ; 1 u = 931,5 MeV/c²). Comparer avec le deutérium (1,16 MeV/nucléon).",
  "Δm = 2 × 1,007276 + 2 × 1,008665 − 4,0015 ≈ 0,03038 u ; E_l ≈ 0,03038 × 931,5 ≈ 28,3 MeV ; E_l/A ≈ 7,08 MeV/nucléon : le noyau d’hélium est beaucoup plus stable que le deutérium."),
 ("Un échantillon contient m₀ = 1 μg d’iode 131 (T = 8 jours ; N_A = 6,02 × 10²³ mol⁻¹).\n1) Nombre initial de noyaux.\n2) Constante radioactive et activité initiale.\n3) Activité au bout de 16 jours.",
  "1) N₀ = (10⁻⁶/131) × 6,02 × 10²³ ≈ 4,6 × 10¹⁵ noyaux.\n2) λ = ln 2/T = 0,693/(8 × 86 400) ≈ 1,0 × 10⁻⁶ s⁻¹ ; A₀ = λ N₀ ≈ 4,6 × 10⁹ Bq.\n3) 16 jours = 2T ⇒ A = A₀/4 ≈ 1,15 × 10⁹ Bq."),
],
}


def _topic(t):
    return t.split(" : ", 1)[1] if " : " in t else t


def _apply_extra(series, extra):
    by_topic = {_topic(t): items for t, items in extra.items()}
    for t in list(series):
        items = by_topic.get(_topic(t))
        if not items:
            continue
        lst = series[t]
        i = next((j for j, e in enumerate(lst) if e["k"] == "int"), len(lst))
        series[t] = lst[:i] + [dict(k="extra", src="", q=q, a=a) for q, a in items] + lst[i:]


_apply_extra(SERIES, EXTRA)
