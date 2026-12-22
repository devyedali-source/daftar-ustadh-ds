# سبورة كاملة لكل درس من صفحات كتاب الكيمياء 6C/6D: الدرس كاملًا + رسوم في مكانها + تطبيقات بحلولها
BOARDS = {}

BOARDS["Chimie – Chapitre I : Ressources organiques naturelles et analyse élémentaire"] = [
 {"h": "Situation de départ", "lines": ["L’essence, le gaz butane et les sacs en plastique viennent tous du pétrole. Qu’est-ce que le pétrole et comment connaître la composition d’un composé organique ?"]},
 {"h": "I. Ressources naturelles", "lines": [
  "Ressource naturelle : substance ou milieu présent dans la nature et utilisé pour les besoins (énergie, alimentation, construction…).",
  "Exemples : matières minérales (eau, roches, minerais), produits biologiques (bois, poisson), sol, matières fossiles (pétrole, charbon, gaz naturel), sources d’énergie (soleil, vent)."]},
 {"h": "II. Composés organiques", "lines": [
  "Ils contiennent le plus souvent au moins un atome de carbone lié à l’hydrogène (liaison C−H).",
  "Ils sont au cœur du vivant et de l’industrie (produits dérivés du pétrole).",
  "Les combustibles fossiles fournissent plus de 80 % de l’énergie utilisée dans le monde."]},
 {"h": "III. Le pétrole brut et ses dérivés", "lines": [
  "Le pétrole (« or noir ») est un combustible non renouvelable, mélange naturel d’hydrocarbures issu de la lente dégradation de micro-organismes.",
  "Inutilisable brut : il est raffiné en carburants (essence, gazole, GPL, kérosène), fioul, bitume et matières premières de la pétrochimie (polymères : PVC, polyéthylène…).",
  "Distillation fractionnée : le pétrole chauffé s’évapore ; les constituants les plus volatils se condensent dans les étages les plus hauts de la tour, les moins volatils en bas."]},
 {"h": "IV. Analyse qualitative", "lines": [
  "Elle recherche les éléments présents dans la molécule.",
  "Combustion du butane : C₄H₁₀ + 13/2 O₂ → 4 CO₂ + 5 H₂O.",
  "Buée sur un bécher froid : formation d’eau ⇒ présence de l’élément hydrogène.",
  "Eau de chaux troublée : formation de CO₂ ⇒ présence de l’élément carbone."],
  "fig": {"page": 12, "rect": [0.25, 0.22, 0.78, 0.38], "caption": "Combustion du butane : buée et eau de chaux troublée"}},
 {"h": "V. Analyse quantitative", "lines": [
  "Composition centésimale massique : %C = 12x·100/M ; %H = y·100/M ; %O = 16z·100/M pour CₓHᵧO_z.",
  "Formule brute : 12x/%C = y/%H = 16z/%O = M/100.",
  "À partir de la combustion d’une masse m : m(C) = m(CO₂) × 12/44 ; m(H) = m(H₂O) × 2/18 ; m(O) = m − m(C) − m(H).",
  "Masse molaire d’un gaz ou d’une vapeur : M = 29·d (d : densité par rapport à l’air)."]},
 {"h": "À retenir", "lines": [
  "Pétrole : mélange d’hydrocarbures séparé par distillation fractionnée.",
  "Buée ⇒ H ; eau de chaux troublée ⇒ C.",
  "12x/%C = y/%H = 16z/%O = M/100 ; M = 29 d."]},
 {"h": "Application 1", "lines": [
  "Calculer la composition centésimale massique de l’éthanol C₂H₆O.",
  "Solution : M = 46 g·mol⁻¹ ; %C = 24 × 100/46 ≈ 52,2 % ; %H = 6 × 100/46 ≈ 13,0 % ; %O = 16 × 100/46 ≈ 34,8 %."]},
 {"h": "Application 2", "lines": [
  "La combustion complète de 3,6 g d’un composé CₓHᵧO_z donne 8,7 g de CO₂ et 3,7 g d’eau ; la densité de sa vapeur est d = 2,48. Trouver sa formule brute.",
  "Solution : m(C) = 8,7 × 12/44 ≈ 2,4 g ⇒ %C ≈ 66,7 % ; m(H) = 3,7 × 2/18 ≈ 0,4 g ⇒ %H ≈ 11,1 % ; %O ≈ 22,2 %. M = 29 × 2,48 ≈ 72 g·mol⁻¹ ⇒ x = 4, y = 8, z = 1 : C₄H₈O."]},
 {"h": "Application 3", "lines": [
  "On brûle 0,15 mol d’une essence formée de C et H ; on obtient 21,6 g d’eau et 46,2 g de CO₂. Trouver sa formule.",
  "Solution : n(CO₂) = 46,2/44 = 1,05 mol ⇒ x = 1,05/0,15 = 7 ; n(H₂O) = 21,6/18 = 1,2 mol ⇒ y = 2 × 1,2/0,15 = 16 : C₇H₁₆ (heptane)."]},
]

