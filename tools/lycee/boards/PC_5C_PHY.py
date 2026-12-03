# سبورة كاملة لكل درس من صفحات كتاب الفيزياء 5C: الدرس كاملًا + رسوم في مكانها + تطبيقات بحلولها
BOARDS = {}

BOARDS["Physique – Chapitre I : Notion de force et étalonnage d’un ressort"] = [
 {"h": "Situation de départ", "lines": ["Un footballeur arrête le ballon avec le pied, une main écrase une bouteille vide. Qu’ont en commun ces actions ?"]},
 {"h": "I. Effets d’une force", "lines": [
  "Une force n’est pas visible, on constate ses effets.",
  "Effets dynamiques : elle met en mouvement, accélère, ralentit, arrête ou dévie un corps (changement de la valeur, de la direction ou du sens de la vitesse).",
  "Effet statique : elle déforme un corps (bouteille écrasée, ressort allongé)."]},
 {"h": "II. Caractéristiques et représentation", "lines": [
  "Une force est représentée par un vecteur F⃗ ayant quatre caractéristiques :",
  "le point d’application ; la direction (droite d’action) ; le sens ; l’intensité (norme), en newton (N).",
  "La longueur de la flèche est proportionnelle à l’intensité selon une échelle choisie ; F sans flèche désigne seulement l’intensité.",
  "L’intensité se mesure avec un dynamomètre."],
  "fig": {"page": 11, "rect": [0.58, 0.63, 0.98, 0.79], "caption": "Les quatre caractéristiques d’une force"}},
 {"h": "III. Décomposition et composition", "lines": [
  "Dans un repère (O, i⃗, j⃗) : F⃗ = Fx i⃗ + Fy j⃗ avec Fx = F cos α et Fy = F sin α.",
  "Résultante de deux forces concourantes : R⃗ = F⃗₁ + F⃗₂ (règle du parallélogramme) ; R = √(F₁² + F₂² + 2F₁F₂ cos α).",
  "Même sens (α = 0) : R = F₁ + F₂ ; sens opposés (α = π) : R = |F₁ − F₂| ; perpendiculaires : R = √(F₁² + F₂²).",
  "Deux forces parallèles de même sens : R = F₁ + F₂, appliquée en C entre A et B tel que F₁·AC = F₂·CB."],
  "fig": {"page": 13, "rect": [0.55, 0.11, 0.89, 0.41], "caption": "Résultante de deux forces : cas particuliers"}},
 {"h": "IV. Étalonnage d’un ressort : loi de Hooke", "lines": [
  "On accroche des masses connues au ressort et on mesure l’allongement Δl = l − l₀.",
  "La courbe T = f(Δl) est une droite passant par l’origine : T = k·Δl (loi de Hooke).",
  "k : constante de raideur, en N·m⁻¹ ; k = ΔT/Δl (coefficient directeur de la droite).",
  "Dynamomètre : ressort étalonné muni d’un crochet et d’une graduation ; on vérifie le zéro et on lit la valeur face à l’index."],
  "fig": {"page": 15, "rect": [0.63, 0.14, 0.94, 0.38], "caption": "Courbe T = f(Δl) : une droite passant par l’origine"}},
 {"h": "À retenir", "lines": [
  "Force : point d’application, direction, sens, intensité (N).",
  "Fx = F cos α ; Fy = F sin α ; R = √(F₁² + F₂² + 2F₁F₂ cos α).",
  "Loi de Hooke : T = k·Δl."]},
 {"h": "Application 1", "lines": [
  "Un ressort s’allonge de 5 cm sous une force de 10 N. Calculer son allongement sous 35 N, puis la force qui l’allonge de 12,5 cm.",
  "Solution : k = 10/0,05 = 200 N·m⁻¹ ; x = 35/200 = 0,175 m = 17,5 cm ; F = 200 × 0,125 = 25 N."]},
 {"h": "Application 2", "lines": [
  "Deux forces F₁ = 3 N et F₂ = 4 N s’appliquent au même point. Calculer la résultante si elles sont de même sens, de sens opposés, puis perpendiculaires.",
  "Solution : 3 + 4 = 7 N ; |4 − 3| = 1 N ; √(9 + 16) = 5 N."]},
 {"h": "Application 3", "lines": [
  "Une force F = 10 N fait un angle de 30° avec l’axe Ox. Calculer ses composantes.",
  "Solution : Fx = 10 cos 30° ≈ 8,66 N ; Fy = 10 sin 30° = 5 N."]},
]

