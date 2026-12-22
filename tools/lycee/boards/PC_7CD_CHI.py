# سبورة كاملة لكل درس من صفحات كتاب الكيمياء 7C/7D: الدرس كاملًا + رسوم في مكانها + تطبيقات بحلولها
BOARDS = {}

BOARDS["Chimie – Chapitre I : Les alcools — classes, nomenclature, obtention"] = [
 {"h": "Situation de départ", "lines": ["L’alcool de pharmacie, l’éthanol, est obtenu à partir du jus de dattes ou de raisin. Qu’est-ce qu’un alcool et comment le nomme-t-on ?"]},
 {"h": "I. Généralités", "lines": [
  "Un alcool est un composé organique dans lequel le groupe hydroxyle −OH est lié à un atome de carbone saturé (le carbone fonctionnel).",
  "Formule brute (monoalcool saturé non cyclique) : CₙH₂ₙ₊₂O ou CₙH₂ₙ₊₁−OH.",
  "Formule générale : R₁R₂R₃C−OH (R₁, R₂, R₃ : groupes alkyles ou atomes d’hydrogène)."]},
 {"h": "II. Nomenclature", "lines": [
  "1) Chercher la chaîne la plus longue contenant le carbone fonctionnel.",
  "2) La numéroter à partir de l’extrémité la plus proche du carbone fonctionnel.",
  "3) Nommer les ramifications, précédées du numéro de leur carbone, dans l’ordre alphabétique.",
  "4) Remplacer le « e » final de l’alcane par le suffixe « i-ol » (i : numéro du carbone fonctionnel).",
  "Exemple : CH₃−CH(OH)−CH(CH₃)−CH₂−CH₃ : 3-méthylpentan-2-ol."]},
 {"h": "III. Les classes d’alcools", "lines": [
  "Classe = nombre d’atomes de carbone liés au carbone fonctionnel.",
  "Alcool primaire : R−CH₂−OH (carbone fonctionnel lié à un carbone au plus). Ex. : CH₃−CH₂−CH(CH₃)−CH₂−OH : 2-méthylbutan-1-ol.",
  "Alcool secondaire : R₁−CH(OH)−R₂ (lié à deux carbones). Ex. : CH₃−CH₂−CH(OH)−CH₃ : butan-2-ol.",
  "Alcool tertiaire : R₁R₂R₃C−OH (lié à trois carbones). Ex. : CH₃−CH₂−C(OH)(CH₃)−CH₃ : 2-méthylbutan-2-ol."]},
 {"h": "IV. Obtention des alcools", "lines": [
  "Fermentation des jus sucrés par les levures (éthanol) : C₆H₁₂O₆ → 2 CO₂ + 2 CH₃−CH₂−OH.",
  "Hydratation des alcènes (catalyseur H⁺) : R−CH=CH₂ + H₂O → R−CH(OH)−CH₃ (majoritaire) + R−CH₂−CH₂−OH (minoritaire).",
  "Règle de Markovnikov : lors de l’addition sur un alcène dissymétrique, l’atome d’hydrogène se fixe sur le carbone le moins substitué (le plus hydrogéné).",
  "Exemple : CH₃−CH=CH₂ + H₂O → CH₃−CHOH−CH₃ (majoritaire) + CH₃−CH₂−CH₂−OH (minoritaire)."]},
 {"h": "V. Réaction avec le sodium", "lines": [
  "Réaction rapide et exothermique (l’alcool doit être pur, car le sodium réagit violemment avec l’eau).",
  "R−OH + Na → (R−O⁻ + Na⁺) + ½ H₂ (alcoolate de sodium + dihydrogène).",
  "Ex. : CH₃−CH₂−OH + Na → (CH₃−CH₂−O⁻ + Na⁺) + ½ H₂ (éthanolate de sodium)."]},
 {"h": "À retenir", "lines": [
  "Alcool : −OH sur un carbone saturé ; CₙH₂ₙ₊₂O ; nom en « -ol ».",
  "Classe : primaire (1 C), secondaire (2 C), tertiaire (3 C) liés au carbone fonctionnel.",
  "Hydratation d’un alcène : règle de Markovnikov."]},
 {"h": "Application 1", "lines": [
  "Nommer et donner la classe : a) CH₃−CH₂−CH₂−OH ; b) CH₃−CHOH−CH₃ ; c) (CH₃)₃C−OH.",
  "Solution : a) propan-1-ol, primaire ; b) propan-2-ol, secondaire ; c) 2-méthylpropan-2-ol, tertiaire."]},
 {"h": "Application 2", "lines": [
  "Un monoalcool saturé a une masse molaire M = 74 g·mol⁻¹. Trouver sa formule brute et écrire ses isomères alcools.",
  "Solution : 14n + 18 = 74 ⇒ n = 4 : C₄H₁₀O. Isomères : butan-1-ol (I), butan-2-ol (II), 2-méthylpropan-1-ol (I), 2-méthylpropan-2-ol (III)."]},
 {"h": "Application 3", "lines": [
  "Écrire l’hydratation du but-1-ène CH₃−CH₂−CH=CH₂ et nommer le produit majoritaire.",
  "Solution : CH₃−CH₂−CH=CH₂ + H₂O → CH₃−CH₂−CHOH−CH₃ (butan-2-ol, majoritaire d’après Markovnikov) + CH₃−CH₂−CH₂−CH₂−OH (butan-1-ol, minoritaire)."]},
]