BOARDS["Chimie – Chapitre II : Les alcanes"] = [
 {"h": "Situation de départ", "lines": ["Le gaz de nos bouteilles de cuisine est du butane. À quelle famille appartient-il et comment le nomme-t-on ?"]},
 {"h": "I. Définition", "lines": [
  "Les alcanes sont des hydrocarbures saturés : seulement des atomes C et H reliés par des liaisons simples.",
  "Formule générale : CₙH₂ₙ₊₂.",
  "Méthane CH₄ ; éthane C₂H₆ ; propane C₃H₈ ; butane C₄H₁₀ ; pentane C₅H₁₂ ; hexane C₆H₁₄ ; heptane C₇H₁₆ ; octane C₈H₁₈ ; nonane C₉H₂₀ ; décane C₁₀H₂₂."],
  "fig": {"page": 20, "rect": [0.10, 0.235, 0.78, 0.56], "caption": "Les dix premiers alcanes linéaires"}},
 {"h": "II. Groupes alkyles et formules", "lines": [
  "En retirant un H terminal à un alcane, on obtient un groupe alkyle CₙH₂ₙ₊₁− (terminaison « -yle ») : méthyle CH₃− ; éthyle C₂H₅−.",
  "Formule développée : toutes les liaisons sont représentées ; semi-développée : seules les liaisons C−C sont dessinées.",
  "L’éthane : tétraèdres autour de chaque carbone ; rotation libre autour de la liaison C−C."],
  "fig": {"page": 25, "rect": [0.11, 0.30, 0.85, 0.44], "caption": "Molécule d’éthane : formule développée et modèles"}},
 {"h": "III. Nomenclature (règles de l’U.I.C.P.A)", "lines": [
  "1) Repérer la chaîne carbonée la plus longue (chaîne principale).",
  "2) La numéroter dans le sens qui donne les plus petits indices aux ramifications.",
  "3) Nommer les ramifications par ordre alphabétique, précédées de leur indice (préfixes di-, tri-… si plusieurs identiques).",
  "4) Terminer par le nom de l’alcane linéaire de la chaîne principale.",
  "Exemples : CH₃−CH(CH₃)−CH₂−CH₃ : 2-méthylbutane ; CH₃−CH(CH₃)−CH(CH₃)−CH₃ : 2,3-diméthylbutane."]},
 {"h": "IV. Isomérie", "lines": [
  "Isomères : même formule brute, formules semi-développées différentes.",
  "C₄H₁₀ : butane (θ_éb = −0,5 °C) et méthylpropane (−10 °C) : isomères de chaîne.",
  "C₅H₁₂ : pentane (36 °C), méthylbutane (25 °C), diméthylpropane (9 °C) : plus la chaîne est ramifiée, plus θ_éb est bas."]},
 {"h": "V. Propriétés des alcanes", "lines": [
  "Physiques : de C₁ à C₄ gazeux, à partir de C₅ liquides, à partir de C₁₇ solides ; insolubles dans l’eau.",
  "Combustion complète : CₙH₂ₙ₊₂ + (3n + 1)/2 O₂ → n CO₂ + (n + 1) H₂O. Ex. : CH₄ + 2 O₂ → CO₂ + 2 H₂O.",
  "Combustion incomplète (manque de dioxygène) : il se forme du carbone (suie) ou CO : CH₄ + O₂ → C + 2 H₂O.",
  "Substitution (à la lumière) : un H est remplacé par un halogène : CH₄ + Cl₂ → CH₃Cl + HCl, puis CH₂Cl₂, CHCl₃ (chloroforme), CCl₄."]},
 {"h": "VI. Cycloalcanes", "lines": [
  "Hydrocarbures saturés à chaîne fermée : formule générale CₙH₂ₙ ; nom : préfixe « cyclo » + nom de l’alcane (cyclopropane, cyclobutane, cyclohexane)."],
  "fig": {"page": 24, "rect": [0.27, 0.74, 0.76, 0.88], "caption": "Cyclopropane, cyclobutane et cyclohexane"}},
 {"h": "À retenir", "lines": [
  "Alcanes : CₙH₂ₙ₊₂ ; cycloalcanes : CₙH₂ₙ.",
  "Nom : indices + ramifications + nom de la chaîne principale.",
  "Combustion : CO₂ + H₂O ; substitution par Cl₂ à la lumière."]},
 {"h": "Application 1", "lines": [
  "Nommer : a) CH₃−CH(CH₃)−CH₂−CH₂−CH₃ ; b) (CH₃)₃C−CH₃.",
  "Solution : a) 2-méthylpentane ; b) 2,2-diméthylpropane."]},
 {"h": "Application 2", "lines": [
  "Un alcane a une masse molaire M = 58 g·mol⁻¹. Trouver sa formule brute et écrire ses isomères.",
  "Solution : 14n + 2 = 58 ⇒ n = 4 : C₄H₁₀ ; isomères : butane CH₃−CH₂−CH₂−CH₃ et méthylpropane CH₃−CH(CH₃)−CH₃."]},
 {"h": "Application 3", "lines": [
  "Une bouteille contient 7 kg de propane. Écrire l’équation de combustion et calculer la masse de CO₂ produite.",
  "Solution : C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O ; n(C₃H₈) = 7 000/44 ≈ 159 mol ⇒ n(CO₂) = 477 mol ⇒ m ≈ 477 × 44 ≈ 21 kg."]},
]