BOARDS["Physique – Chapitre II : La poussée d’Archimède"] = [
 {"h": "Situation de départ", "lines": ["Un énorme bateau en acier flotte alors qu’un petit clou en fer coule. Pourquoi ?"]},
 {"h": "I. Mise en évidence", "lines": [
  "Un pot rempli de sable, accroché à un dynamomètre, pèse P = 3 N dans l’air.",
  "Immergé dans l’eau, le dynamomètre indique Pₐ = 1,3 N : c’est le poids apparent.",
  "L’eau exerce sur le corps une force verticale dirigée vers le haut : la poussée d’Archimède Pₐ = P − Pₐ(apparent) = 1,7 N."],
  "fig": {"page": 23, "rect": [0.69, 0.10, 0.97, 0.33], "caption": "Poids réel et poids apparent mesurés au dynamomètre"}},
 {"h": "II. Facteurs qui influencent la poussée", "lines": [
  "La profondeur et la quantité de liquide n’ont pas d’influence.",
  "Le poids du corps n’a pas d’influence (corps de même volume : même poussée).",
  "Le volume immergé du corps a une influence : plus il est grand, plus la poussée est grande.",
  "La nature du liquide a une influence (eau et alcool donnent des poussées différentes)."]},
 {"h": "III. Expression de la poussée d’Archimède", "lines": [
  "Un cube de fer (P = 3 N) immergé indique 2 N : Pₐ = 1 N ; il déplace 100 mL d’eau dont le poids est 1 N.",
  "Énoncé : tout corps plongé dans un liquide subit une force verticale, dirigée vers le haut, égale au poids du liquide déplacé.",
  "Pₐ = ρ_l·Vᵢ·g (ρ_l : masse volumique du liquide en kg·m⁻³ ; Vᵢ : volume immergé en m³ ; g en N·kg⁻¹).",
  "Point d’application : le centre de poussée (centre de gravité du liquide déplacé)."],
  "fig": {"page": 25, "rect": [0.21, 0.27, 0.80, 0.47], "caption": "Le volume d’eau déplacé par le cube"}},
 {"h": "IV. Flotte ou coule ?", "lines": [
  "Le corps coule si P > Pₐ, c’est-à-dire ρ_c > ρ_l (fer dans l’eau).",
  "Il reste en équilibre au sein du liquide si P = Pₐ : ρ_c = ρ_l.",
  "Il flotte si ρ_c < ρ_l ; à l’équilibre en surface, P = Pₐ et Vᵢ/V = ρ_c/ρ_l (bois dans l’eau)."],
  "fig": {"page": 26, "rect": [0.62, 0.18, 0.98, 0.80], "caption": "Corps qui coule, en équilibre, ou qui flotte"}},
 {"h": "À retenir", "lines": [
  "Pₐ = P(air) − P(apparent) = ρ_l·Vᵢ·g.",
  "Coule : ρ_c > ρ_l ; flotte : ρ_c < ρ_l, avec Vᵢ/V = ρ_c/ρ_l."]},
 {"h": "Application 1", "lines": [
  "Un objet de volume 200 cm³ est totalement immergé dans l’eau (ρ = 1 000 kg·m⁻³, g = 10 N·kg⁻¹). Calculer la poussée d’Archimède.",
  "Solution : Pₐ = 1 000 × 2·10⁻⁴ × 10 = 2 N."]},
 {"h": "Application 2", "lines": [
  "Un solide pèse 5 N dans l’air et 3 N dans l’eau. Calculer la poussée, son volume et sa masse volumique (g = 10).",
  "Solution : Pₐ = 2 N ; V = Pₐ/(ρ g) = 2/10⁴ = 2·10⁻⁴ m³ ; m = 0,5 kg ⇒ ρ = 0,5/2·10⁻⁴ = 2 500 kg·m⁻³."]},
 {"h": "Application 3", "lines": [
  "Un cube de bois (ρ = 600 kg·m⁻³) flotte sur l’eau. Quelle fraction de son volume est immergée ?",
  "Solution : Vᵢ/V = ρ_c/ρ_l = 600/1 000 = 0,6 : 60 % du cube est immergé."]},
]