BOARDS["Chimie – Chapitre I : Les alcools — oxydation et déshydratation"] = [
 {"h": "Situation de départ", "lines": ["Le vin laissé à l’air devient du vinaigre. Quelle transformation subit l’éthanol ?"]},
 {"h": "I. Oxydation complète : la combustion", "lines": [
  "Elle détruit le squelette carboné.",
  "CₙH₂ₙ₊₁−OH + (3n/2) O₂ → n CO₂ + (n + 1) H₂O.",
  "Ex. : CH₃−CH₂−OH + 3 O₂ → 2 CO₂ + 3 H₂O."]},
 {"h": "II. Oxydation ménagée", "lines": [
  "Elle conserve le squelette carboné et change seulement la fonction :",
  "alcool primaire → aldéhyde → acide carboxylique ;",
  "alcool secondaire → cétone (la cétone ne s’oxyde pas) ;",
  "alcool tertiaire : pas d’oxydation ménagée."]},
 {"h": "1. En phase gazeuse : la lampe sans flamme", "lines": [
  "Un fil de cuivre chauffé au rouge est placé au-dessus d’éthanol tiède : il reste incandescent (réaction exothermique), le papier pH indique un acide, une odeur fruitée apparaît.",
  "CH₃−CH₂−OH + ½ O₂ → CH₃−CHO (éthanal) + H₂O.",
  "CH₃−CHO + ½ O₂ → CH₃−COOH (acide éthanoïque)."],
  "fig": {"page": 28, "rect": [0.32, 0.36, 0.68, 0.55], "caption": "Expérience de la lampe sans flamme"}},
 {"h": "2. En solution aqueuse acide", "lines": [
  "Permanganate (violet → incolore) : MnO₄⁻ + 5e⁻ + 8H⁺ ⇄ Mn²⁺ + 4H₂O.",
  "Propan-1-ol (primaire) : 5 CH₃−CH₂−CH₂OH + 2 MnO₄⁻ + 6H⁺ → 5 CH₃−CH₂−CHO + 2 Mn²⁺ + 8 H₂O.",
  "Si l’oxydant est en excès, l’aldéhyde devient acide : 5 CH₃−CH₂−CHO + 2 MnO₄⁻ + 6H⁺ → 5 CH₃−CH₂−COOH + 2 Mn²⁺ + 3 H₂O.",
  "Dichromate (orange → vert) : Cr₂O₇²⁻ + 6e⁻ + 14H⁺ ⇄ 2Cr³⁺ + 7H₂O.",
  "Propan-2-ol (secondaire) : 3 CH₃−CHOH−CH₃ + Cr₂O₇²⁻ + 8H⁺ → 3 CH₃−CO−CH₃ + 2Cr³⁺ + 7H₂O (propanone)."],
  "fig": {"page": 29, "rect": [0.675, 0.75, 0.9, 0.89], "caption": "Le dichromate orange devient vert : l’alcool est oxydé"}},
 {"h": "III. Déshydratation des alcools", "lines": [
  "Intramoléculaire (alumine vers 350 °C) : alcool → alcène + eau : CH₃−CH₂−OH → CH₂=CH₂ + H₂O.",
  "Intermoléculaire (conditions plus douces) : 2 alcools → éther-oxyde + eau : 2 CH₃−CH₂−OH → CH₃−CH₂−O−CH₂−CH₃ + H₂O (éthoxyéthane)."]},
 {"h": "IV. Identification des aldéhydes et des cétones", "lines": [
  "Groupe carbonyle C=O commun aux aldéhydes R−CHO et aux cétones R−CO−R’.",
  "2,4-DNPH : précipité jaune orangé avec aldéhydes et cétones (reconnaît le carbonyle).",
  "Réactif de Schiff : coloration rose violacé avec les aldéhydes seulement (à froid, milieu neutre).",
  "Liqueur de Fehling (bleue) : à chaud, précipité rouge brique Cu₂O avec un aldéhyde.",
  "Réactif de Tollens : miroir d’argent avec un aldéhyde.",
  "Les cétones ne réagissent ni avec Fehling, ni avec Schiff, ni avec Tollens."],
  "fig": {"page": 31, "rect": [0.22, 0.74, 0.78, 0.93], "caption": "Liqueur de Fehling : bleue avant, rouge brique après chauffage avec un aldéhyde"}},
 {"h": "À retenir", "lines": [
  "I → aldéhyde → acide ; II → cétone ; III : pas d’oxydation ménagée.",
  "DNPH : carbonyle ; Fehling, Schiff, Tollens : aldéhyde seulement.",
  "Déshydratation : alcène (intramoléculaire) ou éther-oxyde (intermoléculaire)."]},
 {"h": "Application 1", "lines": [
  "Deux alcools A et B de formule C₄H₁₀O sont oxydés : A donne A₁ et B donne B₁. A₁ et B₁ précipitent avec la DNPH ; seul A₁ rosit le réactif de Schiff. Trouver les classes et les formules possibles.",
  "Solution : A₁ aldéhyde ⇒ A primaire : butan-1-ol (A₁ = butanal) ou 2-méthylpropan-1-ol (A₁ = 2-méthylpropanal). B₁ cétone ⇒ B secondaire : butan-2-ol (B₁ = butanone)."]},
 {"h": "Application 2", "lines": [
  "Écrire l’équation de combustion du propan-1-ol C₃H₇OH.",
  "Solution : n = 3 ⇒ C₃H₇OH + 9/2 O₂ → 3 CO₂ + 4 H₂O (ou 2 C₃H₇OH + 9 O₂ → 6 CO₂ + 8 H₂O)."]},
 {"h": "Application 3", "lines": [
  "Écrire les deux déshydratations possibles du propan-1-ol et nommer les produits.",
  "Solution : intramoléculaire : CH₃−CH₂−CH₂OH → CH₃−CH=CH₂ (propène) + H₂O ; intermoléculaire : 2 CH₃−CH₂−CH₂OH → C₃H₇−O−C₃H₇ (1-propoxypropane) + H₂O."]},
]

BOARDS["Chimie – Chapitre II : Chlorures d’acyle et anhydrides d’acide"] = [
 {"h": "Situation de départ", "lines": ["L’acide carboxylique réagit lentement et de façon limitée avec un alcool. Peut-on le transformer en un composé plus réactif ?"]},
 {"h": "I. Dérivés des acides carboxyliques", "lines": [
  "Les acides carboxyliques R−COOH sont des acides faibles.",
  "On peut les transformer en dérivés : esters, chlorures d’acyle, anhydrides d’acide, amides, nitriles."]},
 {"h": "II. Les chlorures d’acyle", "lines": [
  "Formule générale : R−COCl ; formule brute : CₙH₂ₙ₋₁OCl.",
  "Nom : « acide …oïque » devient « chlorure de …oyle ».",
  "Exemples : CH₃−COCl : chlorure d’éthanoyle ; CH₃−CH₂−COCl : chlorure de propanoyle.",
  "Obtention avec le chlorure de thionyle : R−COOH + SOCl₂ → R−COCl + SO₂ + HCl.",
  "Ou avec le pentachlorure de phosphore : R−COOH + PCl₅ → R−COCl + POCl₃ + HCl.",
  "Ils ont une odeur irritante et sont hydrolysés par l’eau : R−COCl + H₂O → R−COOH + HCl."]},
 {"h": "III. Les anhydrides d’acide", "lines": [
  "Formule générale : R₁−CO−O−CO−R₂ ; formule brute (symétrique) : CₙH₂ₙ₋₂O₃.",
  "Symétrique : « acide » est remplacé par « anhydride » : CH₃−CO−O−CO−CH₃ : anhydride éthanoïque (acétique).",
  "Mixte : anhydride + noms des deux acides dans l’ordre alphabétique : CH₃−CO−O−CO−C₂H₅ : anhydride éthanoïque propanoïque.",
  "Obtention : déshydratation de deux molécules d’acide (déshydratant, chauffage) : 2 R−COOH → R−CO−O−CO−R + H₂O."]},
 {"h": "IV. Estérification par un dérivé d’acide", "lines": [
  "Chlorure d’acyle + alcool → ester + HCl : réaction rapide, totale et très exothermique.",
  "Ex. : CH₃COCl + CH₃CH₂CH₂CH₂OH → CH₃COOCH₂CH₂CH₂CH₃ + HCl.",
  "Anhydride + alcool → ester + acide : réaction totale, exothermique, à température modérée (≈ 50 °C).",
  "Ex. : (CH₃CO)₂O + CH₃OH → CH₃COOCH₃ + CH₃COOH."]},
 {"h": "À retenir", "lines": [
  "Chlorure d’acyle R−COCl (chlorure de …oyle) ; anhydride R−CO−O−CO−R’.",
  "Avec un alcool, ils donnent un ester par une réaction totale (contrairement à l’acide)."]},
 {"h": "Application 1", "lines": [
  "Nommer : a) CH₃−CH₂−CH₂−COCl ; b) C₂H₅−CO−O−CO−C₂H₅.",
  "Solution : a) chlorure de butanoyle ; b) anhydride propanoïque."]},
 {"h": "Application 2", "lines": [
  "Écrire la préparation du chlorure d’éthanoyle à partir de l’acide éthanoïque par SOCl₂.",
  "Solution : CH₃−COOH + SOCl₂ → CH₃−COCl + SO₂ + HCl (deux produits gazeux s’éliminent)."]},
 {"h": "Application 3", "lines": [
  "On fait réagir le chlorure de propanoyle avec l’éthanol. Écrire l’équation, nommer l’ester et donner les caractéristiques de la réaction.",
  "Solution : CH₃−CH₂−COCl + CH₃−CH₂−OH → CH₃−CH₂−COO−CH₂−CH₃ + HCl ; propanoate d’éthyle ; réaction rapide, totale et exothermique."]},
]

