# سبورة كاملة لكل درس من كتاب الفيزياء والكيمياء 5A
BOARDS = {}

def B(t, sit, sections, retenir, apps):
    L = [{"h": "Situation de départ", "lines": [sit]}]
    for h, lines in sections: L.append({"h": h, "lines": lines})
    L.append({"h": "À retenir", "lines": retenir})
    for i, (q, a) in enumerate(apps, 1): L.append({"h": f"Application {i}", "lines": [q, "Solution : " + a]})
    BOARDS[t] = L

B("Optique – Chapitre 1 : La lumière — comportement et réflexion",
 "Pourquoi voit-on son image dans un miroir mais pas dans un mur ?",
 [("I. Comportement de la lumière", [
   "Sources primaires (Soleil, lampe) et objets diffusants (éclairés).",
   "Un objet peut réfléchir, transmettre ou absorber la lumière (corps opaque, transparent, translucide).",
   "Dans un milieu homogène et transparent, la lumière se propage en ligne droite : rayon lumineux, faisceau.",
   "Vitesse dans le vide : c = 3 × 10⁸ m/s."]),
  ("II. Lois de la réflexion", [
   "Le rayon réfléchi est dans le plan d’incidence (formé par le rayon incident et la normale).",
   "Angle de réflexion = angle d’incidence : r = i (angles mesurés par rapport à la normale)."]),
  ("III. Miroir plan", [
   "L’image est virtuelle, droite, de même taille que l’objet.",
   "Elle est symétrique de l’objet par rapport au plan du miroir."])],
 ["Propagation rectiligne.",
  "Réflexion : r = i (par rapport à la normale).",
  "Miroir plan : image symétrique, virtuelle, même taille."],
 [("Un rayon arrive sur un miroir en faisant 30° avec la surface. Angle de réflexion ?", "i = 90° − 30° = 60° ⇒ r = 60°."),
  ("Une personne est à 2 m d’un miroir plan. À quelle distance d’elle se trouve son image ?", "l’image est à 2 m derrière le miroir : 4 m."),
  ("Pourquoi voit-on un mur éclairé de partout ?", "sa surface rugueuse diffuse la lumière dans toutes les directions.")])

B("Optique – Chapitre 1 : La réfraction de la lumière",
 "Une cuillère plongée dans un verre d’eau paraît brisée. Pourquoi ?",
 [("I. Le phénomène", [
   "Réfraction : changement de direction de la lumière quand elle passe d’un milieu transparent à un autre.",
   "Indice de réfraction : n = c/v (v : vitesse dans le milieu) ; n ≥ 1.",
   "n(air) ≈ 1 ; n(eau) = 1,33 ; n(verre) = 1,5 ; n(diamant) = 2,4."]),
  ("II. Lois de Descartes", [
   "Le rayon réfracté est dans le plan d’incidence.",
   "n₁ sin i₁ = n₂ sin i₂.",
   "Si n₂ > n₁ (passage vers un milieu plus réfringent), le rayon se rapproche de la normale."]),
  ("III. Réflexion totale", [
   "Du milieu le plus réfringent vers le moins réfringent, au-delà de l’angle limite (sin λ = n₂/n₁), toute la lumière est réfléchie.",
   "Applications : fibre optique, prismes à réflexion totale, mirage."])],
 ["n = c/v.",
  "n₁ sin i₁ = n₂ sin i₂.",
  "Réflexion totale : du plus réfringent vers le moins réfringent, i > λ."],
 [("Vitesse de la lumière dans l’eau (n = 1,33) ?", "v = c/n = 3 × 10⁸/1,33 ≈ 2,26 × 10⁸ m/s."),
  ("Un rayon passe de l’air à l’eau avec i₁ = 45°. Angle de réfraction ?", "sin i₂ = sin 45°/1,33 ≈ 0,53 ⇒ i₂ ≈ 32°."),
  ("Angle limite pour le passage verre (1,5) → air ?", "sin λ = 1/1,5 ≈ 0,67 ⇒ λ ≈ 42°.")])