BOARDS["Physique – Chapitre III : Équilibre d’un solide soumis à deux ou trois forces"] = [
 {"h": "Situation de départ", "lines": ["Une voiture garée sur une pente ne glisse pas. Quelles forces la maintiennent en équilibre ?"]},
 {"h": "I. Solide soumis à deux forces", "lines": [
  "Un solide est en équilibre quand tous ses points sont au repos.",
  "Expérience : une plaque légère tenue par deux dynamomètres : les deux fils sont alignés et les dynamomètres indiquent la même valeur.",
  "Condition d’équilibre : F⃗₁ + F⃗₂ = 0⃗ : même droite d’action, sens opposés, même intensité.",
  "Exemples : solide posé sur une table : R⃗ = −P⃗ ; solide suspendu à un fil : T⃗ = −P⃗ ; à un ressort : T = P."],
  "fig": {"page": 36, "rect": [0.62, 0.21, 0.98, 0.47], "caption": "Solide en équilibre sous l’action de deux forces"}},
 {"h": "II. Solide soumis à trois forces", "lines": [
  "Expérience avec trois dynamomètres : les droites d’action des trois forces sont concourantes et coplanaires.",
  "Condition d’équilibre : F⃗₁ + F⃗₂ + F⃗₃ = 0⃗ ; la résultante de deux forces est opposée à la troisième.",
  "Les vecteurs mis bout à bout forment un triangle fermé : le polygone (dynamique) des forces."],
  "fig": {"page": 39, "rect": [0.63, 0.06, 0.90, 0.40], "caption": "Trois forces concourantes et polygone des forces"}},
 {"h": "III. Méthode de résolution", "lines": [
  "1) Définir le système. 2) Faire l’inventaire des forces. 3) Faire un schéma à l’échelle. 4) Écrire ΣF⃗ = 0⃗.",
  "Méthode géométrique : construire le polygone des forces et mesurer.",
  "Méthode analytique : projeter la relation sur deux axes perpendiculaires."]},
 {"h": "IV. Exemple : voiture sur une route inclinée", "lines": [
  "Forces : poids P⃗, réaction normale R⃗ₙ, frottement f⃗ (empêche de glisser).",
  "Axe x’x parallèle à la pente, y’y perpendiculaire : P sin α − f = 0 et Rₙ − P cos α = 0.",
  "Donc Rₙ = m g cos α ; f = m g sin α ; réaction totale R⃗ = R⃗ₙ + f⃗, verticale, R = √(Rₙ² + f²) = P."],
  "fig": {"page": 40, "rect": [0.33, 0.13, 0.99, 0.31], "caption": "Voiture en équilibre sur une route inclinée"}},
 {"h": "À retenir", "lines": [
  "Deux forces : F⃗₁ + F⃗₂ = 0⃗.",
  "Trois forces : coplanaires, concourantes et F⃗₁ + F⃗₂ + F⃗₃ = 0⃗.",
  "Plan incliné : Rₙ = m g cos α ; f = m g sin α."]},
 {"h": "Application 1", "lines": [
  "Une voiture de 1 000 kg est en équilibre sur une route inclinée de 10° (g = 10). Calculer Rₙ et f.",
  "Solution : Rₙ = 10 000 × cos 10° ≈ 9 848 N ; f = 10 000 × sin 10° ≈ 1 736 N."]},
 {"h": "Application 2", "lines": [
  "Un solide de poids 20 N est suspendu par deux fils faisant chacun 30° avec la verticale. Calculer la tension de chaque fil.",
  "Solution : par symétrie T₁ = T₂ = T ; sur la verticale : 2T cos 30° = 20 ⇒ T = 20/(2 × 0,866) ≈ 11,5 N."]},
 {"h": "Application 3", "lines": [
  "Une bille de 0,2 kg repose sans frottement sur un plan incliné à 30°, retenue par un fil parallèle au plan. Calculer T et R (g = 10).",
  "Solution : T = m g sin 30° = 2 × 0,5 = 1 N ; R = m g cos 30° ≈ 1,73 N."]},
]

BOARDS["Physique – Chapitre III : Moment d’une force et solide mobile autour d’un axe"] = [
 {"h": "Situation de départ", "lines": ["Pour desserrer un boulon bloqué, on utilise une clé plus longue. Pourquoi est-ce plus facile ?"]},
 {"h": "I. Effet de rotation d’une force", "lines": [
  "Expérience de la clé : le boulon se desserre si on augmente l’intensité de la force ou la distance entre l’axe et la droite d’action.",
  "L’effet de rotation dépend de l’intensité de la force et de la distance de sa droite d’action à l’axe.",
  "Une force dont la droite d’action rencontre l’axe ou lui est parallèle n’a aucun effet de rotation."],
  "fig": {"page": 43, "rect": [0.08, 0.06, 0.97, 0.36], "caption": "Desserrer un boulon : intensité et bras de levier"}},
 {"h": "II. Moment d’une force", "lines": [
  "Moment de F⃗ par rapport à l’axe Δ : M_Δ(F⃗) = ± F·d (d : bras de levier, distance de l’axe à la droite d’action) ; unité : N·m.",
  "Signe + si la force fait tourner dans le sens positif choisi ; − dans le sens contraire.",
  "M_Δ(F⃗) = 0 si la droite d’action rencontre l’axe."]},
 {"h": "III. Théorème des moments", "lines": [
  "Un solide mobile autour d’un axe fixe est en équilibre si la somme algébrique des moments des forces extérieures est nulle : Σ M_Δ(F⃗) = 0.",
  "Conditions d’équilibre : ΣF⃗ = 0⃗ et Σ M_Δ = 0.",
  "Couple de forces : deux forces parallèles, de sens opposés, de même intensité, non alignées : moment M = F·d (d distance entre les droites)."],
  "fig": {"page": 45, "rect": [0.52, 0.20, 0.84, 0.42], "caption": "Solide mobile autour d’un axe soumis à plusieurs forces"}},
 {"h": "IV. Machines simples", "lines": [
  "Poulie fixe : F = P (elle change seulement la direction de la force).",
  "Treuil (manivelle de longueur L, cylindre de rayon r) : F·L = P·r ⇒ F = P·r/L < P.",
  "Levier (pied-de-biche, brouette, pince) : F·d₁ = f·d₂ ; un grand bras de levier diminue la force nécessaire."],
  "fig": {"page": 47, "rect": [0.62, 0.62, 0.98, 0.79], "caption": "Le pied-de-biche, un levier"}},
 {"h": "À retenir", "lines": [
  "M_Δ(F⃗) = ± F·d (N·m).",
  "Équilibre autour d’un axe : Σ M_Δ = 0.",
  "Treuil : F·L = P·r ; levier : F·d₁ = f·d₂."]},
 {"h": "Application 1", "lines": [
  "On exerce une force de 50 N perpendiculaire au manche d’une clé, à 30 cm de l’axe du boulon. Calculer le moment.",
  "Solution : M = F·d = 50 × 0,30 = 15 N·m."]},
 {"h": "Application 2", "lines": [
  "Un treuil de rayon r = 10 cm, avec une manivelle L = 50 cm, soulève une charge de 400 N. Quelle force faut-il exercer ?",
  "Solution : F = P·r/L = 400 × 0,1/0,5 = 80 N."]},
 {"h": "Application 3", "lines": [
  "Une barre de masse négligeable, mobile autour de O, porte en A (OA = 20 cm) une charge de 60 N. Quelle force verticale exercer en B, de l’autre côté (OB = 80 cm), pour l’équilibre ?",
  "Solution : 60 × 0,20 = F × 0,80 ⇒ F = 15 N."]},
]