BOARDS["Chimie – Chapitre II : Estérification, hydrolyse et saponification"] = [
 {"h": "Situation de départ", "lines": ["Les esters donnent leur odeur aux fruits et les huiles servent à faire du savon. Comment fabrique-t-on un ester et un savon ?"]},
 {"h": "I. Estérification et hydrolyse", "lines": [
  "Estérification : acide + alcool ⇄ ester + eau : R−COOH + R’−OH ⇄ R−COO−R’ + H₂O.",
  "Hydrolyse de l’ester : réaction inverse : R−COO−R’ + H₂O ⇄ R−COOH + R’−OH.",
  "Les deux réactions se limitent mutuellement : on obtient un équilibre chimique dynamique où les quatre corps coexistent.",
  "Les esters sont des liquides volatils, à odeur fruitée, peu solubles dans l’eau."]},
 {"h": "II. Lois des équilibres", "lines": [
  "Loi de modération (Le Chatelier) : le système évolue dans le sens qui s’oppose à la perturbation subie.",
  "Loi d’action de masse : à l’équilibre, K = [C]ᶜ[D]ᵈ / ([A]ᵃ[B]ᵇ) est constante.",
  "Estérification : K = n(ester)·n(eau) / (n(acide)·n(alcool)) ; K(hydrolyse) = 1/K(estérification).",
  "On compare Q (rapport dans l’état actuel) à K pour prévoir le sens d’évolution."]},
 {"h": "III. Rendement et caractéristiques", "lines": [
  "Rendement : r = n(ester)éq / n₀(réactif limitant).",
  "Mélange équimolaire (n₀ de chaque) : K = x_f² / (n₀ − x_f)².",
  "Estérification et hydrolyse sont lentes, limitées et athermiques.",
  "Rendement (équimolaire) : alcool primaire 67 % ; secondaire 60 % ; tertiaire 5 %."]},
 {"h": "IV. Facteurs et déplacement de l’équilibre", "lines": [
  "Température et catalyseur (H⁺, acide sulfurique) : la réaction est plus rapide, mais la composition à l’équilibre ne change pas.",
  "Excès d’un réactif : le rendement augmente (5 mol d’acide pour 1 mol d’alcool : 95 %).",
  "Éliminer l’ester ou l’eau au fur et à mesure déplace l’équilibre vers l’ester.",
  "Remplacer l’acide par un chlorure d’acyle ou un anhydride : réaction totale."]},
 {"h": "V. La saponification", "lines": [
  "Ester + base forte → ion carboxylate (savon) + alcool : R−COO−R’ + (Na⁺ + OH⁻) → (R−COO⁻ + Na⁺) + R’−OH.",
  "Ex. : CH₃−COO−C₂H₅ + (Na⁺ + OH⁻) → (CH₃COO⁻ + Na⁺) + C₂H₅OH.",
  "Les corps gras sont des triesters du glycérol ; leur saponification donne du glycérol et du savon.",
  "Caractéristiques : totale, lente, exothermique.",
  "Rendement : r = n(savon) / (3 n₀(triester)).",
  "Préparation : huile + soude concentrée + éthanol, chauffage à reflux 20 min, puis relargage dans l’eau salée et filtration."],
  "fig": {"page": 47, "rect": [0.14, 0.17, 0.9, 0.262], "caption": "Saponification d’un triester par la soude"}},
 {"h": "À retenir", "lines": [
  "Estérification / hydrolyse : lentes, limitées, athermiques ; K = n(ester)·n(eau)/(n(acide)·n(alcool)).",
  "Saponification : totale, lente, exothermique ; elle donne un savon.",
  "Meilleur rendement : excès d’un réactif, élimination d’un produit, dérivé d’acide."]},
 {"h": "Application 1", "lines": [
  "On mélange 1 mol d’acide éthanoïque et 1 mol d’éthanol. À l’équilibre il reste 1/3 mol d’acide. Calculer x_f, le rendement et K.",
  "Solution : x_f = 1 − 1/3 = 2/3 mol ; r = 2/3 ≈ 67 % ; K = (2/3)² / (1/3)² = 4."]},
 {"h": "Application 2", "lines": [
  "On hydrolyse 1 mol d’éthanoate de butyle avec 1 mol d’eau ; K(hydrolyse) = 0,25. Calculer x_f et le rendement.",
  "Solution : x_f² / (1 − x_f)² = 0,25 ⇒ x_f/(1 − x_f) = 0,5 ⇒ x_f = 1/3 ≈ 0,33 mol ; r ≈ 33 %."]},
 {"h": "Application 3", "lines": [
  "On saponifie 80,6 g de palmitine (M = 806 g·mol⁻¹) par la soude en excès ; on obtient 69,5 g de savon C₁₅H₃₁COONa (M = 278 g·mol⁻¹). Calculer le rendement.",
  "Solution : n(triester) = 80,6/806 = 0,1 mol ; n(savon) = 69,5/278 = 0,25 mol ; r = 0,25/(3 × 0,1) ≈ 0,83 = 83 % (pertes lors de l’extraction et de la purification)."]},
]