B("Optique – Chapitre 1 : Dispersion de la lumière blanche et rayonnements",
 "Après la pluie, un arc-en-ciel apparaît. D’où viennent ses couleurs ?",
 [("I. Dispersion par un prisme", [
   "La lumière blanche traversant un prisme donne un spectre continu : rouge, orangé, jaune, vert, bleu, indigo, violet.",
   "Le violet est le plus dévié, le rouge le moins.",
   "La lumière blanche est polychromatique (mélange de radiations) ; la lumière d’un laser est monochromatique.",
   "Arc-en-ciel : réfraction + réflexion de la lumière solaire dans les gouttes d’eau."]),
  ("II. Rayonnements invisibles", [
   "Infrarouge (IR) : au-delà du rouge ; effet thermique (télécommandes, caméras thermiques).",
   "Ultraviolet (UV) : au-delà du violet ; bronzage, stérilisation, mais dangereux pour la peau et les yeux.",
   "Rayons X : radiographie ; dangereux à forte dose : protection obligatoire."])],
 ["Lumière blanche = mélange de couleurs.",
  "Prisme : violet le plus dévié.",
  "UV et rayons X : se protéger."],
 [("Pourquoi un laser ne donne-t-il qu’une seule raie à travers un prisme ?", "sa lumière est monochromatique."),
  ("Classer rouge, vert, violet selon leur déviation par un prisme.", "rouge < vert < violet."),
  ("Citer une utilisation et un danger des UV.", "stérilisation de l’eau ; coups de soleil et cancers de la peau.")])

B("Mécanique – Chapitre 2 : Les forces",
 "Un âne tire une charrette pendant qu’un homme la pousse. Comment représenter et additionner ces actions ?",
 [("I. Effets et caractéristiques", [
   "Une force peut mettre en mouvement, modifier un mouvement ou déformer un objet.",
   "Caractéristiques : point d’application, direction (droite d’action), sens, valeur (newton N, mesurée au dynamomètre).",
   "Représentation : un vecteur (flèche) à l’échelle."]),
  ("II. Le poids", [
   "Action à distance de la Terre ; direction verticale, vers le bas ; appliqué au centre de gravité.",
   "P = m × g (g ≈ 9,8 N/kg)."]),
  ("III. Résultante de deux forces", [
   "Même direction et même sens : R = F₁ + F₂.",
   "Même direction et sens contraires : R = |F₁ − F₂|.",
   "Perpendiculaires : R = √(F₁² + F₂²).",
   "Cas général : règle du parallélogramme."])],
 ["Force : point d’application, direction, sens, valeur.",
  "P = m g.",
  "Résultante : F₁ + F₂ ; |F₁ − F₂| ; √(F₁² + F₂²)."],
 [("Poids d’un sac de riz de 50 kg (g = 9,8 N/kg).", "P = 490 N."),
  ("Forces de 300 N et 400 N perpendiculaires : résultante ?", "√(90 000 + 160 000) = 500 N."),
  ("Deux enfants tirent une corde en sens contraires avec 120 N et 90 N. Résultante ?", "30 N dans le sens de la force de 120 N.")])