BOARDS["Chimie – Chapitre III : Les alcènes"] = [
 {"h": "Situation de départ", "lines": ["Les sacs en plastique sont faits de polyéthylène. De quelle molécule part-on pour les fabriquer ?"]},
 {"h": "I. Définition", "lines": [
  "Hydrocarbures insaturés non cycliques possédant une double liaison C=C.",
  "Formule générale : CₙH₂ₙ (n ≥ 2)."]},
 {"h": "II. Nomenclature", "lines": [
  "Nom de l’alcane correspondant avec la terminaison « ène », précédée de l’indice (le plus petit) du premier carbone de la double liaison.",
  "Éthène (éthylène) CH₂=CH₂ ; propène CH₂=CH−CH₃ ; but-2-ène CH₃−CH=CH−CH₃ ; hex-1-ène.",
  "Chaîne ramifiée : la chaîne principale est la plus longue contenant la double liaison, numérotée du côté le plus proche de C=C. Ex. : CH₂=C(CH₃)−CH₃ : méthylpropène."]},
 {"h": "III. Stéréo-isomérie Z/E", "lines": [
  "Même formule semi-développée mais dispositions différentes dans l’espace (pas de rotation autour de C=C).",
  "Z (cis) : les deux groupes du même côté de la double liaison ; E (trans) : de part et d’autre.",
  "Exemple : (Z)-but-2-ène et (E)-but-2-ène."],
  "fig": {"page": 38, "rect": [0.13, 0.26, 0.59, 0.60], "caption": "(E)-but-2-ène et (Z)-but-2-ène"}},
 {"h": "IV. L’éthylène", "lines": [
  "C₂H₄ : molécule plane, angles ≈ 120°, d(C=C) = 1,33 Å ; M = 28 g·mol⁻¹ ; d = 28/29 ≈ 0,97.",
  "Préparation au laboratoire : déshydratation de l’éthanol par l’acide sulfurique : C₂H₅OH → C₂H₄ + H₂O."],
  "fig": {"page": 41, "rect": [0.085, 0.45, 0.86, 0.73], "caption": "Préparation de l’éthylène par déshydratation de l’éthanol"}},
 {"h": "V. Propriétés chimiques", "lines": [
  "Combustion : CₙH₂ₙ + 3n/2 O₂ → n CO₂ + n H₂O.",
  "Addition d’un halogène (décoloration de l’eau de brome) : CH₂=CH₂ + Br₂ → CH₂Br−CH₂Br.",
  "Hydrogénation (Ni) : CₙH₂ₙ + H₂ → CₙH₂ₙ₊₂.",
  "Hydratation (H₂SO₄) : CH₂=CH₂ + H₂O → CH₃−CH₂OH.",
  "Addition de HCl ; règle de Markovnikov : H se fixe sur le carbone le plus hydrogéné : propène + H₂O → propan-2-ol (majoritaire).",
  "Polymérisation : n CH₂=CH₂ → −(CH₂−CH₂)ₙ− (polyéthylène)."]},
 {"h": "À retenir", "lines": [
  "Alcènes : CₙH₂ₙ, double liaison C=C, nom en « -ène ».",
  "Réactions d’addition : X₂, H₂, H₂O, HCl (Markovnikov) ; polymérisation."]},
 {"h": "Application 1", "lines": [
  "Nommer : a) CH₃−CH=CH−CH₂−CH₃ ; b) CH₂=C(CH₃)−CH₂−CH₃.",
  "Solution : a) pent-2-ène ; b) 2-méthylbut-1-ène."]},
 {"h": "Application 2", "lines": [
  "Écrire l’addition de HCl sur le propène et nommer les produits.",
  "Solution : CH₂=CH−CH₃ + HCl → CH₃−CHCl−CH₃ (2-chloropropane, majoritaire) + CH₂Cl−CH₂−CH₃ (1-chloropropane, minoritaire)."]},
 {"h": "Application 3", "lines": [
  "L’hydrogénation de 5,6 g d’un alcène consomme 2,24 L de H₂ (V_m = 22,4 L·mol⁻¹). Trouver sa formule brute.",
  "Solution : n(H₂) = 0,1 mol = n(alcène) ⇒ M = 5,6/0,1 = 56 g·mol⁻¹ ⇒ 14n = 56 ⇒ n = 4 : C₄H₈ (butène)."]},
]

BOARDS["Chimie – Chapitre III : Les alcynes"] = [
 {"h": "Situation de départ", "lines": ["Le soudeur utilise une flamme très chaude obtenue en brûlant l’acétylène. Qu’a de particulier cette molécule ?"]},
 {"h": "I. Définition et nomenclature", "lines": [
  "Hydrocarbures insaturés non cycliques possédant une triple liaison C≡C ; formule générale CₙH₂ₙ₋₂ (n ≥ 2).",
  "Nom : on remplace « ène » par « yne » : éthyne (acétylène) HC≡CH ; propyne HC≡C−CH₃ ; but-2-yne CH₃−C≡C−CH₃.",
  "Chaîne ramifiée : mêmes règles que les alcènes. Ex. : HC≡C−CH₂−CH(CH₃)−CH₃ : 4-méthylpent-1-yne."]},
 {"h": "II. L’acétylène", "lines": [
  "C₂H₂ : molécule linéaire (angles 180°) ; d(C≡C) = 1,2 Å ; d(C−H) = 1,06 Å.",
  "Gaz incolore, M = 26 g·mol⁻¹, d ≈ 0,9 ; peu soluble dans l’eau, très soluble dans l’acétone ; facile à liquéfier (précautions).",
  "Préparation : action de l’eau sur le carbure de calcium : CaC₂ + 2 H₂O → Ca(OH)₂ + C₂H₂."],
  "fig": {"page": 46, "rect": [0.15, 0.16, 0.67, 0.33], "caption": "Molécule linéaire d’acétylène"}},
 {"h": "III. Propriétés chimiques", "lines": [
  "Combustion : CₙH₂ₙ₋₂ + (3n − 1)/2 O₂ → n CO₂ + (n − 1) H₂O ; C₂H₂ + 5/2 O₂ → 2 CO₂ + H₂O.",
  "Addition de Cl₂ : HC≡CH + 2 Cl₂ → CHCl₂−CHCl₂ (tétrachloroéthane).",
  "Hydrogénation (Ni) : HC≡CH + 2 H₂ → CH₃−CH₃.",
  "Hydratation : HC≡CH + H₂O → CH₃−CHO (éthanal).",
  "Addition de HCl : HC≡CH + HCl → CH₂=CHCl (chlorure de vinyle) puis CH₃−CHCl₂.",
  "Trimérisation à 600 °C : 3 HC≡CH → C₆H₆ (benzène)."],
  "fig": {"page": 47, "rect": [0.485, 0.64, 0.885, 0.77], "caption": "Préparation de l’acétylène à partir du carbure de calcium"}},
 {"h": "À retenir", "lines": [
  "Alcynes : CₙH₂ₙ₋₂, triple liaison C≡C, nom en « -yne ».",
  "Acétylène : CaC₂ + 2 H₂O → C₂H₂ + Ca(OH)₂ ; additions possibles deux fois."]},
 {"h": "Application 1", "lines": [
  "Donner les formules semi-développées de : a) 3-méthylbut-1-yne ; b) 4-méthylpent-2-yne.",
  "Solution : a) HC≡C−CH(CH₃)−CH₃ ; b) CH₃−C≡C−CH(CH₃)−CH₃."]},
 {"h": "Application 2", "lines": [
  "Écrire l’addition de HCl sur le propyne (une molécule) et nommer le produit majoritaire.",
  "Solution : HC≡C−CH₃ + HCl → CH₂=CCl−CH₃ (2-chloropropène, majoritaire) + CHCl=CH−CH₃ (1-chloropropène, minoritaire)."]},
 {"h": "Application 3", "lines": [
  "Quel volume d’acétylène (V_m = 24 L·mol⁻¹) obtient-on avec 32 g de carbure de calcium (M = 64 g·mol⁻¹) ?",
  "Solution : n(CaC₂) = 32/64 = 0,5 mol = n(C₂H₂) ⇒ V = 0,5 × 24 = 12 L."]},
]