BOARDS["Physique – Chapitre IV : Lentilles minces — caractéristiques et images"] = [
 {"h": "Situation de départ", "lines": ["Avec une loupe, on peut concentrer la lumière du Soleil en un point et brûler une feuille. Comment une lentille dévie-t-elle la lumière ?"]},
 {"h": "I. Définition et types", "lines": [
  "Lentille : milieu transparent limité par deux dioptres sphériques (ou un sphérique et un plan) ; mince si son épaisseur est petite devant son diamètre.",
  "Lentilles convergentes (centre plus épais que les bords) : biconvexe, plan-convexe, ménisque convergent.",
  "Lentilles divergentes (bords plus épais que le centre) : biconcave, plan-concave, ménisque divergent."],
  "fig": {"page": 64, "rect": [0.08, 0.43, 0.94, 0.77], "caption": "Lentilles convergentes et divergentes et leurs symboles"}},
 {"h": "II. Propriétés", "lines": [
  "Centre optique O : un rayon passant par O n’est pas dévié.",
  "Axe optique principal : perpendiculaire à la lentille en O, orienté dans le sens de la lumière.",
  "Foyer image F’ : point où convergent (ou semblent diverger) les rayons parallèles à l’axe ; foyer objet F symétrique de F’ par rapport à O.",
  "Plan focal : plan perpendiculaire à l’axe passant par un foyer ; des rayons parallèles entre eux convergent en un foyer secondaire.",
  "Distance focale f’ = OF’ (m) : positive pour une lentille convergente, négative pour une divergente.",
  "Vergence C = 1/f’, en dioptries (δ)."],
  "fig": {"page": 65, "rect": [0.06, 0.40, 0.97, 0.62], "caption": "Foyer image d’une lentille convergente"}},
 {"h": "III. Objets et images", "lines": [
  "Objet réel : les rayons incidents en proviennent réellement (à gauche de la lentille) ; virtuel : il faut prolonger les rayons.",
  "Image réelle : les rayons émergents y convergent, on peut la recueillir sur un écran ; image virtuelle : vue à travers la lentille.",
  "Construction de l’image A’B’ d’un objet AB : rayon passant par O (non dévié), rayon parallèle à l’axe (émerge par F’), rayon passant par F (émerge parallèle)."]},
 {"h": "IV. Images données par une lentille convergente", "lines": [
  "OA > 2f : image réelle, renversée, plus petite.",
  "OA = 2f : image réelle, renversée, de même taille.",
  "f < OA < 2f : image réelle, renversée, plus grande.",
  "OA = f : image à l’infini.",
  "OA < f : image virtuelle, droite, plus grande (loupe).",
  "Une lentille divergente donne d’un objet réel une image virtuelle, droite et plus petite."],
  "fig": {"page": 70, "rect": [0.36, 0.19, 0.91, 0.86], "caption": "Image d’un objet selon sa position devant une lentille convergente"}},
 {"h": "À retenir", "lines": [
  "Convergente : f’ > 0 ; divergente : f’ < 0 ; C = 1/f’ (δ).",
  "Rayons particuliers : par O, parallèle à l’axe, par F.",
  "OA > f : image réelle renversée ; OA < f : image virtuelle droite."]},
 {"h": "Application 1", "lines": [
  "Calculer la vergence d’une lentille de distance focale 20 cm, puis d’une lentille divergente de distance focale −50 cm.",
  "Solution : C = 1/0,2 = 5 δ ; C = 1/(−0,5) = −2 δ."]},
 {"h": "Application 2", "lines": [
  "Un objet est placé à 30 cm d’une lentille convergente de distance focale 10 cm. Donner les caractéristiques de l’image.",
  "Solution : OA = 30 cm > 2f = 20 cm : image réelle, renversée, plus petite que l’objet."]},
 {"h": "Application 3", "lines": [
  "Où placer un objet devant une lentille de 5 cm de distance focale pour l’utiliser comme loupe ?",
  "Solution : entre la lentille et le foyer objet F, à moins de 5 cm : l’image est virtuelle, droite et agrandie."]},
]