BOARDS["Chimie – Chapitre III : Les amides"] = [
 {"h": "Situation de départ", "lines": ["Les protéines de notre corps sont formées d’acides aminés reliés par des liaisons peptidiques. Quelle fonction chimique se cache derrière cette liaison ?"]},
 {"h": "I. Structure des amides", "lines": [
  "Un amide dérive d’un acide carboxylique : un atome d’azote est lié au groupe carbonyle (−CO−N<).",
  "La liaison amide est la liaison peptidique des protéines."]},
 {"h": "II. Classes d’amides", "lines": [
  "Le classement dépend du nombre de groupes R−C=O liés à l’atome d’azote :",
  "amide primaire : un seul groupe R−CO− lié à N ;",
  "amide secondaire : deux groupes R−CO− liés à N ;",
  "amide tertiaire : trois groupes R−CO− liés à N.",
  "Les groupes alkyles portés par l’azote ne comptent pas dans la classe."]},
 {"h": "III. Les amides primaires", "lines": [
  "Formule brute : CₙH₂ₙ₊₁ON ; formule générale : R−CO−NR’R’’ (R’, R’’ : H ou alkyles).",
  "Non substitué : R−CO−NH₂ ; N-substitué : R−CO−NH−R₁ ; N,N-disubstitué : R−CO−NR₁R₂.",
  "Nom : « acide …oïque » devient « …amide » : C₂H₅−CO−NH₂ : propanamide.",
  "Substituants sur l’azote : lettre N + nom du groupe, dans l’ordre alphabétique : C₂H₅−CO−NH−C₂H₅ : N-éthylpropanamide ; C₂H₅−CO−N(CH₃)(C₂H₅) : N-éthyl-N-méthylpropanamide."]},
 {"h": "IV. Obtention des amides", "lines": [
  "À partir d’un acide : réaction acide-base avec l’ammoniac ou une amine, puis déshydratation du sel par chauffage.",
  "CH₃−COOH + NH₃ → CH₃−COO⁻ + NH₄⁺ (éthanoate d’ammonium) ; à 200 °C : CH₃COO⁻ + NH₄⁺ → CH₃−CO−NH₂ + H₂O (éthanamide).",
  "À partir d’un chlorure d’acyle (rapide) : R−COCl + 2 R’−NH₂ → R−CO−NH−R’ + (R’−NH₃⁺ + Cl⁻).",
  "Ex. : CH₃−COCl + NH₃ → CH₃−CO−NH₂ + HCl.",
  "À partir d’un anhydride : (R−CO)₂O + R’−NH₂ → R−CO−NH−R’ + R−COOH."]},
 {"h": "À retenir", "lines": [
  "Amide : R−CO−N< ; nom en « -amide », substituants de N précédés de « N- ».",
  "Obtention : acide + amine (sel puis chauffage), chlorure d’acyle + amine, anhydride + amine."]},
 {"h": "Application 1", "lines": [
  "Nommer : a) CH₃−CO−NH₂ ; b) CH₃−CH₂−CO−NH−CH₃ ; c) CH₃−CH₂−CO−NH−CH₂−CH₃.",
  "Solution : a) éthanamide ; b) N-méthylpropanamide ; c) N-éthylpropanamide."]},
 {"h": "Application 2", "lines": [
  "Compléter : a) CH₃−COCl + 2 CH₃−NH₂ → … ; b) (CH₃−CO)₂O + NH₃ → …",
  "Solution : a) CH₃−CO−NH−CH₃ + (CH₃−NH₃⁺ + Cl⁻) ; b) CH₃−CO−NH₂ + CH₃−COOH."]},
 {"h": "Application 3", "lines": [
  "L’acide méthanoïque réagit avec une amine primaire E ; par chauffage du sel obtenu, on forme un amide F de formule C₃H₇ON. Trouver E et F.",
  "Solution : F = H−CO−NH−R avec R = C₂H₅ : E est l’éthylamine C₂H₅−NH₂ ; HCOOH + C₂H₅NH₂ → HCOO⁻ + C₂H₅NH₃⁺ puis, par chauffage, H−CO−NH−C₂H₅ (N-éthylméthanamide) + H₂O."]},
]

BOARDS["Chimie – Chapitre IV : Évolution quantitative d’un système chimique"] = [
 {"h": "Situation de départ", "lines": ["Certaines réactions sont instantanées, d’autres durent des jours. Comment suivre la quantité de produit formé au cours d’une réaction ?"]},
 {"h": "I. Système et transformation chimique", "lines": [
  "Système chimique : ensemble des espèces présentes pendant la transformation.",
  "Réactifs : espèces qui disparaissent (totalement ou en partie) ; produits : espèces qui apparaissent.",
  "Les atomes sont réorganisés mais conservés."]},
 {"h": "II. Classification selon la vitesse", "lines": [
  "Rapide (instantanée) : soude + ions Cu²⁺, Pb²⁺, Fe²⁺ : précipité immédiat.",
  "Lente : on peut suivre son évolution : 2 MnO₄⁻ + 6 H₃O⁺ + 5 H₂C₂O₄ → 2 Mn²⁺ + 14 H₂O + 10 CO₂ (la couleur violette disparaît en quelques minutes).",
  "Très lente : plusieurs heures ou jours (estérification).",
  "Infiniment lente : évolution non observable, système cinétiquement inerte (N₂ + 3 H₂ → 2 NH₃ sans catalyseur)."],
  "fig": {"page": 66, "rect": [0.39, 0.77, 0.74, 0.88], "caption": "Réaction lente : la couleur violette des ions MnO₄⁻ disparaît peu à peu"}},
 {"h": "III. Réaction totale ou réversible", "lines": [
  "Totale : au moins un réactif disparaît complètement.",
  "Réversible : les produits réagissent pour redonner les réactifs ; on atteint un équilibre αA + βB ⇄ δC + λD.",
  "À l’équilibre : K = [C]^δ [D]^λ / ([A]^α [B]^β) (constante d’équilibre)."],
  "fig": {"page": 67, "rect": [0.575, 0.32, 0.87, 0.455], "caption": "Courbes de formation d’un produit et de disparition d’un réactif"}},
 {"h": "IV. Avancement et tableau d’avancement", "lines": [
  "Pour aA + bB → cC + dD : quand l’avancement vaut x, il a disparu a·x mol de A et b·x mol de B et il est apparu c·x mol de C et d·x mol de D.",
  "n(A) = n₀(A) − a x ; n(B) = n₀(B) − b x ; n(C) = c x ; n(D) = d x.",
  "x = (n₀(A) − n(A))/a = (n₀(B) − n(B))/b = n(C)/c = n(D)/d (en mol).",
  "Le tableau d’avancement donne les quantités à l’état initial, en cours (x) et à l’état final (x_f)."]},
 {"h": "V. Avancement maximal et réactif limitant", "lines": [
  "Réactif limitant : celui qui disparaît totalement ; x_max = plus petite des valeurs n₀(A)/a et n₀(B)/b.",
  "Mélange stœchiométrique : n₀(A)/a = n₀(B)/b ; les deux réactifs sont limitants.",
  "Réaction totale : x_f = x_max ; réaction limitée : x_f < x_max.",
  "Taux d’avancement final : τ_f = x_f / x_max (0 ≤ τ_f ≤ 1) ; τ_f = 1 : réaction totale.",
  "Avancement volumique : y = x / V (mol·L⁻¹) ; [A] = [A]₀ − a y ; [C] = c y."]},
 {"h": "À retenir", "lines": [
  "n(A) = n₀(A) − a x ; n(C) = c x.",
  "x_max : avec le réactif limitant ; τ_f = x_f / x_max.",
  "Réaction totale : τ_f = 1 ; limitée : τ_f < 1 (équilibre, constante K)."]},
 {"h": "Application 1", "lines": [
  "On fait réagir 0,3 mol de N₂ et 0,6 mol de H₂ selon N₂ + 3 H₂ → 2 NH₃. Trouver le réactif limitant, x_max et la quantité maximale de NH₃.",
  "Solution : n₀(N₂)/1 = 0,3 ; n₀(H₂)/3 = 0,2 ⇒ H₂ limitant, x_max = 0,2 mol ; n(NH₃)max = 2 x_max = 0,4 mol ; il reste 0,1 mol de N₂."]},
 {"h": "Application 2", "lines": [
  "Pour l’estérification équimolaire (1 mol d’acide + 1 mol d’alcool), on trouve x_f = 0,67 mol. Calculer τ_f. La réaction est-elle totale ?",
  "Solution : x_max = 1 mol ; τ_f = 0,67/1 = 67 % < 100 % : réaction limitée (équilibre)."]},
 {"h": "Application 3", "lines": [
  "Dans V = 100 mL, on mélange 2·10⁻³ mol de MnO₄⁻ et 2·10⁻³ mol d’acide oxalique en excès d’ions H₃O⁺ (2 MnO₄⁻ + 6 H₃O⁺ + 5 H₂C₂O₄ → …). Trouver le réactif limitant et x_max.",
  "Solution : 2·10⁻³/2 = 10⁻³ ; 2·10⁻³/5 = 4·10⁻⁴ ⇒ H₂C₂O₄ limitant ; x_max = 4·10⁻⁴ mol ; y_max = x_max/V = 4·10⁻³ mol·L⁻¹."]},
]