BOARDS["Chimie – Chapitre IV : Les composés aromatiques"] = [
 {"h": "Situation de départ", "lines": ["Le benzène est à la base de nombreux médicaments, colorants et insecticides. Pourquoi sa molécule est-elle si particulière ?"]},
 {"h": "I. Structure du benzène", "lines": [
  "Hydrocarbure cyclique : C₆H₆ (formule générale des aromatiques CₙH₂ₙ₋₆, n ≥ 6).",
  "Molécule plane : les 12 atomes sont dans un même plan ; angles de 120° ; d(C−C) = 1,4 Å ; d(C−H) = 1,08 Å.",
  "Les six liaisons C−C sont identiques : six électrons délocalisés, représentés par un cercle dans l’hexagone : c’est le noyau benzénique.",
  "M = 78 g·mol⁻¹ ; densité de vapeur d = 78/29 ≈ 2,69."],
  "fig": {"page": 56, "rect": [0.18, 0.21, 0.76, 0.56], "caption": "Molécule de benzène : modèles et formules"}},
 {"h": "II. Propriétés physiques", "lines": [
  "Liquide incolore à odeur forte (20 °C), d ≈ 0,9 ; se solidifie à 5,5 °C, bout à 80 °C.",
  "Non miscible à l’eau ; excellent solvant (iode, graisses)."]},
 {"h": "III. Propriétés chimiques", "lines": [
  "Combustion : C₆H₆ + 15/2 O₂ → 6 CO₂ + 3 H₂O (flamme fuligineuse).",
  "Addition de H₂ (Ni, 200 °C) : C₆H₆ + 3 H₂ → C₆H₁₂ (cyclohexane).",
  "Addition de Cl₂ (lumière) : C₆H₆ + 3 Cl₂ → C₆H₆Cl₆ (hexachlorocyclohexane).",
  "Substitution par Cl₂ (catalyseur FeCl₃) : C₆H₆ + Cl₂ → C₆H₅Cl + HCl (chlorobenzène) ; dichlorobenzène : trois isomères ortho (1,2), méta (1,3), para (1,4).",
  "Nitration (HNO₃ + H₂SO₄, < 60 °C) : C₆H₆ + HO−NO₂ → C₆H₅NO₂ + H₂O (nitrobenzène).",
  "Sulfonation : C₆H₆ + HO−SO₃H → C₆H₅SO₃H + H₂O."],
  "fig": {"page": 59, "rect": [0.12, 0.155, 0.82, 0.30], "caption": "Les trois isomères du dichlorobenzène"}},
 {"h": "IV. Quelques dérivés du benzène", "lines": [
  "Toluène C₆H₅−CH₃ ; phénol C₆H₅−OH ; acide benzoïque C₆H₅−COOH ; aniline (phénylamine) C₆H₅−NH₂.",
  "Trinitrotoluène (TNT) C₇H₅N₃O₆ : les dérivés polynitrés sont des explosifs."],
  "fig": {"page": 60, "rect": [0.08, 0.75, 0.87, 0.93], "caption": "Le trinitrotoluène (TNT)"}},
 {"h": "À retenir", "lines": [
  "Benzène C₆H₆ : plan, six électrons délocalisés.",
  "Il donne surtout des substitutions (Cl₂/FeCl₃, nitration, sulfonation), plus difficilement des additions."]},
 {"h": "Application 1", "lines": [
  "Écrire la nitration du benzène et calculer la masse de nitrobenzène obtenue à partir de 39 g de benzène (rendement 100 %).",
  "Solution : C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O ; n = 39/78 = 0,5 mol ⇒ m = 0,5 × 123 = 61,5 g."]},
 {"h": "Application 2", "lines": [
  "Quel volume de benzène (ρ = 0,9 kg·L⁻¹) faut-il pour obtenir 100 g de paradichlorobenzène (M = 147 g·mol⁻¹) avec un rendement de 80 % ?",
  "Solution : n = 100/147 ≈ 0,68 mol ; n(benzène) = 0,68/0,8 ≈ 0,85 mol ⇒ m ≈ 66,3 g ⇒ V = 66,3/900 ≈ 0,0737 L ≈ 73,7 mL."]},
 {"h": "Application 3", "lines": [
  "Calculer le volume de CO₂ (V_m = 25 L·mol⁻¹) produit par la combustion de 7,8 g de benzène.",
  "Solution : n = 0,1 mol ⇒ n(CO₂) = 0,6 mol ⇒ V = 15 L."]},
]