BOARDS["Physique – Chapitre IV : Conjugaison, grandissement et instruments d’optique"] = [
 {"h": "Situation de départ", "lines": ["Pourquoi certaines personnes portent-elles des lunettes pour lire et d’autres pour voir de loin ?"]},
 {"h": "I. Relation de conjugaison", "lines": [
  "Avec des grandeurs algébriques (axe orienté dans le sens de la lumière) : 1/OA’ − 1/OA = 1/OF’ = C.",
  "Exemple : OA = −30 cm, OF’ = 10 cm ⇒ 1/OA’ = 1/10 − 1/30 ⇒ OA’ = 15 cm."]},
 {"h": "II. Grandissement", "lines": [
  "γ = A’B’/AB = OA’/OA (triangles semblables).",
  "γ > 0 : image droite ; γ < 0 : image renversée ; |γ| > 1 : image plus grande ; |γ| < 1 : plus petite."]},
 {"h": "III. Lentilles accolées", "lines": [
  "Deux lentilles minces accolées équivalent à une lentille unique : C = C₁ + C₂ (1/OF’ = 1/OF’₁ + 1/OF’₂)."]},
 {"h": "IV. L’œil", "lines": [
  "Cornée, humeur aqueuse, cristallin (lentille convergente), humeur vitrée ; l’image se forme sur la rétine ; l’iris règle l’ouverture de la pupille.",
  "Œil au repos : il voit nettement les objets éloignés (cristallin peu bombé).",
  "Accommodation : pour un objet rapproché, le cristallin se bombe et devient plus convergent.",
  "Défauts : myopie (corrigée par une lentille divergente) ; hypermétropie et presbytie (corrigées par une lentille convergente)."],
  "fig": {"page": 75, "rect": [0.14, 0.18, 0.80, 0.38], "caption": "Coupe de l’œil"}},
 {"h": "V. La loupe et autres instruments", "lines": [
  "Loupe : lentille convergente de petite distance focale ; l’objet placé entre F et O donne une image virtuelle, droite et agrandie.",
  "Usage optimal : objet dans le plan focal objet, image à l’infini, l’œil n’accommode pas.",
  "Microscope, lunette astronomique, appareil photographique : associations de lentilles."],
  "fig": {"page": 78, "rect": [0.03, 0.47, 0.97, 0.69], "caption": "Formation de l’image par une loupe"}},
 {"h": "À retenir", "lines": [
  "1/OA’ − 1/OA = 1/OF’ ; γ = OA’/OA.",
  "Lentilles accolées : C = C₁ + C₂.",
  "Myopie : lentille divergente ; hypermétropie : convergente."]},
 {"h": "Application 1", "lines": [
  "Un objet de 2 cm est à 30 cm devant une lentille convergente (f’ = 10 cm). Calculer OA’, γ et la taille de l’image.",
  "Solution : 1/OA’ = 1/10 − 1/30 = 1/15 ⇒ OA’ = 15 cm ; γ = 15/(−30) = −0,5 ; A’B’ = −1 cm : image réelle, renversée, deux fois plus petite."]},
 {"h": "Application 2", "lines": [
  "Même lentille, objet à 5 cm (OA = −5 cm). Calculer OA’ et γ.",
  "Solution : 1/OA’ = 1/10 − 1/5 = −1/10 ⇒ OA’ = −10 cm ; γ = −10/−5 = 2 : image virtuelle, droite, deux fois plus grande."]},
 {"h": "Application 3", "lines": [
  "On accole une lentille de +5 δ et une lentille de −2 δ. Calculer la vergence et la distance focale de l’ensemble.",
  "Solution : C = 5 − 2 = 3 δ ; f’ = 1/3 ≈ 0,33 m = 33 cm (convergente)."]},
]