BOARDS["Chimie – Chapitre V : Vitesses de réaction et temps de demi-réaction"] = [
 {"h": "Situation de départ", "lines": ["Une réaction va vite au début puis ralentit. Comment mesurer sa vitesse à un instant donné ?"]},
 {"h": "I. Notion de vitesse", "lines": [
  "La vitesse d’une réaction est la quantité de réactif transformé (ou de produit formé) par unité de temps ; elle est positive.",
  "Elle n’est pas constante : grande au début, elle diminue ensuite.",
  "Vitesse molaire : à partir des quantités de matière ; vitesse volumique : à partir des concentrations."]},
 {"h": "II. Vitesses moyennes molaires", "lines": [
  "Vitesse moyenne de la réaction entre t₁ et t₂ : V_m = Δx/Δt = (x₂ − x₁)/(t₂ − t₁) (mol·s⁻¹).",
  "Formation d’un produit P : V_m(P) = Δn_P/Δt ; disparition d’un réactif R : V_m(R) = −Δn_R/Δt.",
  "Graphiquement : coefficient directeur de la sécante entre les deux points de la courbe.",
  "V_m = V_m(R)/coefficient de R = V_m(P)/coefficient de P."]},
 {"h": "III. Vitesses instantanées", "lines": [
  "Vitesse de la réaction : V = dx/dt ; formation : V(P) = dn_P/dt ; disparition : V(R) = −dn_R/dt.",
  "Graphiquement : coefficient directeur de la tangente à la courbe à l’instant t : V = (x_B − x_A)/(t_B − t_A) avec A et B sur la tangente.",
  "À un même instant : V = dx/dt = V(R)/coef(R) = V(P)/coef(P)."],
  "fig": {"page": 82, "rect": [0.62, 0.07, 0.90, 0.23], "caption": "Vitesse instantanée : pente de la tangente à x = f(t)"}},
 {"h": "IV. Vitesses volumiques", "lines": [
  "Avancement volumique y = x/V ; vitesse volumique : V_v = dy/dt = (1/V) dx/dt (mol·L⁻¹·s⁻¹).",
  "Formation : V_v(P) = d[P]/dt ; disparition : V_v(R) = −d[R]/dt.",
  "Relation : V_v = V / V_solution."]},
 {"h": "V. Temps de demi-réaction", "lines": [
  "t₁/₂ : durée au bout de laquelle l’avancement atteint la moitié de sa valeur finale : x(t₁/₂) = x_f/2.",
  "Pour un réactif : n_R(t₁/₂) = (n₀(R) + n_f(R))/2 ; pour un produit : n_P(t₁/₂) = n_Pf/2.",
  "On le détermine graphiquement sur la courbe ; il s’exprime en secondes et renseigne sur la rapidité de la réaction."],
  "fig": {"page": 86, "rect": [0.09, 0.12, 0.90, 0.39], "caption": "Détermination graphique du temps de demi-réaction"}},
 {"h": "À retenir", "lines": [
  "V_m = Δx/Δt (sécante) ; V = dx/dt (tangente).",
  "V(R) = −dn_R/dt ; V(P) = dn_P/dt ; V = V(R)/a = V(P)/c.",
  "t₁/₂ : x = x_f/2."]},
 {"h": "Application 1", "lines": [
  "L’avancement d’une réaction vaut 2 mmol à t = 10 min et 5 mmol à t = 40 min. Calculer la vitesse moyenne.",
  "Solution : V_m = (5 − 2)/(40 − 10) = 0,1 mmol·min⁻¹."]},
 {"h": "Application 2", "lines": [
  "Pour 2 IO₃⁻ + 5 H₂O₂ + 2 H₃O⁺ → I₂ + 5 O₂ + 8 H₂O, la vitesse de la réaction est 2·10⁻⁵ mol·s⁻¹. Calculer la vitesse de disparition de H₂O₂ et de formation de O₂.",
  "Solution : V(H₂O₂) = 5 V = 10⁻⁴ mol·s⁻¹ ; V(O₂) = 5 V = 10⁻⁴ mol·s⁻¹ ; V(I₂) = V = 2·10⁻⁵ mol·s⁻¹."]},
 {"h": "Application 3", "lines": [
  "L’avancement suit x(t) = x_f · t/(t + τ) avec x_f = 6 mmol et τ = 5 min. Trouver t₁/₂ et la vitesse initiale.",
  "Solution : x = x_f/2 ⇒ t/(t + τ) = 1/2 ⇒ t₁/₂ = τ = 5 min. dx/dt = x_f τ/(t + τ)² ⇒ V₀ = x_f/τ = 6/5 = 1,2 mmol·min⁻¹."]},
]