BOARDS["Chimie – Chapitre V : Fonctions oxygénées et amines"] = [
 {"h": "Situation de départ", "lines": ["Le vinaigre, l’alcool de pharmacie, le dissolvant pour vernis et l’odeur de la banane correspondent à des familles chimiques différentes. Comment les reconnaître ?"]},
 {"h": "I. Alcools R−OH", "lines": [
  "Groupe hydroxyle −OH sur un carbone tétragonal ; formule brute CₙH₂ₙ₊₂O.",
  "Nom : alcane avec le suffixe « -ol » et l’indice du carbone fonctionnel (propan-2-ol).",
  "Classes : primaire R−CH₂OH ; secondaire R−CHOH−R’ ; tertiaire R−C(OH)(R’)−R’’."]},
 {"h": "II. Composés carbonylés et acides", "lines": [
  "Aldéhyde R−CHO (CₙH₂ₙO) : suffixe « -al », toujours en bout de chaîne (méthanal HCHO, éthanal CH₃CHO, propanal).",
  "Cétone R−CO−R’ (R et R’ alkyles, CₙH₂ₙO) : suffixe « -one » avec indice (propanone CH₃−CO−CH₃).",
  "Acide carboxylique R−COOH (CₙH₂ₙO₂) : « acide …oïque » (acide éthanoïque CH₃COOH)."]},
 {"h": "III. Éther-oxydes et esters", "lines": [
  "Éther-oxyde R−O−R’ (CₙH₂ₙ₊₂O) : préfixe « alkoxy » + nom de la chaîne la plus longue : CH₃−O−C₃H₇ : 1-méthoxypropane ; C₂H₅−O−C₂H₅ : éthoxyéthane.",
  "Ester R−COO−R’ (CₙH₂ₙO₂) : « …oate de …yle » : H−COO−C₂H₅ : méthanoate d’éthyle ; CH₃−COO−C₂H₅ : éthanoate d’éthyle."]},
 {"h": "IV. Les amines", "lines": [
  "Dérivées de l’ammoniac NH₃ en remplaçant des H par des groupes alkyles ; formule brute CₙH₂ₙ₊₃N.",
  "Primaire R−NH₂ : méthylamine (méthanamine) CH₃NH₂ ; propan-1-amine.",
  "Secondaire R−NH−R’ : CH₃−NH−CH₃ : N-méthylméthanamine (diméthylamine).",
  "Tertiaire R−N(R’)−R’’ : (CH₃)₃N : N,N-diméthylméthanamine (triméthylamine)."]},
 {"h": "À retenir", "lines": [
  "−OH : -ol ; −CHO : -al ; −CO− : -one ; −COOH : acide …oïque.",
  "−O− : alkoxy… ; −COO− : …oate de …yle ; −NH₂ : -amine."]},
 {"h": "Application 1", "lines": [
  "Donner la fonction et le nom : a) CH₃−CH₂−CH₂−CH₂OH ; b) C₂H₅−O−C₃H₇ ; c) CH₃−CH₂−CH(CH₃)−CHO.",
  "Solution : a) alcool, butan-1-ol ; b) éther-oxyde, 1-éthoxypropane ; c) aldéhyde, 2-méthylbutanal."]},
 {"h": "Application 2", "lines": [
  "Même question : a) CH₃−CO−CH₂−CH₂−CH₃ ; b) CH₃−CH₂−CH₂−COOH ; c) CH₃−CH₂−COO−CH₃.",
  "Solution : a) cétone, pentan-2-one ; b) acide carboxylique, acide butanoïque ; c) ester, propanoate de méthyle."]},
 {"h": "Application 3", "lines": [
  "Nommer et classer les amines : a) CH₃−CH₂−NH₂ ; b) CH₃−NH−CH₂−CH₃ ; c) (CH₃)₂N−C₂H₅.",
  "Solution : a) éthanamine, primaire ; b) N-méthyléthanamine, secondaire ; c) N,N-diméthyléthanamine, tertiaire."]},
]

BOARDS["Chimie – Chapitre V : Isomérie"] = [
 {"h": "Situation de départ", "lines": ["L’éthanol et le méthoxyméthane ont la même formule C₂H₆O ; pourtant l’un est un liquide qu’on boit et l’autre un gaz. Comment est-ce possible ?"]},
 {"h": "I. Définition", "lines": [
  "Des isomères ont la même formule brute mais des formules semi-développées ou des structures spatiales différentes ; leurs propriétés sont différentes."]},
 {"h": "II. Isomérie de constitution", "lines": [
  "De chaîne : squelette carboné différent. C₄H₁₀ : butane et méthylpropane ; C₄H₁₀O : butan-1-ol et 2-méthylpropan-1-ol.",
  "De position : même chaîne, groupe fonctionnel à une autre place. C₃H₈O : propan-1-ol et propan-2-ol.",
  "De fonction : groupes fonctionnels différents. C₂H₆O : éthanol CH₃−CH₂−OH (alcool) et méthoxyméthane CH₃−O−CH₃ (éther-oxyde)."]},
 {"h": "III. Stéréo-isomérie de conformation", "lines": [
  "Même formule plane, structures spatiales différentes obtenues par rotation autour des liaisons simples (ex. éthane éclipsé et décalé, projection de Newman).",
  "Ce sont des conformations d’une même molécule, non isolables."],
  "fig": {"page": 75, "rect": [0.15, 0.47, 0.75, 0.83], "caption": "Conformations éclipsée et décalée de l’éthane"}},
 {"h": "IV. Stéréo-isomérie de configuration", "lines": [
  "Énantiomères : images l’une de l’autre dans un miroir, non superposables ; molécule chirale grâce à un carbone asymétrique C* (4 groupes différents). Ex. : acide lactique CH₃−C*H(OH)−COOH.",
  "Diastéréo-isomères Z/E : autour d’une double liaison portant deux groupes différents sur chaque carbone ; Z : H du même côté, E : de part et d’autre ((2Z)- et (2E)-but-2-ène)."],
  "fig": {"page": 76, "rect": [0.10, 0.24, 0.84, 0.45], "caption": "Deux énantiomères, images l’un de l’autre dans un miroir"}},
 {"h": "À retenir", "lines": [
  "Constitution : chaîne, position, fonction.",
  "Configuration : énantiomères (C*) et isomères Z/E ; conformation : rotation autour des liaisons simples."]},
 {"h": "Application 1", "lines": [
  "Écrire et nommer les isomères de formule C₃H₈O ; préciser le type d’isomérie.",
  "Solution : propan-1-ol et propan-2-ol (position) ; méthoxyéthane CH₃−O−C₂H₅ (fonction)."]},
 {"h": "Application 2", "lines": [
  "Le butan-2-ol CH₃−CHOH−CH₂−CH₃ possède-t-il un carbone asymétrique ?",
  "Solution : oui, le carbone 2 porte H, OH, CH₃ et C₂H₅ (quatre groupes différents) : la molécule existe sous deux formes énantiomères."]},
 {"h": "Application 3", "lines": [
  "Le but-1-ène et le but-2-ène présentent-ils l’isomérie Z/E ?",
  "Solution : but-1-ène CH₂=CH−C₂H₅ : non (le carbone 1 porte deux H) ; but-2-ène CH₃−CH=CH−CH₃ : oui, (Z) et (E)."]},
]