BOARDS["Physique – Chapitre V : Force et champ électrostatique"] = [
 {"h": "Situation de départ", "lines": ["Après avoir peigné des cheveux secs, le peigne attire de petits morceaux de papier. Quelle est l’origine de cette attraction ?"]},
 {"h": "I. Électrisation", "lines": [
  "Par frottement : le verre frotté avec un tissu et l’ébonite frottée avec une fourrure attirent de petits papiers.",
  "Par contact : un pendule (boule d’aluminium) touché par un bâton électrisé prend sa charge et est ensuite repoussé.",
  "Par influence : un corps chargé approché d’un conducteur neutre y sépare les charges.",
  "Conducteurs (métaux) : les charges se déplacent ; isolants (bois, ébonite, caoutchouc) : elles restent en place."],
  "fig": {"page": 98, "rect": [0.03, 0.40, 0.97, 0.88], "caption": "Pendule électrique attiré puis repoussé par le verre électrisé"}},
 {"h": "II. Deux types de charges", "lines": [
  "Deux bâtons d’ébonite électrisés se repoussent ; verre et ébonite électrisés s’attirent.",
  "Il existe deux types de charges : positive (verre) et négative (ébonite).",
  "Charges de même signe : répulsion ; de signes contraires : attraction.",
  "Toute charge est un multiple de la charge élémentaire : q = n·e avec e = 1,6·10⁻¹⁹ C."]},
 {"h": "III. Loi de Coulomb", "lines": [
  "Deux charges ponctuelles q₁ et q₂ séparées par r exercent l’une sur l’autre des forces de même droite d’action, de sens opposés et de même intensité :",
  "F = K |q₁|·|q₂| / r² avec K = 9·10⁹ S.I. = 1/(4π ε₀).",
  "Plusieurs charges : la force totale est la somme vectorielle des forces (superposition)."],
  "fig": {"page": 101, "rect": [0.53, 0.68, 0.98, 0.86], "caption": "Forces de répulsion et d’attraction entre deux charges"}},
 {"h": "IV. Champ électrostatique", "lines": [
  "Une charge q₀ placée en M subit F⃗ₑ = q₀ E⃗ ; E⃗ = F⃗ₑ/q₀ (V·m⁻¹ ou N·C⁻¹).",
  "Champ créé par une charge ponctuelle q : E = K|q|/r², radial, dirigé vers l’extérieur si q > 0 et vers la charge si q < 0.",
  "Lignes de champ : tangentes en chaque point à E⃗ ; elles partent des charges positives et arrivent sur les charges négatives et ne se croisent pas.",
  "Superposition : E⃗ = E⃗₁ + E⃗₂ + …"],
  "fig": {"page": 103, "rect": [0.02, 0.38, 0.97, 0.53], "caption": "Lignes de champ d’une charge positive, d’une charge négative et de deux charges"}},
 {"h": "À retenir", "lines": [
  "q = n e ; F = K|q₁||q₂|/r² ; K = 9·10⁹ S.I.",
  "E⃗ = F⃗/q₀ ; charge ponctuelle : E = K|q|/r²."]},
 {"h": "Application 1", "lines": [
  "Deux charges de 10⁻⁸ C et 10⁻⁹ C sont distantes de 3 cm. Calculer l’intensité de leur interaction.",
  "Solution : F = 9·10⁹ × 10⁻⁸ × 10⁻⁹ / (3·10⁻²)² = 9·10⁻⁸/9·10⁻⁴ = 10⁻⁴ N (répulsion)."]},
 {"h": "Application 2", "lines": [
  "Deux charges égales placées à 10 cm l’une de l’autre se repoussent avec 0,05 N. À quelle distance la force vaut-elle 0,1 N ?",
  "Solution : F₂/F₁ = (d₁/d₂)² ⇒ d₂ = d₁ √(F₁/F₂) = 10 √0,5 ≈ 7 cm."]},
 {"h": "Application 3", "lines": [
  "Calculer le champ créé par une charge de 2·10⁻⁹ C à 3 cm, puis la force sur un électron placé en ce point.",
  "Solution : E = 9·10⁹ × 2·10⁻⁹/9·10⁻⁴ = 2·10⁴ V·m⁻¹ ; F = e E = 1,6·10⁻¹⁹ × 2·10⁴ = 3,2·10⁻¹⁵ N, dirigée vers la charge."]},
]