B("Mécanique – Chapitre 2 : Équilibre d’un solide et poussée d’Archimède",
 "Pourquoi un bateau en fer flotte-t-il alors qu’un clou coule ?",
 [("I. Équilibre sous deux forces", [
   "Un solide soumis à deux forces est en équilibre si elles ont même direction, sens contraires et même valeur.",
   "Ressort : tension T = k × Δl (k : raideur en N/m) ; à l’équilibre k Δl = m g."]),
  ("II. Équilibre sous trois forces", [
   "Les trois forces sont dans un même plan, concourantes, et leur somme vectorielle est nulle : la ligne polygonale forme un triangle fermé."]),
  ("III. Poussée d’Archimède", [
   "Tout corps plongé dans un liquide subit une force verticale vers le haut égale au poids du liquide déplacé.",
   "Fₐ = ρ × V × g (ρ : masse volumique du liquide ; V : volume immergé).",
   "Le corps flotte si Fₐ peut équilibrer son poids ; il coule si son poids est plus grand."])],
 ["Deux forces : même direction, sens contraires, même valeur.",
  "Ressort : T = k Δl.",
  "Archimède : Fₐ = ρ V g."],
 [("Un ressort (k = 50 N/m) s’allonge de 4 cm sous une masse m. Calculer m (g = 10 N/kg).", "k Δl = m g ⇒ m = 50 × 0,04/10 = 0,2 kg."),
  ("Poussée d’Archimède sur un objet de 2 L totalement immergé dans l’eau (ρ = 1000 kg/m³, g = 10).", "Fₐ = 1000 × 0,002 × 10 = 20 N."),
  ("Un objet pèse 15 N et subit une poussée de 20 N quand il est entièrement immergé. Coule-t-il ?", "non : la poussée est supérieure au poids, il remonte et flotte.")])

B("Électricité – Chapitre 3 : Intensité et tension",
 "Comment mesurer le courant qui traverse une lampe et la tension à ses bornes ?",
 [("I. L’intensité du courant", [
   "Le courant est un déplacement d’électrons ; sens conventionnel : de la borne + vers la borne − à l’extérieur du générateur.",
   "Intensité I en ampères (A) ; mesurée avec un ampèremètre branché en série.",
   "I = Q/t (Q : quantité d’électricité en coulombs) ; nombre d’électrons N = Q/e (e = 1,6 × 10⁻¹⁹ C).",
   "Circuit en série : même intensité partout ; en dérivation : I = I₁ + I₂ (loi des nœuds)."]),
  ("II. La tension", [
   "Tension U en volts (V) ; mesurée avec un voltmètre branché en dérivation.",
   "Tension aux bornes d’un fil de connexion ≈ 0.",
   "En série : U = U₁ + U₂ ; en dérivation : même tension aux bornes des branches."])],
 ["Ampèremètre en série ; voltmètre en dérivation.",
  "I = Q/t ; N = Q/e.",
  "Série : U = U₁ + U₂ ; dérivation : I = I₁ + I₂."],
 [("Un courant de 0,5 A circule pendant 2 min. Quantité d’électricité et nombre d’électrons ?", "Q = 0,5 × 120 = 60 C ; N = 60/1,6 × 10⁻¹⁹ = 3,75 × 10²⁰."),
  ("Deux lampes en série : U₁ = 4 V, U₂ = 8 V. Tension du générateur ?", "12 V."),
  ("Deux lampes en dérivation : I = 1,2 A et I₁ = 0,5 A. Calculer I₂.", "0,7 A.")])

B("Électricité – Chapitre 4 : Les effets du courant électrique",
 "Un même courant peut chauffer un fer à repasser, faire tourner un ventilateur ou recouvrir un objet de métal. Comment ?",
 [("I. Effet thermique", [
   "Un conducteur traversé par un courant s’échauffe (effet Joule).",
   "Applications : radiateur, fer à repasser, lampe à incandescence, fusible."]),
  ("II. Effet magnétique", [
   "Un fil parcouru par un courant dévie une boussole (Oersted).",
   "Applications : électroaimant, sonnette, moteur électrique, haut-parleur."]),
  ("III. Effet chimique", [
   "Le courant provoque des réactions chimiques dans certaines solutions : électrolyse.",
   "Applications : galvanoplastie (dépôt de métal), charge des batteries, production de métaux."]),
  ("IV. Sécurité", [
   "Dangers : électrocution, incendies.",
   "Protection : fusible et disjoncteur (coupent le courant en cas de surintensité), prise de terre, ne pas toucher les fils avec les mains mouillées."])],
 ["Effets thermique, magnétique, chimique.",
  "Fusible et disjoncteur : contre les surintensités ; prise de terre : contre l’électrocution."],
 [("Quel effet du courant utilise un fusible ? Expliquer.", "l’effet thermique : le fil fond si l’intensité est trop forte et ouvre le circuit."),
  ("Comment montrer l’effet magnétique d’un courant ?", "on approche une boussole d’un fil parcouru par un courant : elle dévie."),
  ("Pourquoi relier la carcasse métallique d’une machine à laver à la terre ?", "en cas de défaut, le courant passe par la terre et non par l’utilisateur.")])