BOARDS["Chimie – Chapitre VI : Oxydoréduction — définitions et couples"] = [
 {"h": "Situation de départ", "lines": ["Un clou en fer plongé dans une solution bleue de sulfate de cuivre se couvre de cuivre rouge. Que se passe-t-il entre le fer et les ions cuivre ?"]},
 {"h": "I. Métaux et ions métalliques", "lines": [
  "Les métaux conduisent l’électricité et la chaleur grâce à leurs électrons libres ; ils ont une structure cristalline et un éclat métallique.",
  "Ils perdent facilement des électrons pour donner des cations : Fe²⁺, Fe³⁺, Cu²⁺, Zn²⁺, Ag⁺, Al³⁺, Na⁺… (métaux électropositifs).",
  "Tests (soude) : Cu²⁺ précipité bleu ; Fe²⁺ précipité vert ; Fe³⁺ précipité rouille ; Zn²⁺ précipité blanc soluble dans un excès."]},
 {"h": "II. Deux expériences", "lines": [
  "Zinc + acide chlorhydrique : dégagement de H₂ (détonation à la flamme) et formation d’ions Zn²⁺ : Zn → Zn²⁺ + 2e⁻ ; 2H⁺ + 2e⁻ → H₂ ; bilan : Zn + 2H⁺ → Zn²⁺ + H₂.",
  "Cuivre + nitrate d’argent : dépôt d’argent et solution bleue : Cu → Cu²⁺ + 2e⁻ ; Ag⁺ + e⁻ → Ag ; bilan : Cu + 2Ag⁺ → Cu²⁺ + 2Ag."],
  "fig": {"page": 82, "rect": [0.575, 0.10, 0.86, 0.29], "caption": "Action de l’acide chlorhydrique sur le zinc"}},
 {"h": "III. Définitions", "lines": [
  "Oxydoréduction : réaction avec transfert d’électrons du réducteur vers l’oxydant.",
  "Réducteur : espèce qui cède des électrons ; oxydant : espèce qui capte des électrons.",
  "Oxydation : perte d’électrons ; réduction : gain d’électrons."]},
 {"h": "IV. Nombre d’oxydation (n.o.)", "lines": [
  "Électronégativité : tendance d’un atome à attirer les électrons d’une liaison (échelle de Pauling : F 4 ; O 3,5 ; Cl 3,2 ; N 3 ; H 2,2).",
  "Règles : n.o.(H) = +I ; n.o.(O) = −II ; corps simple : 0 ; ion monoatomique : sa charge ; somme des n.o. = charge de l’espèce (0 pour une molécule).",
  "Oxydation : le n.o. d’un élément augmente ; réduction : il diminue.",
  "Dans une réaction rédox, la diminution totale des n.o. de l’oxydant égale l’augmentation totale des n.o. du réducteur."]},
 {"h": "V. Couple oxydant/réducteur", "lines": [
  "Un oxydant et le réducteur conjugué forment un couple Ox/Red : Ox + n e⁻ ⇄ Red. Ex. Cu²⁺/Cu ; Zn²⁺/Zn ; H⁺/H₂ ; Fe³⁺/Fe²⁺.",
  "Demi-équation : équilibrer l’élément, puis O avec H₂O, H avec H⁺, enfin les charges avec e⁻ : MnO₄⁻ + 8H⁺ + 5e⁻ ⇄ Mn²⁺ + 4H₂O.",
  "Équation-bilan : combiner deux demi-équations pour que les électrons s’éliminent."]},
 {"h": "À retenir", "lines": [
  "Réducteur cède des e⁻ (s’oxyde) ; oxydant capte des e⁻ (se réduit).",
  "Ox + n e⁻ ⇄ Red ; n.o. ↗ = oxydation, n.o. ↘ = réduction."]},
 {"h": "Application 1", "lines": [
  "Calculer le n.o. du manganèse dans MnO₄⁻ et du chrome dans Cr₂O₇²⁻.",
  "Solution : x + 4(−2) = −1 ⇒ x = +VII ; 2x + 7(−2) = −2 ⇒ x = +VI."]},
 {"h": "Application 2", "lines": [
  "Écrire les demi-équations et le bilan de la réaction entre le fer et les ions Cu²⁺.",
  "Solution : Fe → Fe²⁺ + 2e⁻ ; Cu²⁺ + 2e⁻ → Cu ; bilan : Fe + Cu²⁺ → Fe²⁺ + Cu (le fer est oxydé, Cu²⁺ est réduit)."]},
 {"h": "Application 3", "lines": [
  "On plonge 1,3 g de zinc dans un excès d’acide chlorhydrique. Calculer le volume de H₂ dégagé (M(Zn) = 65 g·mol⁻¹, V_m = 24 L·mol⁻¹).",
  "Solution : n(Zn) = 0,02 mol = n(H₂) ⇒ V = 0,02 × 24 = 0,48 L."]},
]