BOARDS["Physique – Chapitre VI : Intensité et tension électriques"] = [
 {"h": "Situation de départ", "lines": ["Dans une maison, toutes les lampes reçoivent 220 V, même si on en allume plusieurs. Pourquoi ?"]},
 {"h": "I. Le courant électrique", "lines": [
  "Le courant est un déplacement collectif et organisé de porteurs de charges.",
  "Dans un métal : des électrons (q = −e, e = 1,6·10⁻¹⁹ C) ; dans un électrolyte : des ions (cations et anions).",
  "Sens conventionnel : de la borne + vers la borne − à l’extérieur du générateur (contraire au sens des électrons)."],
  "fig": {"page": 112, "rect": [0.08, 0.15, 0.97, 0.37], "caption": "Le courant dans un métal : déplacement d’électrons"}},
 {"h": "II. Quantité d’électricité et intensité", "lines": [
  "Quantité d’électricité : Q = n·e (coulomb, C).",
  "Intensité : débit de charges : I = Q/Δt (ampère, A) ; 1 mA = 10⁻³ A.",
  "Mesure : ampèremètre branché en série (courant entrant par A ou mA, sortant par COM), en commençant par le plus grand calibre."]},
 {"h": "III. Lois des intensités", "lines": [
  "Circuit en série : l’intensité est la même en tout point (loi d’unicité).",
  "Circuit en dérivation : loi des nœuds : la somme des intensités qui arrivent à un nœud est égale à la somme de celles qui en partent : I = I₁ + I₂."]},
 {"h": "IV. La tension électrique", "lines": [
  "U_AB = V_A − V_B (volt, V) : grandeur algébrique ; U_BA = −U_AB.",
  "Mesure : voltmètre branché en dérivation.",
  "Convention récepteur : flèches de U et I de sens opposés ; convention générateur : même sens."],
  "fig": {"page": 116, "rect": [0.60, 0.445, 0.88, 0.60], "caption": "Conventions récepteur et générateur"}},
 {"h": "V. Lois des tensions", "lines": [
  "En série : additivité : U = U₁ + U₂ + … (loi des mailles : la somme algébrique des tensions le long d’une maille est nulle).",
  "En dérivation : unicité : les dipôles en parallèle ont la même tension : U₁ = U₂ = U."],
  "fig": {"page": 118, "rect": [0.53, 0.10, 0.77, 0.35], "caption": "Mesure des tensions dans un circuit en dérivation"}},
 {"h": "À retenir", "lines": [
  "I = Q/Δt ; Q = n e.",
  "Série : I identique, U = U₁ + U₂ ; dérivation : U identique, I = I₁ + I₂.",
  "Ampèremètre en série ; voltmètre en dérivation."]},
 {"h": "Application 1", "lines": [
  "Un courant de 0,5 A circule pendant 2 min. Calculer la quantité d’électricité et le nombre d’électrons.",
  "Solution : Q = I t = 0,5 × 120 = 60 C ; n = Q/e = 60/1,6·10⁻¹⁹ ≈ 3,75·10²⁰ électrons."]},
 {"h": "Application 2", "lines": [
  "Deux lampes en dérivation sont parcourues par 0,3 A et 0,2 A. Quelle intensité débite le générateur ?",
  "Solution : loi des nœuds : I = 0,3 + 0,2 = 0,5 A."]},
 {"h": "Application 3", "lines": [
  "Un générateur de 12 V alimente en série une lampe (U₁ = 7,5 V) et un moteur. Quelle est la tension aux bornes du moteur ?",
  "Solution : additivité : U₂ = 12 − 7,5 = 4,5 V."]},
]

BOARDS["Physique – Chapitre VII : Dipôles passifs"] = [
 {"h": "Situation de départ", "lines": ["Une lampe, une résistance et une diode ne réagissent pas de la même façon quand on augmente la tension. Comment les comparer ?"]},
 {"h": "I. Définitions", "lines": [
  "Dipôle : composant à deux bornes.",
  "Dipôle passif : il ne produit pas de courant ; en circuit ouvert (I = 0), sa tension est nulle (lampe, diode, conducteur ohmique). Le générateur est un dipôle actif.",
  "Caractéristique d’un dipôle : courbe I = f(U) ou U = f(I).",
  "Valeurs nominales : limites de tension, d’intensité ou de puissance à ne pas dépasser."],
  "fig": {"page": 126, "rect": [0.58, 0.09, 0.88, 0.21], "caption": "Circuit avec plusieurs dipôles"}},
 {"h": "II. Caractéristiques de quelques dipôles", "lines": [
  "Lampe : courbe passant par l’origine, non linéaire, symétrique.",
  "Diode Zener : bloquante (interrupteur ouvert) pour U_Z < U < U_s ; conduit en sens direct si U > U_s et en sens inverse si U < U_Z ; caractéristique non linéaire, non symétrique.",
  "Conducteur ohmique : droite passant par l’origine, linéaire et symétrique."],
  "fig": {"page": 132, "rect": [0.18, 0.40, 0.80, 0.67], "caption": "Caractéristique d’une diode Zener"}},
 {"h": "III. Loi d’Ohm", "lines": [
  "Pour un conducteur ohmique : U_AB = R·I_AB (R en ohm, Ω).",
  "Conductance : G = 1/R (siemens, S) ; I = G·U.",
  "R se calcule par le coefficient directeur de la caractéristique U = f(I)."],
  "fig": {"page": 134, "rect": [0.25, 0.10, 0.75, 0.38], "caption": "Caractéristique U = f(I) d’un conducteur ohmique"}},
 {"h": "IV. Associations de conducteurs ohmiques", "lines": [
  "En série (même courant) : R_éq = R₁ + R₂ + … + Rₙ.",
  "En parallèle (même tension) : 1/R_éq = 1/R₁ + 1/R₂ + … ; G_éq = G₁ + G₂ + … ; pour deux : R_éq = R₁R₂/(R₁ + R₂).",
  "Diviseur de courant (deux résistances en parallèle) : I₂ = R₁·I/(R₁ + R₂)."]},
 {"h": "À retenir", "lines": [
  "Loi d’Ohm : U = R I ; G = 1/R.",
  "Série : R_éq = ΣRᵢ ; parallèle : 1/R_éq = Σ 1/Rᵢ."]},
 {"h": "Application 1", "lines": [
  "Un conducteur ohmique est parcouru par 60 mA sous 2 V. Calculer sa résistance et sa conductance.",
  "Solution : R = 2/0,06 ≈ 33,3 Ω ; G = 1/R = 0,03 S."]},
 {"h": "Application 2", "lines": [
  "R₁ = 10 Ω et R₂ = 5 Ω sont en parallèle (portion BC), en série avec R_AB = 5 Ω et R_CD = 4 Ω. Calculer R_AD.",
  "Solution : R_BC = 10 × 5/15 ≈ 3,3 Ω ; R_AD = 5 + 3,3 + 4 = 12,3 Ω."]},
 {"h": "Application 3", "lines": [
  "On applique 20 V entre A et D. Calculer I, puis I₁ et I₂ dans R₁ et R₂.",
  "Solution : I = 20/12,3 ≈ 1,6 A ; I₂ = R₁ I/(R₁ + R₂) = 10 × 1,6/15 ≈ 1,07 A ; I₁ = I − I₂ ≈ 0,53 A."]},
]