BOARDS["Chimie – Chapitre VI : Facteurs cinétiques et catalyse"] = [
 {"h": "Situation de départ", "lines": ["Pourquoi conserve-t-on les aliments au réfrigérateur, et pourquoi la salive rend-elle le pain sucré quand on le mâche longtemps ?"]},
 {"h": "I. Facteurs cinétiques", "lines": [
  "Ce sont les paramètres qui modifient la vitesse d’une réaction : concentrations (quantités) des réactifs, température, catalyseur."]},
 {"h": "1. Influence des concentrations", "lines": [
  "Réaction : S₂O₈²⁻ + 2 I⁻ → 2 SO₄²⁻ + I₂ (le diiode colore la solution en jaune-brun).",
  "Trois béchers avec [I⁻]₀ = 0,2 ; 0,4 ; 0,8 mol·L⁻¹ et la même [S₂O₈²⁻]₀ : la coloration est plus intense là où [I⁻]₀ est plus grande.",
  "Interprétation : plus la concentration est grande, plus les chocs entre réactifs sont nombreux.",
  "Conclusion : la vitesse augmente quand les concentrations des réactifs augmentent ; elle est maximale à t = 0 puis diminue."],
  "fig": {"page": 92, "rect": [0.28, 0.65, 0.70, 0.81], "caption": "Plus [I⁻]₀ est grande, plus la solution se colore vite"}},
 {"h": "2. Influence de la température", "lines": [
  "Réaction : 2 MnO₄⁻ + 6 H⁺ + 5 H₂C₂O₄ → 2 Mn²⁺ + 8 H₂O + 10 CO₂.",
  "Durée de décoloration : 3 h 30 min à 0 °C ; 13 min à 28 °C ; 1 min 30 s à 70 °C.",
  "Interprétation : l’agitation des particules et le nombre de chocs efficaces augmentent avec la température.",
  "Conclusion : la vitesse augmente avec la température. La trempe (refroidissement brutal) bloque une réaction."]},
 {"h": "II. La catalyse", "lines": [
  "Catalyseur : espèce chimique qui accélère une réaction possible sans être consommée ; il n’apparaît pas dans l’équation-bilan.",
  "Il ne change pas l’état final : on l’atteint plus vite.",
  "Catalyse homogène : catalyseur et réactifs dans une seule phase ; hétérogène : plusieurs phases (souvent catalyseur solide) ; enzymatique : le catalyseur est une enzyme (protéine).",
  "La température et la lumière ne sont pas des catalyseurs (ce ne sont pas des espèces chimiques)."]},
 {"h": "1. Catalyse homogène", "lines": [
  "Avec quelques gouttes d’ions Fe²⁺, le diiode apparaît en 10 s au lieu de 134 s.",
  "Mécanisme : S₂O₈²⁻ + 2 Fe²⁺ → 2 SO₄²⁻ + 2 Fe³⁺ puis 2 Fe³⁺ + 2 I⁻ → 2 Fe²⁺ + I₂.",
  "Bilan : S₂O₈²⁻ + 2 I⁻ → 2 SO₄²⁻ + I₂ : le catalyseur remplace une réaction lente par plusieurs réactions rapides ; il est consommé puis régénéré."]},
 {"h": "2. Catalyse hétérogène", "lines": [
  "Un mélange H₂/O₂ ne réagit pas à froid ; avec de la mousse de platine, de la buée apparaît (formation d’eau).",
  "Oxydation ménagée de l’éthanol sur un fil de cuivre chaud : CH₃CH₂OH + ½ O₂ → CH₃CHO + H₂O, puis CH₃CHO + ½ O₂ → CH₃COOH ; la chaleur dégagée maintient le cuivre incandescent."],
  "fig": {"page": 96, "rect": [0.53, 0.355, 0.88, 0.56], "caption": "La mousse de platine catalyse la réaction H₂ + O₂"}},
 {"h": "3. Catalyse enzymatique", "lines": [
  "L’amylase de la salive catalyse l’hydrolyse de l’amidon en glucose : (C₆H₁₀O₅)ₙ + n H₂O → n C₆H₁₂O₆.",
  "Le glucose est mis en évidence par la liqueur de Fehling (précipité rouge brique de Cu₂O)."]},
 {"h": "À retenir", "lines": [
  "Vitesse ↗ si concentrations ↗, température ↗ ou catalyseur.",
  "Le catalyseur accélère sans changer l’état final ; il est régénéré.",
  "Catalyse homogène, hétérogène, enzymatique."]},
 {"h": "Application 1", "lines": [
  "Pourquoi place-t-on un prélèvement du milieu réactionnel dans l’eau glacée avant de le doser ?",
  "Solution : le refroidissement brutal (trempe) et la dilution font fortement baisser la vitesse : la réaction est pratiquement arrêtée pendant le dosage."]},
 {"h": "Application 2", "lines": [
  "Deux expériences identiques sont faites à 20 °C et à 40 °C. Comparer les vitesses initiales, les temps de demi-réaction et les avancements finaux.",
  "Solution : à 40 °C la vitesse initiale est plus grande et t₁/₂ plus petit ; l’avancement final est le même si la réaction est totale (la température ne change pas la quantité de réactif limitant)."]},
 {"h": "Application 3", "lines": [
  "Montrer que les ions Fe³⁺ peuvent aussi catalyser la réaction entre I⁻ et S₂O₈²⁻.",
  "Solution : 2 Fe³⁺ + 2 I⁻ → 2 Fe²⁺ + I₂ puis S₂O₈²⁻ + 2 Fe²⁺ → 2 SO₄²⁻ + 2 Fe³⁺ ; Fe³⁺ est régénéré et le bilan reste S₂O₈²⁻ + 2 I⁻ → 2 SO₄²⁻ + I₂."]},
]

BOARDS["Chimie – Chapitre VII : Solutions acides et basiques — pH, acides et bases forts"] = [
 {"h": "Situation de départ", "lines": ["Le jus de citron, l’eau pure et l’eau de Javel n’ont pas le même pH. Que mesure le pH et comment le calcule-t-on ?"]},
 {"h": "I. L’eau et son autoprotolyse", "lines": [
  "La molécule d’eau est coudée (angle ≈ 105°) et polaire : l’eau est un solvant polaire.",
  "L’eau pure conduit très faiblement le courant : elle contient des ions.",
  "Autoprotolyse : 2 H₂O ⇄ H₃O⁺ + OH⁻ (réaction limitée, équilibre).",
  "Produit ionique : Ke = [H₃O⁺]·[OH⁻] = 10⁻¹⁴ à 25 °C ; pKe = 14.",
  "Dans l’eau pure à 25 °C : [H₃O⁺] = [OH⁻] = 10⁻⁷ mol·L⁻¹."]},
 {"h": "II. Le pH", "lines": [
  "pH = −log[H₃O⁺] ⇔ [H₃O⁺] = 10⁻ᵖᴴ mol·L⁻¹ (grandeur sans unité, valable pour les solutions diluées).",
  "À 25 °C : solution neutre pH = 7 ; acide pH < 7 ; basique pH > 7.",
  "En solution basique : pH = pKe + log[OH⁻] = 14 + log[OH⁻].",
  "Mesure : papier pH (approximatif), indicateurs colorés (zone de virage), pH-mètre (précis)."],
  "fig": {"page": 120, "rect": [0.14, 0.32, 0.85, 0.49], "caption": "Échelle de pH et concentration en ions H₃O⁺"}},
 {"h": "Indicateurs colorés", "lines": [
  "Hélianthine : rouge / jaune, zone de virage 3,2 – 4,4.",
  "Bleu de bromothymol (BBT) : jaune / bleu, 6,0 – 7,6.",
  "Phénolphtaléine : incolore / rose, 8,2 – 10,0."],
  "fig": {"page": 121, "rect": [0.13, 0.06, 0.86, 0.29], "caption": "Couleurs et zones de virage des principaux indicateurs"}},
 {"h": "III. Lois de conservation", "lines": [
  "Électroneutralité : somme des concentrations des cations = somme des concentrations des anions (ions monochargés). Ex. NaCl : [H₃O⁺] + [Na⁺] = [OH⁻] + [Cl⁻].",
  "Conservation de la matière : C = [forme dissociée] + [forme non dissociée] (ex. C = [CH₃COO⁻] + [CH₃COOH])."]},
 {"h": "IV. Acide fort : l’acide chlorhydrique", "lines": [
  "HCl + H₂O → H₃O⁺ + Cl⁻.",
  "Solution à 10⁻² mol·L⁻¹ : pH = 2 ⇒ [H₃O⁺] = 10⁻² = C : la réaction avec l’eau est totale ([HCl] = 0).",
  "Un acide fort réagit totalement avec l’eau : HA + H₂O → H₃O⁺ + A⁻ (ex. HNO₃, HBr, HI).",
  "pH = −log Cₐ (si pH < 6)."]},
 {"h": "V. Base forte : la soude", "lines": [
  "NaOH → Na⁺ + OH⁻ (dissolution totale).",
  "Solution à 10⁻³ mol·L⁻¹ : pH = 11 ⇒ [OH⁻] = 10⁻³ = C : base forte.",
  "Une base forte réagit totalement avec l’eau en donnant OH⁻ (ex. KOH).",
  "pH = 14 + log C_b (si pH > 8)."]},
 {"h": "VI. Mélanges d’acides et de bases forts", "lines": [
  "Deux acides forts : [H₃O⁺] = (C₁V₁ + C₂V₂)/(V₁ + V₂).",
  "Deux bases fortes : [OH⁻] = (C₁V₁ + C₂V₂)/(V₁ + V₂).",
  "Acide fort + base forte : si nₐ > n_b, solution acide : [H₃O⁺] = (CₐVₐ − C_bV_b)/(Vₐ + V_b) ; si nₐ = n_b : neutre, pH = 7 ; si n_b > nₐ : basique, [OH⁻] = (C_bV_b − CₐVₐ)/(Vₐ + V_b)."]},
 {"h": "À retenir", "lines": [
  "Ke = [H₃O⁺][OH⁻] = 10⁻¹⁴ ; pH = −log[H₃O⁺].",
  "Acide fort : pH = −log Cₐ ; base forte : pH = 14 + log C_b.",
  "Électroneutralité et conservation de la matière."]},
 {"h": "Application 1", "lines": [
  "Calculer le pH d’une solution d’acide nitrique à 5·10⁻³ mol·L⁻¹ et d’une solution de potasse à 2·10⁻² mol·L⁻¹.",
  "Solution : pH = −log(5·10⁻³) ≈ 2,3 ; pH = 14 + log(2·10⁻²) ≈ 14 − 1,7 = 12,3."]},
 {"h": "Application 2", "lines": [
  "Une solution a pH = 11,8. Calculer [H₃O⁺] et [OH⁻].",
  "Solution : [H₃O⁺] = 10⁻¹¹·⁸ ≈ 1,6·10⁻¹² mol·L⁻¹ ; [OH⁻] = Ke/[H₃O⁺] = 10⁻¹⁴/1,6·10⁻¹² ≈ 6,3·10⁻³ mol·L⁻¹."]},
 {"h": "Application 3", "lines": [
  "On mélange 20 mL d’acide chlorhydrique à 0,1 mol·L⁻¹ et 10 mL de soude à 0,1 mol·L⁻¹. Calculer le pH du mélange.",
  "Solution : nₐ = 2·10⁻³ mol > n_b = 10⁻³ mol ⇒ mélange acide ; [H₃O⁺] = (2·10⁻³ − 10⁻³)/0,030 ≈ 3,3·10⁻² mol·L⁻¹ ; pH ≈ 1,5."]},
]