BOARDS["Chimie – Chapitre VI : Classification des couples et prévision des réactions"] = [
 {"h": "Situation de départ", "lines": ["Le fer réagit avec les ions cuivre, mais le cuivre ne réagit pas avec les ions fer. Comment prévoir qu’une réaction rédox aura lieu ?"]},
 {"h": "I. Comparaison de deux couples", "lines": [
  "Fer dans CuSO₄ : dépôt de cuivre, la solution se décolore : Cu²⁺ + Fe → Fe²⁺ + Cu.",
  "Cuivre dans FeSO₄ : aucune réaction.",
  "Le fer est plus réducteur que le cuivre ; Cu²⁺ est plus oxydant que Fe²⁺.",
  "Plus l’oxydant d’un couple est fort, plus son réducteur conjugué est faible."]},
 {"h": "II. Classification électrochimique", "lines": [
  "Un métal M₁ est plus réducteur que M₂ s’il réagit avec les ions M₂ⁿ⁺.",
  "Couple H⁺/H₂ : 2H⁺ + 2e⁻ ⇄ H₂. Les ions H⁺ oxydent Pb, Ni, Fe, Zn, Al, Mg… mais pas Cu, Ag, Hg, Pt, Au.",
  "Classement (pouvoir oxydant croissant vers le haut) : … Mg²⁺/Mg, Al³⁺/Al, Zn²⁺/Zn, Fe²⁺/Fe, Ni²⁺/Ni, Pb²⁺/Pb, H⁺/H₂, Cu²⁺/Cu, Ag⁺/Ag, Au³⁺/Au."],
  "fig": {"page": 91, "rect": [0.60, 0.61, 0.92, 0.89], "caption": "Classification électrochimique des couples ion métallique/métal"}},
 {"h": "III. Prévision des réactions : règle du gamma", "lines": [
  "La réaction naturelle se fait entre l’oxydant le plus fort et le réducteur le plus fort ; elle donne l’oxydant et le réducteur les plus faibles.",
  "Placer les deux couples sur l’axe (oxydant le plus fort en haut, oxydants à gauche) ; le tracé en forme de γ donne les réactifs (branche descendante) et les produits.",
  "Exemple : Cu²⁺/Cu au-dessus de Fe²⁺/Fe ⇒ Cu²⁺ + Fe → Fe²⁺ + Cu."],
  "fig": {"page": 92, "rect": [0.62, 0.11, 0.86, 0.36], "caption": "Règle du gamma"}},
 {"h": "IV. Dosage d’oxydoréduction (manganimétrie)", "lines": [
  "On dose les ions Fe²⁺ (bécher, milieu acide) par le permanganate MnO₄⁻ violet (burette).",
  "MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O ; Fe²⁺ → Fe³⁺ + e⁻ (× 5).",
  "Bilan : 5Fe²⁺ + MnO₄⁻ + 8H⁺ → 5Fe³⁺ + Mn²⁺ + 4H₂O.",
  "Équivalence : la première goutte de MnO₄⁻ en excès donne une teinte rose persistante ; n(Fe²⁺) = 5 n(MnO₄⁻) ⇒ C₁V₁ = 5 C₂V₂.",
  "En général : n₂·C_ox·V_ox = n₁·C_red·V_red (n : nombres d’électrons échangés)."],
  "fig": {"page": 93, "rect": [0.69, 0.33, 0.905, 0.455], "caption": "Dosage des ions Fe²⁺ par le permanganate : avant et à l’équivalence (teinte rose persistante)"}},
 {"h": "À retenir", "lines": [
  "Oxydant fort ↔ réducteur conjugué faible.",
  "Règle du gamma : oxydant le plus fort + réducteur le plus fort.",
  "Dosage Fe²⁺/MnO₄⁻ : C(Fe²⁺)·V = 5·C(MnO₄⁻)·V_E."]},
 {"h": "Application 1", "lines": [
  "Une lame de zinc est plongée dans une solution de sulfate de cuivre. Y a-t-il réaction ? Écrire le bilan.",
  "Solution : Zn est plus réducteur que Cu (Zn²⁺/Zn plus bas) : Cu²⁺ + Zn → Zn²⁺ + Cu ; dépôt de cuivre, la solution se décolore."]},
 {"h": "Application 2", "lines": [
  "Un acide chlorhydrique attaque-t-il l’argent ? le magnésium ?",
  "Solution : l’argent est au-dessus de H⁺/H₂ : pas de réaction ; le magnésium est en dessous : Mg + 2H⁺ → Mg²⁺ + H₂."]},
 {"h": "Application 3", "lines": [
  "On dose V₁ = 20 mL d’une solution de Fe²⁺ ; l’équivalence est obtenue pour V₂ = 12 mL de MnO₄⁻ à 0,02 mol·L⁻¹. Calculer C₁.",
  "Solution : C₁ = 5 C₂V₂/V₁ = 5 × 0,02 × 12/20 = 0,06 mol·L⁻¹."]},
]

BOARDS["Chimie – Chapitre VII : Piles et potentiels d’oxydoréduction"] = [
 {"h": "Situation de départ", "lines": ["Une pile de lampe torche produit du courant sans être branchée. D’où vient cette énergie électrique ?"]},
 {"h": "I. Principe d’une pile", "lines": [
  "Une réaction rédox spontanée transfère des électrons du réducteur à l’oxydant.",
  "Dans une pile, on sépare les deux couples et les électrons passent par un circuit extérieur : l’énergie chimique devient énergie électrique."]},
 {"h": "II. La pile Daniell (zinc/cuivre)", "lines": [
  "Demi-pile 1 : lame de zinc dans ZnSO₄ ; demi-pile 2 : lame de cuivre dans CuSO₄ ; reliées par un pont salin (KCl ou KNO₃).",
  "Pôle + : cuivre (cathode, réduction) : Cu²⁺ + 2e⁻ → Cu.",
  "Pôle − : zinc (anode, oxydation) : Zn → Zn²⁺ + 2e⁻.",
  "Bilan : Cu²⁺ + Zn → Zn²⁺ + Cu ; notation : (−) Zn | Zn²⁺ || Cu²⁺ | Cu (+).",
  "Le pont salin assure la neutralité électrique de chaque demi-pile (migration des ions).",
  "f.é.m. mesurée : E = 1,10 V."],
  "fig": {"page": 103, "rect": [0.44, 0.29, 0.90, 0.61], "caption": "Fonctionnement de la pile Daniell"}},
 {"h": "III. Potentiel d’oxydoréduction", "lines": [
  "Référence : électrode standard à hydrogène (ESH), potentiel 0 V (pH = 0, P = 1 bar) ; en pratique : électrode au calomel saturé (E = 0,24 V).",
  "Potentiel du couple Mⁿ⁺/M : f.é.m. de la pile {couple ; ESH} ; standard E° si [Mⁿ⁺] = 1 mol·L⁻¹.",
  "Exemples : Ag⁺/Ag 0,80 V ; Cu²⁺/Cu 0,34 V ; H⁺/H₂ 0 V ; Pb²⁺/Pb −0,13 V ; Fe²⁺/Fe −0,44 V ; Zn²⁺/Zn −0,76 V.",
  "Plus E° est grand, plus l’oxydant est fort ; plus E° est petit, plus le réducteur est fort.",
  "f.é.m. d’une pile : E = E°(pôle +) − E°(pôle −) ; le pôle + est le couple de plus haut potentiel.",
  "La réaction spontanée se fait entre l’oxydant du couple de plus haut E° et le réducteur du couple de plus bas E° ; elle est pratiquement totale si ΔE° ≥ 0,3 V."],
  "fig": {"page": 104, "rect": [0.69, 0.53, 0.91, 0.82], "caption": "Échelle des potentiels standard"}},
 {"h": "IV. Piles commerciales", "lines": [
  "Pile Leclanché (zinc-carbone), piles alcalines, piles au lithium.",
  "Énergie électrique fournie : W = E·I·t (ou Q·E)."]},
 {"h": "À retenir", "lines": [
  "Pôle + : réduction (cathode) ; pôle − : oxydation (anode).",
  "E = E°(+) − E°(−) ; Daniell : 1,10 V.",
  "Oxydant le plus fort (E° haut) + réducteur le plus fort (E° bas)."]},
 {"h": "Application 1", "lines": [
  "On réalise la pile Ni²⁺/Ni (−0,23 V) et Ag⁺/Ag (0,80 V). Donner ses pôles, sa f.é.m. et la réaction de fonctionnement.",
  "Solution : pôle + argent, pôle − nickel ; E = 0,80 − (−0,23) = 1,03 V ; Ni → Ni²⁺ + 2e⁻ ; Ag⁺ + e⁻ → Ag ; bilan : 2Ag⁺ + Ni → 2Ag + Ni²⁺."]},
 {"h": "Application 2", "lines": [
  "Le diiode (I₂/I⁻ : 0,54 V) oxyde-t-il le fer (Fe²⁺/Fe : −0,44 V) ? Écrire le bilan.",
  "Solution : oui, E°(I₂/I⁻) > E°(Fe²⁺/Fe) : Fe + I₂ → Fe²⁺ + 2I⁻."]},
 {"h": "Application 3", "lines": [
  "Les ions Fe³⁺ (Fe³⁺/Fe²⁺ : 0,68 V) oxydent-ils les ions iodure ? Écrire le bilan.",
  "Solution : oui, 0,68 V > 0,54 V : 2Fe³⁺ + 2I⁻ → 2Fe²⁺ + I₂."]},
]