B("Chimie – Chapitre 1 : Structure de la matière",
 "Tout ce qui nous entoure est fait d’atomes. Comment un atome est-il constitué ?",
 [("I. L’atome", [
   "Noyau (protons + neutrons = nucléons) et électrons en mouvement autour.",
   "Charge élémentaire e = 1,6 × 10⁻¹⁹ C ; proton +e ; électron −e ; neutron 0.",
   "Masse d’un nucléon ≈ 1,67 × 10⁻²⁷ kg ; la masse de l’atome est concentrée dans le noyau.",
   "L’atome est électriquement neutre : autant d’électrons que de protons."]),
  ("II. Notation ᴬ_Z X", [
   "Z : numéro atomique (nombre de protons) ; A : nombre de masse (nucléons) ; N = A − Z neutrons.",
   "Isotopes : même Z, A différent (¹²C, ¹⁴C)."]),
  ("III. Répartition des électrons", [
   "Couches K (2 électrons au maximum), L (8), M (8 pour les premiers éléments).",
   "Ex : Na (Z = 11) : K² L⁸ M¹."]),
  ("IV. Molécules et ions", [
   "Molécule : atomes liés par des liaisons covalentes (mise en commun d’électrons).",
   "Ion : atome ou groupe ayant gagné (anion) ou perdu (cation) des électrons : Na⁺, Cl⁻."])],
 ["Z protons, A nucléons, N = A − Z.",
  "K 2, L 8, M 8.",
  "Cation : perte d’électrons ; anion : gain."],
 [("Composition de ²³₁₁Na.", "11 protons, 12 neutrons, 11 électrons."),
  ("Structure électronique de Cl (Z = 17) et de l’ion Cl⁻.", "Cl : K² L⁸ M⁷ ; Cl⁻ : K² L⁸ M⁸."),
  ("Charge du noyau de l’atome d’oxygène (Z = 8).", "8 × 1,6 × 10⁻¹⁹ = 1,28 × 10⁻¹⁸ C.")])

B("Chimie – Chapitre 2 : Quantité de matière",
 "Un verre d’eau contient des milliards de milliards de molécules. Comment compter des particules aussi nombreuses ?",
 [("I. La mole", [
   "1 mol = 6,02 × 10²³ particules (nombre d’Avogadro N_A).",
   "N = n × N_A."]),
  ("II. Masse molaire", [
   "Masse d’une mole (g/mol) : M(H) = 1 ; M(C) = 12 ; M(O) = 16.",
   "Masse molaire moléculaire : somme des masses molaires atomiques : M(H₂O) = 2 × 1 + 16 = 18 g/mol.",
   "n = m/M."]),
  ("III. Volume molaire des gaz", [
   "Vm = 22,4 L/mol (0 °C) ; 24 L/mol (20 °C).",
   "n = V/Vm."]),
  ("IV. Équation chimique", [
   "Équation équilibrée : conservation des atomes.",
   "Les quantités de matière qui réagissent sont proportionnelles aux coefficients."])],
 ["n = m/M = V/Vm = N/N_A.",
  "1 mol = 6,02 × 10²³ particules."],
 [("Quantité de matière dans 36 g d’eau.", "n = 36/18 = 2 mol."),
  ("Nombre de molécules dans 0,5 mol de CO₂.", "0,5 × 6,02 × 10²³ = 3,01 × 10²³."),
  ("Volume occupé par 0,25 mol de dioxygène à 0 °C.", "0,25 × 22,4 = 5,6 L.")])