BOARDS["Physique – Chapitre VIII : Dipôles actifs — générateurs"] = [
 {"h": "Situation de départ", "lines": ["Une pile neuve marquée 4,5 V ne donne plus que 3 V quand elle alimente un moteur. Pourquoi sa tension diminue-t-elle ?"]},
 {"h": "I. Dipôle actif", "lines": [
  "Dipôle qui peut produire une tension ou un courant de manière autonome (pile, batterie, générateur) ; en circuit ouvert, sa tension n’est pas nulle.",
  "Symbole : grand trait = pôle positif P, petit trait = pôle négatif N.",
  "On l’étudie en convention générateur : flèches de U_PN et de I de même sens."]},
 {"h": "II. Caractéristique d’une pile", "lines": [
  "Montage : pile, ampèremètre, rhéostat, interrupteur, voltmètre aux bornes de la pile ; on fait varier I avec le rhéostat.",
  "Mesures : I = 0 : U = 4,5 V ; I = 800 mA : U = 2,9 V.",
  "La caractéristique est une droite décroissante : U_PN = E − r·I.",
  "E : force électromotrice (tension à vide, en V) ; r : résistance interne (Ω) ; I_cc = E/r : courant de court-circuit."],
  "fig": {"page": 147, "rect": [0.08, 0.60, 0.70, 0.93], "caption": "Caractéristique U_PN = f(I) d’une pile"}},
 {"h": "III. Récepteur actif (électrolyseur, moteur)", "lines": [
  "Sa caractéristique est une droite ne passant pas par l’origine : U = E’ + r’·I.",
  "E’ : force contre-électromotrice ; r’ : résistance interne.",
  "Exemple de l’électrolyseur à soude : le courant ne passe que si U dépasse environ 1,5 V."],
  "fig": {"page": 151, "rect": [0.08, 0.66, 0.75, 0.93], "caption": "Caractéristique d’un électrolyseur"}},
 {"h": "IV. Point de fonctionnement", "lines": [
  "Générateur et dipôle reliés : même tension U et même courant I.",
  "Méthode graphique : intersection des deux caractéristiques.",
  "Méthode par le calcul : avec un conducteur ohmique : E − r I = R I ⇒ I = E/(R + r) (loi de Pouillet).",
  "Avec un récepteur actif : I = (E − E’)/(r + r’)."],
  "fig": {"page": 149, "rect": [0.12, 0.435, 0.45, 0.57], "caption": "Générateur relié à un dipôle D : point de fonctionnement"}},
 {"h": "À retenir", "lines": [
  "Générateur : U = E − r I ; I_cc = E/r.",
  "Récepteur actif : U = E’ + r’ I.",
  "Point de fonctionnement : I = (E − E’)/(R_totale)."]},
 {"h": "Application 1", "lines": [
  "Une pile a U = 4,5 V à vide et U = 2,9 V pour I = 0,8 A. Trouver E, r et I_cc.",
  "Solution : E = 4,5 V ; r = (4,5 − 2,9)/0,8 = 2 Ω ; I_cc = 4,5/2 = 2,25 A."]},
 {"h": "Application 2", "lines": [
  "Cette pile alimente un conducteur ohmique de 7 Ω. Calculer I et U.",
  "Solution : I = E/(R + r) = 4,5/9 = 0,5 A ; U = R I = 3,5 V (ou 4,5 − 2 × 0,5)."]},
 {"h": "Application 3", "lines": [
  "Un générateur (E = 12 V ; r = 1 Ω) alimente un électrolyseur (E’ = 2 V ; r’ = 4 Ω). Calculer I et la tension aux bornes de l’électrolyseur.",
  "Solution : I = (12 − 2)/(1 + 4) = 2 A ; U = 2 + 4 × 2 = 10 V."]},
]