BOARDS["Chimie – Chapitre VIII : Couples acide/base, Ka et pKa"] = [
 {"h": "Situation de départ", "lines": ["Le vinaigre et l’acide chlorhydrique de même concentration n’ont pas le même pH. Pourquoi le vinaigre est-il moins acide ?"]},
 {"h": "I. Acide faible", "lines": [
  "Un acide faible réagit partiellement avec l’eau : AH + H₂O ⇄ A⁻ + H₃O⁺.",
  "Coefficient d’ionisation : α = [A⁻]/C (fraction des molécules ionisées).",
  "Couple acide/base conjugués : AH/A⁻.",
  "Constante d’acidité : Ka = [H₃O⁺][A⁻]/[AH] ; pKa = −log Ka.",
  "Relation de Henderson : pH = pKa + log([A⁻]/[AH]).",
  "Taux d’avancement final : τ_f = x_f/x_max = 10⁻ᵖᴴ/C."]},
 {"h": "Exemple : l’acide éthanoïque", "lines": [
  "CH₃COOH + H₂O ⇄ CH₃COO⁻ + H₃O⁺.",
  "Solution à 10⁻² mol·L⁻¹ : pH = 3,4 ⇒ [H₃O⁺] = [CH₃COO⁻] ≈ 4·10⁻⁴ mol·L⁻¹ ; [CH₃COOH] ≈ 9,6·10⁻³ mol·L⁻¹.",
  "α = 4·10⁻⁴/10⁻² = 4 % : l’acide éthanoïque est un acide faible.",
  "La dilution augmente α (déplacement de l’équilibre)."]},
 {"h": "II. Base faible", "lines": [
  "Une base faible réagit partiellement avec l’eau : B + H₂O ⇄ BH⁺ + OH⁻ ; couple BH⁺/B.",
  "Ka = [H₃O⁺][B]/[BH⁺] ; pH = pKa + log([B]/[BH⁺]).",
  "Exemple : NH₃ + H₂O ⇄ NH₄⁺ + OH⁻ ; solution à 10⁻² mol·L⁻¹ : pH = 10,6 ⇒ [OH⁻] = [NH₄⁺] ≈ 4·10⁻⁴ mol·L⁻¹ ; α = 4 % : base faible.",
  "Couple NH₄⁺/NH₃ : NH₄Cl donne une solution acide : NH₄⁺ + H₂O ⇄ NH₃ + H₃O⁺."]},
 {"h": "III. Force relative des acides et des bases", "lines": [
  "Pour un acide faible : Ka = C α²/(1 − α).",
  "Un acide est d’autant plus fort que son Ka est grand (pKa petit) ; à même concentration, la solution la plus acide (pH le plus petit) correspond à l’acide le plus fort.",
  "Une base est d’autant plus forte que le pKa de son couple est grand.",
  "La base conjuguée de l’acide le plus fort est la plus faible."],
  "fig": {"page": 143, "rect": [0.12, 0.20, 0.85, 0.42], "caption": "Classement des couples acide/base selon leur pKa"}},
 {"h": "IV. Influence de la structure", "lines": [
  "Effet inductif attracteur (atomes électronégatifs F, Cl, Br…) : il facilite la rupture de O−H : l’acide devient plus fort (acide chloroéthanoïque pKa = 2,9 ; dichloro 1,3 ; trichloro 0,7).",
  "Effet inductif répulsif (groupes alkyles) : l’acide devient plus faible (méthanoïque 3,8 ; éthanoïque 4,8 ; propanoïque 4,9).",
  "Pour les bases azotées, un groupe alkyle renforce la basicité (NH₃ pKa = 9,2 ; méthylamine 10,6 ; éthylamine 10,8)."],
  "fig": {"page": 144, "rect": [0.08, 0.08, 0.88, 0.24], "caption": "Effet inductif attracteur des atomes de chlore"}},
 {"h": "V. Domaines de prédominance", "lines": [
  "D’après pH = pKa + log([B]/[A]) :",
  "si pH < pKa, la forme acide prédomine ; si pH = pKa, [A] = [B] ; si pH > pKa, la forme basique prédomine.",
  "Une espèce est majoritaire à plus de 90 % si |pH − pKa| ≥ 1."]},
 {"h": "À retenir", "lines": [
  "Ka = [H₃O⁺][Base]/[Acide] ; pKa = −log Ka ; pH = pKa + log([Base]/[Acide]).",
  "Plus le pKa est petit, plus l’acide est fort et sa base conjuguée faible.",
  "pH < pKa : acide prédominant ; pH > pKa : base prédominante."]},
 {"h": "Application 1", "lines": [
  "Une solution d’acide méthanoïque à 0,1 mol·L⁻¹ a pH = 2,4. Montrer que l’acide est faible et calculer α et pKa.",
  "Solution : [H₃O⁺] = 10⁻²·⁴ ≈ 4·10⁻³ < 0,1 : acide faible ; α = 4·10⁻³/0,1 = 4 % ; Ka = (4·10⁻³)²/(0,1 − 0,004) ≈ 1,67·10⁻⁴ ⇒ pKa ≈ 3,8."]},
 {"h": "Application 2", "lines": [
  "Classer du plus fort au plus faible les acides : CH₃COOH (pKa 4,8), HCOOH (3,8), NH₄⁺ (9,2). Classer leurs bases conjuguées.",
  "Solution : acides : HCOOH > CH₃COOH > NH₄⁺ ; bases : NH₃ > CH₃COO⁻ > HCOO⁻."]},
 {"h": "Application 3", "lines": [
  "Une solution contient le couple CH₃COOH/CH₃COO⁻ (pKa = 4,8) à pH = 5,8. Quelle espèce prédomine ? Calculer le rapport [CH₃COO⁻]/[CH₃COOH].",
  "Solution : pH > pKa : CH₃COO⁻ prédomine ; [CH₃COO⁻]/[CH₃COOH] = 10^(pH − pKa) = 10¹ = 10."]},
]