BOARDS["Chimie – Chapitre VII : Électrolyse"] = [
 {"h": "Situation de départ", "lines": ["Comment fabrique-t-on l’eau de Javel, le dichlore et la soude à partir de l’eau salée ? Et pourquoi les bateaux portent-ils des blocs de zinc ?"]},
 {"h": "I. Définition", "lines": [
  "L’électrolyse est l’ensemble des réactions produites par le passage d’un courant électrique dans une solution.",
  "C’est une réaction rédox forcée, inverse de la réaction spontanée ; elle exige une tension minimale.",
  "À la cathode (−) : réduction ; à l’anode (+) : oxydation."]},
 {"h": "II. Électrolyse d’une solution de chlorure de sodium", "lines": [
  "Tube en U, électrodes inertes, solution de NaCl (0,1 mol·L⁻¹), tension > 2 V.",
  "Anode : dégagement de dichlore (décolore l’indigo) : 2Cl⁻ → Cl₂ + 2e⁻.",
  "Cathode : dégagement de dihydrogène ; le BBT devient bleu (OH⁻) : 2H₂O + 2e⁻ → H₂ + 2OH⁻ (Na⁺ n’est pas réduit).",
  "Bilan : 2H₂O + 2Cl⁻ → H₂ + Cl₂ + 2OH⁻ : on obtient H₂, Cl₂ et la soude."],
  "fig": {"page": 109, "rect": [0.59, 0.47, 0.93, 0.85], "caption": "Électrolyse d’une solution de chlorure de sodium dans un tube en U"}},
 {"h": "III. Applications de l’électrolyse", "lines": [
  "Préparation ou purification de métaux (zinc, aluminium ; purification du cuivre à anode soluble).",
  "Préparation de dichlore, dihydrogène et soude.",
  "Dépôts métalliques (galvanoplastie) : l’objet à recouvrir est la cathode.",
  "Recharge des accumulateurs."]},
 {"h": "IV. Corrosion et protection", "lines": [
  "Corrosion : destruction lente d’un métal par l’eau et l’air (humidité, sel) ; les impuretés créent de petites piles.",
  "Métaux précieux (or, platine) peu réducteurs : peu attaqués ; aluminium et zinc : couche d’oxyde protectrice ; fer : rouille poreuse.",
  "Protection : revêtement (peinture, vernis), métal résistant (chrome, étain), anode sacrificielle en zinc (fer galvanisé, coques de navires), passivation."]},
 {"h": "À retenir", "lines": [
  "Électrolyse : réaction forcée ; cathode = réduction, anode = oxydation.",
  "NaCl aqueux : Cl₂ à l’anode, H₂ et OH⁻ à la cathode.",
  "Protection du fer par le zinc, plus réducteur."]},
 {"h": "Application 1", "lines": [
  "Pourquoi les ions Na⁺ ne sont-ils pas réduits à la cathode lors de l’électrolyse de NaCl aqueux ?",
  "Solution : E°(Na⁺/Na) = −2,7 V est très bas ; l’eau (E° ≈ 0 V) est réduite plus facilement : 2H₂O + 2e⁻ → H₂ + 2OH⁻."]},
 {"h": "Application 2", "lines": [
  "On veut cuivrer un objet par électrolyse d’une solution de CuSO₄. Quelle électrode est l’objet ? Écrire la réaction à cette électrode.",
  "Solution : l’objet est la cathode (pôle −) : Cu²⁺ + 2e⁻ → Cu (dépôt de cuivre)."]},
 {"h": "Application 3", "lines": [
  "Expliquer pourquoi on fixe des blocs de zinc sur la coque en acier d’un bateau.",
  "Solution : le zinc est plus réducteur que le fer (E° = −0,76 V < −0,44 V) : c’est lui qui s’oxyde (Zn → Zn²⁺ + 2e⁻) et protège le fer ; il faut le remplacer régulièrement."]},
]