# Rappel des figures du manuel, placées dans la section qui les explique.
def F(t, h, page, rect, caption):
    sec = next(s for s in BOARDS[t] if s["h"] == h)
    assert "fig" not in sec, (t, h)
    sec["fig"] = {"page": page, "rect": rect, "caption": caption}

_L = "Optique – Chapitre 1 : La lumière — comportement et réflexion"
F(_L, "I. Comportement de la lumière", 12, [0.12, 0.49, 0.77, 0.63], "Absorption, réflexion et transmission de la lumière")
F(_L, "II. Lois de la réflexion", 14, [0.08, 0.19, 0.92, 0.37], "Première et deuxième lois de la réflexion")
_L = "Optique – Chapitre 1 : La réfraction de la lumière"
F(_L, "I. Le phénomène", 15, [0.75, 0.10, 0.93, 0.29], "Cuillère « brisée » dans un verre d’eau")
F(_L, "II. Lois de Descartes", 18, [0.09, 0.33, 0.80, 0.71], "Réfraction : rayon incident, normale, rayon réfracté et plan d’incidence")
_L = "Optique – Chapitre 1 : Dispersion de la lumière blanche et rayonnements"
F(_L, "I. Dispersion par un prisme", 26, [0.58, 0.30, 0.94, 0.45], "Décomposition de la lumière blanche par un prisme")
F(_L, "II. Rayonnements invisibles", 27, [0.15, 0.29, 0.90, 0.42], "Spectre visible (400 à 800 nm) entre l’ultraviolet et l’infrarouge")
_L = "Mécanique – Chapitre 2 : Les forces"
F(_L, "I. Effets et caractéristiques", 39, [0.57, 0.13, 0.92, 0.32], "Représentation d’une force par un vecteur : point d’application, direction, sens, valeur")
F(_L, "III. Résultante de deux forces", 40, [0.69, 0.22, 0.95, 0.32], "Résultante R⃗ de deux forces concourantes (règle du parallélogramme)")
_L = "Mécanique – Chapitre 2 : Équilibre d’un solide et poussée d’Archimède"
F(_L, "I. Équilibre sous deux forces", 49, [0.74, 0.29, 0.93, 0.49], "Solide suspendu à un ressort : allongement Δl, tension T⃗ et poids P⃗")
F(_L, "II. Équilibre sous trois forces", 55, [0.66, 0.58, 0.94, 0.80], "Solide en équilibre sur un plan incliné : P⃗, R⃗ et f⃗")
F(_L, "III. Poussée d’Archimède", 51, [0.69, 0.55, 0.90, 0.70], "Le dynamomètre indique moins quand l’objet est plongé dans l’eau")
_L = "Électricité – Chapitre 3 : Intensité et tension"
F(_L, "I. L’intensité du courant", 65, [0.55, 0.09, 0.95, 0.25], "Loi des nœuds : I_G = I₁ + I₂")
F(_L, "II. La tension", 67, [0.70, 0.09, 0.95, 0.28], "Dipôles en dérivation : même tension U₁ = U₂ = U_AB")
_L = "Électricité – Chapitre 4 : Les effets du courant électrique"
F(_L, "I. Effet thermique", 74, [0.70, 0.15, 0.94, 0.32], "Fil de fer chauffé au rouge par le courant (effet Joule)")
F(_L, "III. Effet chimique", 75, [0.61, 0.45, 0.95, 0.76], "Électrolyse de l’eau : dihydrogène à la cathode, dioxygène à l’anode")
_L = "Chimie – Chapitre 1 : Structure de la matière"
F(_L, "IV. Molécules et ions", 94, [0.6, 0.36, 0.94, 0.52], "Cation sodium Na⁺ et anion oxygène O²⁻")
_L = "Chimie – Chapitre 2 : Quantité de matière"
F(_L, "III. Volume molaire des gaz", 103, [0.18, 0.07, 0.77, 0.25], "Une mole de gaz différents (He, NH₃, O₂) occupe le même volume")