BOARDS["Chimie – Chapitre IX : Dosages acido-basiques et solutions tampons"] = [
 {"h": "Situation de départ", "lines": ["Comment vérifier le degré d’acidité d’un vinaigre, c’est-à-dire trouver la concentration exacte de l’acide qu’il contient ?"]},
 {"h": "I. Principe du dosage", "lines": [
  "Doser une solution, c’est déterminer sa concentration à l’aide d’une solution titrante de concentration connue (versée à la burette).",
  "Équivalence : les réactifs sont dans les proportions stœchiométriques.",
  "Dosage colorimétrique : un indicateur dont la zone de virage contient le pH à l’équivalence.",
  "Dosage pH-métrique : on trace pH = f(V) et on cherche l’équivalence par la méthode des tangentes parallèles."]},
 {"h": "II. Acide fort par base forte", "lines": [
  "Réaction : H₃O⁺ + OH⁻ → 2 H₂O (rapide, totale, exothermique).",
  "À l’équivalence : Cₐ·Vₐ = C_b·V_bE ; la solution est neutre : pH_E = 7 à 25 °C ; indicateur : BBT (6,0 – 7,6).",
  "Courbe : début presque rectiligne, deux concavités, un seul point d’inflexion (l’équivalence E).",
  "pH initial = −log Cₐ ; loin après l’équivalence, pH → 14 + log C_b.",
  "Exemple : 20 mL de HCl dosés par la soude à 2·10⁻² mol·L⁻¹ ; V_bE = 10 mL ⇒ Cₐ = 10⁻² mol·L⁻¹."],
  "fig": {"page": 162, "rect": [0.415, 0.46, 0.91, 0.785], "caption": "Courbe pH = f(V_b) et méthode des tangentes parallèles"}},
 {"h": "III. Base forte par acide fort", "lines": [
  "Même réaction H₃O⁺ + OH⁻ → 2 H₂O ; à l’équivalence C_b·V_b = Cₐ·VₐE et pH_E = 7.",
  "pH initial = 14 + log C_b ; la courbe est décroissante avec un seul point d’inflexion."]},
 {"h": "IV. Acide faible par base forte", "lines": [
  "Réaction : AH + OH⁻ → A⁻ + H₂O (totale).",
  "Courbe : début curviligne, trois concavités, deux points d’inflexion : la demi-équivalence et l’équivalence.",
  "Équivalence : Cₐ·Vₐ = C_b·V_bE ; la solution est basique (pH_E > 7) à cause de la base A⁻ ; indicateur : phénolphtaléine (8,2 – 10).",
  "Demi-équivalence (V_b = V_bE/2) : [AH] = [A⁻] ⇒ pH = pKa : méthode pour mesurer le pKa.",
  "Exemple : acide éthanoïque dosé par la soude : pH_E = 8,3 ; pH à la demi-équivalence = 4,8 = pKa."],
  "fig": {"page": 166, "rect": [0.09, 0.06, 0.90, 0.40], "caption": "Dosage de l’acide éthanoïque par la soude : dispositif et courbe"}},
 {"h": "V. Base faible par acide fort", "lines": [
  "Réaction : B + H₃O⁺ → BH⁺ + H₂O.",
  "À l’équivalence la solution est acide (pH_E < 7) à cause de BH⁺ ; indicateur : rouge de méthyle (4,2 – 6,3).",
  "À la demi-équivalence : pH = pKa du couple BH⁺/B (ex. NH₄⁺/NH₃ : 9,2)."]},
 {"h": "VI. Solution tampon", "lines": [
  "Mélange équimolaire d’un acide faible et de sa base conjuguée : son pH = pKa.",
  "Son pH varie peu par ajout modéré d’un acide fort, d’une base forte ou par dilution.",
  "Préparation : x mol d’acide faible + x mol de sa base conjuguée, ou y mol d’acide faible + y/2 mol de base forte (c’est le mélange à la demi-équivalence)."]},
 {"h": "À retenir", "lines": [
  "Équivalence : Cₐ·Vₐ = C_b·V_bE.",
  "Fort/fort : pH_E = 7 ; acide faible/base forte : pH_E > 7 ; base faible/acide fort : pH_E < 7.",
  "Demi-équivalence : pH = pKa ; solution tampon : pH = pKa."]},
 {"h": "Application 1", "lines": [
  "On dose 20 mL d’acide chlorhydrique par la soude à 0,05 mol·L⁻¹ ; l’équivalence est obtenue pour 16 mL. Calculer Cₐ et le pH initial.",
  "Solution : Cₐ = C_b·V_bE/Vₐ = 0,05 × 16/20 = 0,04 mol·L⁻¹ ; pH₀ = −log 0,04 ≈ 1,4."]},
 {"h": "Application 2", "lines": [
  "On dose 10 mL d’un acide faible AH par la soude à 0,1 mol·L⁻¹ : V_bE = 12 mL et pH = 4,2 pour V_b = 6 mL. Trouver Cₐ et le pKa. Quel indicateur choisir ?",
  "Solution : Cₐ = 0,1 × 12/10 = 0,12 mol·L⁻¹ ; 6 mL = V_bE/2 ⇒ pKa = 4,2 (acide benzoïque par exemple) ; pH_E > 7 : phénolphtaléine."]},
 {"h": "Application 3", "lines": [
  "On veut préparer une solution tampon de pH = 4,8 avec l’acide éthanoïque (pKa = 4,8). On dispose de 0,02 mol d’acide. Quelle quantité de soude faut-il ajouter ?",
  "Solution : il faut [CH₃COOH] = [CH₃COO⁻] : on ajoute 0,01 mol de soude (y/2) ; il se forme 0,01 mol de CH₃COO⁻ et il reste 0,01 mol de CH₃COOH ⇒ pH = pKa = 4,8."]},
]
