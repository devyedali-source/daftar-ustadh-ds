# Série d'exercices de fin de chapitre — Chimie 6C/6D.
# k = "book" : exercice du manuel (src = page et numéro) ; "extra" : exercice du même type ; "int" : situation d'intégration.
SERIES = {}

SERIES["Chimie – Chapitre I : Ressources organiques naturelles et analyse élémentaire"] = [
 {"k": "book", "src": "p. 14, exercice résolu", "q": "La combustion complète de 3,6 g d’un composé CₓHᵧO_z fournit 8,7 g de CO₂ et 3,7 g d’eau ; la densité de sa vapeur par rapport à l’air est 2,48.\na) Composition centésimale massique. b) Masse molaire. c) Formule brute.",
  "a": "a) m(C) = 8,7 × 12/44 ≈ 2,4 g ⇒ %C ≈ 66,7 % ; m(H) = 3,7 × 2/18 ≈ 0,4 g ⇒ %H ≈ 11,1 % ; %O ≈ 22,2 %.\nb) M = 29d = 29 × 2,48 ≈ 72 g/mol.\nc) 12x/66,7 = y/11,1 = 16z/22,2 = 72/100 ⇒ x = 4, y = 8, z = 1 : C₄H₈O."},
 {"k": "book", "src": "p. 15, application", "q": "Calculer les pourcentages massiques de carbone, d’hydrogène et d’oxygène de l’éthanol C₂H₆O.",
  "a": "M = 46 g/mol. %C = 24/46 ≈ 52,2 % ; %H = 6/46 ≈ 13,0 % ; %O = 16/46 ≈ 34,8 %."},
 {"k": "book", "src": "p. 17, ex. 1", "q": "Classer en substances naturelles et synthétiques : plastique, bois, fruits, médicaments, air, colorants, essence, cuivre, verre, propane, peinture, sang, eau.",
  "a": "Naturelles : bois, fruits, air, cuivre, sang, eau (et le propane du gaz naturel). Synthétiques (fabriquées par l’homme) : plastique, médicaments, colorants, essence (issue du raffinage), verre, peinture. (Certains, comme les colorants ou les médicaments, peuvent aussi être d’origine naturelle.)"},
 {"k": "book", "src": "p. 17, ex. 2", "q": "1) Peut-on utiliser le pétrole brut tel quel ? 2) Principe de la distillation fractionnée. 3) Les dérivés du pétrole sont-ils naturels ou synthétiques ? 4) Citer deux matériaux synthétisés à partir de ces dérivés.",
  "a": "1) Non : c’est un mélange de nombreux hydrocarbures qu’il faut séparer (raffinage).\n2) On chauffe le pétrole ; les constituants se séparent selon leur température d’ébullition et se condensent à différentes hauteurs de la colonne.\n3) Les fractions obtenues par distillation sont des produits naturels séparés ; les produits obtenus ensuite par réactions chimiques sont synthétiques.\n4) Matières plastiques (polyéthylène, PVC), fibres textiles (nylon), caoutchouc synthétique…"},
 {"k": "extra", "src": "", "q": "Un hydrocarbure contient 85,7 % de carbone en masse ; sa masse molaire est 56 g/mol. Déterminer sa formule brute.",
  "a": "x = 0,857 × 56/12 = 4 ; y = 0,143 × 56/1 = 8 : C₄H₈."},
 {"k": "extra", "src": "", "q": "Comment met-on en évidence la présence de carbone et d’hydrogène dans un composé organique ?",
  "a": "On le brûle : l’eau formée (hydrogène) se condense en buée et colore en bleu le sulfate de cuivre anhydre ; le dioxyde de carbone (carbone) trouble l’eau de chaux."},
 {"k": "int", "src": "", "q": "Un laboratoire analyse un produit vendu comme « vinaigre pur ». Le composé actif contient 40,0 % de C, 6,7 % de H et 53,3 % de O ; sa masse molaire est 60 g/mol.\n1) Déterminer sa formule brute.\n2) Le produit pur est l’acide éthanoïque CH₃COOH : le résultat est-il cohérent ?",
  "a": "1) x = 0,40 × 60/12 = 2 ; y = 0,067 × 60 = 4 ; z = 0,533 × 60/16 = 2 : C₂H₄O₂.\n2) CH₃COOH a pour formule brute C₂H₄O₂ : le résultat est cohérent."},
]

SERIES["Chimie – Chapitre II : Les alcanes"] = [
 {"k": "book", "src": "p. 32, ex. 6", "q": "Une bouteille contient 6 kg de gaz C₄H₁₀ (Vm = 24 L/mol).\n1) Famille. 2) Nom et les deux formules développées. 3) Équation de combustion complète. 4) Masse molaire. 5) Nombre de moles. 6) Volume de dioxygène nécessaire.",
  "a": "1) Les alcanes.\n2) Butane : CH₃–CH₂–CH₂–CH₃ et méthylpropane CH₃–CH(CH₃)–CH₃.\n3) 2C₄H₁₀ + 13O₂ → 8CO₂ + 10H₂O.\n4) M = 58 g/mol.\n5) n = 6000/58 ≈ 103 mol.\n6) n(O₂) = 6,5 × 103 ≈ 672 mol ⇒ V ≈ 16,1 m³."},
 {"k": "book", "src": "p. 32, ex. 7", "q": "Un alcane a pour formule C₅H₁₂. 1) Formule développée et nom. 2) Masse molaire. 3) Équation de combustion équilibrée. 4) Masse de dioxygène pour 1 mol d’alcane.",
  "a": "1) CH₃–CH₂–CH₂–CH₂–CH₃ : pentane (isomères : méthylbutane, diméthylpropane).\n2) M = 72 g/mol.\n3) C₅H₁₂ + 8O₂ → 5CO₂ + 6H₂O.\n4) 8 mol, soit 256 g."},
 {"k": "book", "src": "p. 32, ex. 8", "q": "On récupère 2100 L de méthane par jour (Vm = 24 L/mol). 1) Nombre de moles. 2) Équation de combustion. 3) Moles et volume de dioxygène nécessaires.",
  "a": "1) n = 2100/24 = 87,5 mol.\n2) CH₄ + 2O₂ → CO₂ + 2H₂O.\n3) 175 mol, soit 4200 L."},
 {"k": "book", "src": "p. 32, ex. 9", "q": "Le butane est un alcane à 4 atomes de carbone : formule brute, développée et semi-développée. Formule brute d’un alcane à n atomes de carbone.",
  "a": "C₄H₁₀ ; CH₃–CH₂–CH₂–CH₃. Formule générale CₙH₂ₙ₊₂."},
 {"k": "extra", "src": "", "q": "Nommer : a) CH₃–CH(CH₃)–CH₂–CH₃ ; b) CH₃–C(CH₃)₂–CH₂–CH(CH₃)–CH₃. Écrire la formule du 3-éthyl-2-méthylhexane.",
  "a": "a) 2-méthylbutane. b) 2,2,4-triméthylpentane. 3-éthyl-2-méthylhexane : CH₃–CH(CH₃)–CH(C₂H₅)–CH₂–CH₂–CH₃."},
 {"k": "extra", "src": "", "q": "Écrire les équations de monochloration du méthane à la lumière. Combien de dérivés monochlorés donne le propane ?",
  "a": "CH₄ + Cl₂ → CH₃Cl + HCl (substitution, à la lumière ; on peut aller jusqu’à CCl₄). Le propane donne deux dérivés monochlorés : 1-chloropropane et 2-chloropropane."},
 {"k": "int", "src": "", "q": "Une famille utilise une bouteille de 12,5 kg de butane en un mois.\n1) Quelle masse de CO₂ rejette-t-elle ?\n2) Une voiture rejette environ 120 g de CO₂ par km. À combien de kilomètres en voiture cela correspond-il ?",
  "a": "1) n(C₄H₁₀) = 12 500/58 ≈ 216 mol ⇒ n(CO₂) = 4 × 216 ≈ 862 mol ⇒ m ≈ 37,9 kg.\n2) 37 900/120 ≈ 316 km."},
]

SERIES["Chimie – Chapitre III : Les alcynes"] = [
 {"k": "book", "src": "p. 53, ex. 1 (1-1)", "q": "La combustion complète de 40 mL d’un mélange de propane et de propène a nécessité 192,5 mL de dioxygène. Composition volumique du mélange ?",
  "a": "C₃H₈ + 5O₂ → 3CO₂ + 4H₂O et C₃H₆ + 9/2 O₂ → 3CO₂ + 3H₂O. Avec x mL de propane : 5x + 4,5(40 − x) = 192,5 ⇒ x = 25 mL. 62,5 % de propane et 37,5 % de propène (réponse A)."},
 {"k": "book", "src": "p. 53, ex. 1 (1-2)", "q": "1,68 g d’un alcène X fixe 2,4 g de dibrome. Identifier X parmi C₄H₈, C₈H₁₆, C₅H₁₀. (Correction : le manuel écrit « 168 g », ce qui est impossible.)",
  "a": "n(Br₂) = 2,4/160 = 0,015 mol = n(X) ⇒ M = 1,68/0,015 = 112 g/mol = 14n ⇒ n = 8 : C₈H₁₆."},
 {"k": "book", "src": "p. 53, ex. 2", "q": "Compléter : a) CH₃–CH=CH₂ + Br₂ ; b) CH₃–CH₂–CH=CH₂ + H₂O ; c) n CH₂=CHCl ; d) CH₃–CH=CH–CH₃ + H₂ (platine) ; e) HC≡CH + H₂O (Hg²⁺).",
  "a": "a) CH₃–CHBr–CH₂Br (1,2-dibromopropane).\nb) butan-2-ol (majoritaire) et butan-1-ol.\nc) –(CH₂–CHCl)ₙ– : polychlorure de vinyle (PVC).\nd) CH₃–CH₂–CH₂–CH₃ (butane).\ne) CH₂=CHOH (énol instable) → CH₃–CHO (éthanal)."},
 {"k": "book", "src": "p. 53, ex. 3", "q": "Écrire les formules de : a) 2,6-diméthylhept-3-yne ; b) 5-méthylhex-2-ène ; c) 2-méthyl-4-éthylhex-2-ène ; d) cyclohexène.",
  "a": "a) CH₃–CH(CH₃)–C≡C–CH₂–CH(CH₃)–CH₃.\nb) CH₃–CH=CH–CH₂–CH(CH₃)–CH₃.\nc) (CH₃)₂C=CH–CH(C₂H₅)–CH₂–CH₃.\nd) Cycle de 6 carbones comportant une double liaison (C₆H₁₀)."},
 {"k": "book", "src": "p. 53, ex. 4", "q": "On réalise l’addition d’eau sur le butène C₄H₈. a) Combien d’isomères du butène à chaîne non ramifiée ? b) Équations des réactions possibles ; combien de butanols différents obtient-on ?",
  "a": "a) Deux : but-1-ène et but-2-ène (le but-2-ène existant en Z et E).\nb) but-1-ène + H₂O → butan-1-ol ou butan-2-ol ; but-2-ène + H₂O → butan-2-ol. On obtient deux butanols."},
 {"k": "extra", "src": "", "q": "L’acétylène est préparé par action de l’eau sur le carbure de calcium : CaC₂ + 2H₂O → C₂H₂ + Ca(OH)₂. Quel volume d’acétylène (Vm = 24 L/mol) obtient-on avec 32 g de carbure ? Écrire l’équation de sa combustion complète.",
  "a": "n(CaC₂) = 32/64 = 0,50 mol ⇒ V(C₂H₂) = 12 L. 2C₂H₂ + 5O₂ → 4CO₂ + 2H₂O."},
 {"k": "int", "src": "", "q": "Un soudeur utilise un chalumeau oxyacétylénique. Pour 1 heure de travail il consomme 500 L d’acétylène (Vm = 24 L/mol).\n1) Quel volume de dioxygène faut-il prévoir ?\n2) Pourquoi la flamme oxyacétylénique est-elle très chaude ?",
  "a": "1) 2C₂H₂ + 5O₂ → … : V(O₂) = 2,5 × 500 = 1250 L.\n2) La combustion de l’acétylène dans le dioxygène pur libère beaucoup d’énergie (la flamme dépasse 3000 °C), ce qui permet de fondre les métaux."},
]

SERIES["Chimie – Chapitre IV : Les composés aromatiques"] = [
 {"k": "book", "src": "p. 65, ex. 1 (1, 2)", "q": "1) Le benzène se prête surtout aux réactions : d’addition, de substitution, ou à toutes les réactions ? 2) La nitration du benzène donne de l’eau et un composé de masse molaire : 123, 168 ou 120 g/mol ?",
  "a": "1) De substitution (le cycle aromatique est stable ; les additions sont difficiles).\n2) C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O ; M(C₆H₅NO₂) = 123 g/mol."},
 {"k": "book", "src": "p. 65, ex. 2", "q": "Combien de composés différents peuvent être appelés dichlorobenzène ? trichlorobenzène ? tétrachlorobenzène ?",
  "a": "Trois dans chaque cas : dichloro 1,2 ; 1,3 ; 1,4 (ortho, méta, para) ; trichloro 1,2,3 ; 1,2,4 ; 1,3,5 ; tétrachloro 1,2,3,4 ; 1,2,3,5 ; 1,2,4,5."},
 {"k": "book", "src": "p. 65, ex. 3", "q": "On réalise la bromation de 3 g de benzène (catalyseur FeBr₃, dibrome en excès) avec un rendement de 80 %. Quantité de monobromobenzène obtenue (en mol et en g) ?",
  "a": "n(C₆H₆) = 3/78 ≈ 3,85 × 10⁻² mol ; n(C₆H₅Br) = 0,80 × 3,85 × 10⁻² ≈ 3,08 × 10⁻² mol ; M = 157 g/mol ⇒ m ≈ 4,8 g."},
 {"k": "book", "src": "p. 65, ex. 4", "q": "On fait réagir 2 g de phénol avec 8 g de dibrome ; il se forme du 2,4,6-tribromophénol (réaction totale). Quantité de dérivé bromé obtenu ?",
  "a": "C₆H₅OH + 3Br₂ → C₆H₂Br₃OH + 3HBr. n(phénol) = 2/94 ≈ 2,13 × 10⁻² mol ; n(Br₂) = 8/160 = 5,0 × 10⁻² mol < 3 × 2,13 × 10⁻² : le dibrome est limitant. n = 5,0 × 10⁻²/3 ≈ 1,67 × 10⁻² mol ; M = 331 g/mol ⇒ m ≈ 5,5 g."},
 {"k": "book", "src": "p. 65, ex. 5", "q": "On fait passer 1 g de benzène vapeur avec du dihydrogène sur un catalyseur ; le produit, brûlé dans un excès de dioxygène, donne 1 g d’eau. a) Masse de CO₂ obtenue. b) Masse de benzène ayant réagi. c) Rendement.",
  "a": "C₆H₆ + 3H₂ → C₆H₁₂ puis C₆H₁₂ + 9O₂ → 6CO₂ + 6H₂O.\na) n(H₂O) = 1/18 ≈ 5,56 × 10⁻² mol = n(CO₂) ⇒ m(CO₂) ≈ 2,44 g.\nb) n(C₆H₁₂) = 9,26 × 10⁻³ mol = n(benzène ayant réagi) ⇒ 0,72 g.\nc) Rendement ≈ 72 %."},
 {"k": "extra", "src": "", "q": "Écrire l’équation de la chloration du benzène à la lumière (addition) et celle en présence de chlorure d’aluminium (substitution). Nommer les produits.",
  "a": "Addition : C₆H₆ + 3Cl₂ → C₆H₆Cl₆ (hexachlorocyclohexane). Substitution : C₆H₆ + Cl₂ → C₆H₅Cl + HCl (chlorobenzène)."},
 {"k": "int", "src": "", "q": "Le toluène (méthylbenzène) sert à fabriquer le TNT (trinitrotoluène) par trinitration.\n1) Écrire l’équation de la réaction (C₆H₅CH₃ + 3HNO₃).\n2) Quelle masse de TNT obtient-on à partir de 46 kg de toluène avec un rendement de 90 % ?",
  "a": "1) C₆H₅CH₃ + 3HNO₃ → C₆H₂(NO₂)₃CH₃ + 3H₂O.\n2) n(toluène) = 46 000/92 = 500 mol ; n(TNT) = 450 mol ; M = 227 g/mol ⇒ m ≈ 102 kg."},
]

SERIES["Chimie – Chapitre V : Isomérie"] = [
 {"k": "book", "src": "p. 77, ex. 1 (1, 2, 3)", "q": "Formules semi-développées de : acide 2-méthylbutanoïque ; acide 3-chloropropanoïque ; 3-méthylpentanal ; 2-méthylpropanal ; hexan-3-one ; 3-méthylbutan-2-one.",
  "a": "CH₃–CH₂–CH(CH₃)–COOH ; Cl–CH₂–CH₂–COOH ; CH₃–CH₂–CH(CH₃)–CH₂–CHO ; CH₃–CH(CH₃)–CHO ; CH₃–CH₂–CO–CH₂–CH₂–CH₃ ; CH₃–CO–CH(CH₃)–CH₃."},
 {"k": "book", "src": "p. 77, ex. 1 (4, 5)", "q": "Formules semi-développées de : éthanoate de propyle ; propanoate d’éthyle ; 1-méthoxypropane ; 2-éthoxybutane.",
  "a": "CH₃–COO–CH₂–CH₂–CH₃ ; CH₃–CH₂–COO–CH₂–CH₃ ; CH₃–O–CH₂–CH₂–CH₃ ; CH₃–CH₂–O–CH(CH₃)–CH₂–CH₃."},
 {"k": "book", "src": "p. 77, ex. 2", "q": "Donner les formules et les noms des 7 isomères de formule C₄H₁₀O et les grouper par fonction.",
  "a": "Alcools : butan-1-ol, butan-2-ol, 2-méthylpropan-1-ol, 2-méthylpropan-2-ol. Éthers-oxydes : 1-méthoxypropane, 2-méthoxypropane, éthoxyéthane."},
 {"k": "book", "src": "p. 77, ex. 3", "q": "Donner les formules et les noms des 7 aldéhydes et cétones isomères de formule C₅H₁₀O.",
  "a": "Aldéhydes : pentanal, 2-méthylbutanal, 3-méthylbutanal, 2,2-diméthylpropanal. Cétones : pentan-2-one, pentan-3-one, 3-méthylbutan-2-one."},
 {"k": "book", "src": "p. 77, remarque", "q": "Écrire et nommer les deux stéréo-isomères du but-2-ène. Quelle condition faut-il pour qu’un alcène présente cette isomérie ?",
  "a": "(2Z)-but-2-ène (les deux CH₃ du même côté de la double liaison) et (2E)-but-2-ène (de part et d’autre). Chaque carbone de la double liaison doit porter deux groupes différents."},
 {"k": "extra", "src": "", "q": "Les composés C₂H₆O peuvent être l’éthanol ou le méthoxyméthane. Quel type d’isomérie ? Comment les distinguer ?",
  "a": "Isomérie de fonction (alcool / éther-oxyde). L’éthanol réagit avec le sodium (dégagement de H₂) et est liquide à 20 °C ; le méthoxyméthane est un gaz qui ne réagit pas avec le sodium."},
 {"k": "int", "src": "", "q": "Un parfumeur dispose d’un composé de formule C₄H₈O₂ à odeur fruitée, issu de la réaction d’un acide et d’un alcool.\n1) Quelle est sa fonction ?\n2) Écrire les formules et les noms des quatre esters de formule C₄H₈O₂.",
  "a": "1) Un ester.\n2) Méthanoate de propyle HCOO–CH₂–CH₂–CH₃ ; méthanoate d’isopropyle HCOO–CH(CH₃)₂ ; éthanoate d’éthyle CH₃COO–C₂H₅ ; propanoate de méthyle C₂H₅COO–CH₃."},
]

SERIES["Chimie – Chapitre VI : Classification des couples et prévision des réactions"] = [
 {"k": "book", "src": "p. 96, ex. 1", "q": "Peut-on décolorer une solution de sulfate de cuivre II en y versant de la poudre d’argent ? de la poudre de zinc ? Justifier.",
  "a": "Argent : non, Ag est un réducteur plus faible que Cu (l’ion Cu²⁺ ne peut pas oxyder Ag). Zinc : oui, Zn + Cu²⁺ → Zn²⁺ + Cu ; les ions Cu²⁺ (bleus) disparaissent."},
 {"k": "book", "src": "p. 96, ex. 2", "q": "Une goutte de chlorure de mercure II déposée sur une plaque de cuivre donne un dépôt gris. Équation et conclusion.",
  "a": "Hg²⁺ + Cu → Hg + Cu²⁺. Le cuivre est un réducteur plus fort que le mercure : Hg²⁺/Hg est placé au-dessus de Cu²⁺/Cu dans la classification."},
 {"k": "book", "src": "p. 96, ex. 3", "q": "2Na + 2H₂O → 2Na⁺ + 2HO⁻ + H₂. Est-ce une oxydoréduction ? Rôles du sodium et de l’eau ?",
  "a": "Oui : le sodium perd des électrons (Na → Na⁺ + e⁻), c’est le réducteur ; l’eau en gagne (2H₂O + 2e⁻ → H₂ + 2HO⁻), c’est l’oxydant."},
 {"k": "book", "src": "p. 96, ex. 4 et 5", "q": "1) Former les couples avec : Zn²⁺, Pb²⁺, Cr³⁺, Hg, Cu, Pb, Cr, Zn et écrire leurs demi-équations. 2) Oxydant et réducteur de : a) 2Fe³⁺ + 2I⁻ → 2Fe²⁺ + I₂ ; b) Fe²⁺ + Ce⁴⁺ → Fe³⁺ + Ce³⁺ ; c) Au³⁺ + 3Ag → Au + 3Ag⁺ ; d) 2Fe²⁺ + S₂O₈²⁻ → 2Fe³⁺ + 2SO₄²⁻.",
  "a": "1) Zn²⁺ + 2e⁻ ⇌ Zn ; Pb²⁺ + 2e⁻ ⇌ Pb ; Cr³⁺ + 3e⁻ ⇌ Cr ; Hg²⁺ + 2e⁻ ⇌ Hg et Cu²⁺ + 2e⁻ ⇌ Cu (Hg²⁺ et Cu²⁺ n’étaient pas dans la liste, il faut les ajouter pour former ces couples).\n2) a) Oxydant Fe³⁺, réducteur I⁻. b) Oxydant Ce⁴⁺, réducteur Fe²⁺. c) Oxydant Au³⁺, réducteur Ag. d) Oxydant S₂O₈²⁻, réducteur Fe²⁺."},
 {"k": "book", "src": "p. 96, ex. 6", "q": "Couples Cu²⁺/Cu, Fe²⁺/Fe, Zn²⁺/Zn, Ag⁺/Ag. Un fil de cuivre se recouvre d’argent dans le nitrate d’argent ; un fil de fer se recouvre de cuivre dans le sulfate de cuivre ; les ions Fe²⁺ réagissent avec le zinc. Classer ces couples.",
  "a": "Ag⁺ oxyde Cu ; Cu²⁺ oxyde Fe ; Fe²⁺ oxyde Zn. Pouvoir oxydant décroissant : Ag⁺ > Cu²⁺ > Fe²⁺ > Zn²⁺ ; pouvoir réducteur croissant : Ag < Cu < Fe < Zn."},
 {"k": "extra", "src": "", "q": "On plonge une lame de fer de 5,6 g dans une solution contenant 0,05 mol d’ions Cu²⁺. Quelle masse de cuivre se dépose ? Que reste-t-il de la lame ?",
  "a": "Fe + Cu²⁺ → Fe²⁺ + Cu. n(Fe) = 0,10 mol ; Cu²⁺ est limitant : 0,05 mol de Cu, soit 3,18 g ; il reste 0,05 mol de fer (2,8 g)."},
 {"k": "int", "src": "", "q": "Pour protéger la coque en acier (fer) d’un bateau, on fixe des blocs de zinc qu’il faut remplacer régulièrement.\n1) Expliquer le rôle du zinc à l’aide de la classification des couples.\n2) Pourquoi les blocs disparaissent-ils peu à peu ?",
  "a": "1) Zn est un réducteur plus fort que Fe : c’est le zinc qui s’oxyde (Zn → Zn²⁺ + 2e⁻) à la place du fer ; on parle de protection par anode sacrificielle.\n2) Le zinc est consommé : il passe en solution sous forme d’ions Zn²⁺."},
]

SERIES["Chimie – Chapitre VII : Électrolyse"] = [
 {"k": "book", "src": "p. 114, ex. 1", "q": "Une pile associe les couples Ni²⁺/Ni et Cu²⁺/Cu ; on mesure E°(Ni²⁺/Ni) − E°(Cu²⁺/Cu) = −0,6 V. 1) Potentiel du couple Ni²⁺/Ni sachant que E°(Cu²⁺/Cu) = 0,34 V. 2) Un fil de nickel plongé dans une solution de nitrate de cuivre réagit-il ?",
  "a": "1) E°(Ni²⁺/Ni) = 0,34 − 0,6 = −0,26 V.\n2) Oui : Ni est un réducteur plus fort que Cu ; Ni + Cu²⁺ → Ni²⁺ + Cu (dépôt de cuivre sur le fil)."},
 {"k": "book", "src": "p. 114, ex. 2", "q": "Pile argent-zinc (solutions à 1 mol/L) ; E°(Ag⁺/Ag) = 0,80 V et E°(Zn²⁺/Zn) = −0,76 V. 1) Polarités. 2) F.é.m.",
  "a": "1) L’argent est le pôle +, le zinc le pôle −.\n2) E = 0,80 − (−0,76) = 1,56 V. En fonctionnement : Zn + 2Ag⁺ → Zn²⁺ + 2Ag."},
 {"k": "book", "src": "p. 114, ex. 3", "q": "Couples Cu²⁺/Cu (0,34 V) et Mg²⁺/Mg (−2,37 V). 1) Équation de la réaction spontanée. 2) F.é.m. de la pile et polarités.",
  "a": "1) Mg + Cu²⁺ → Mg²⁺ + Cu.\n2) E = 0,34 − (−2,37) = 2,71 V ; pôle + : cuivre ; pôle − : magnésium."},
 {"k": "book", "src": "p. 108, exercice résolu 2", "q": "Avec E°(Fe²⁺/Fe) = −0,44 V, E°(I₂/I⁻) = 0,54 V et E°(Fe³⁺/Fe²⁺) = 0,68 V, écrire les équations des réactions entre : 1) le fer et le diiode ; 2) les ions Fe³⁺ et les ions iodure.",
  "a": "1) I₂ + 2e⁻ → 2I⁻ et Fe → Fe²⁺ + 2e⁻ : Fe + I₂ → Fe²⁺ + 2I⁻.\n2) (Fe³⁺ + e⁻ → Fe²⁺) × 2 et 2I⁻ → I₂ + 2e⁻ : 2Fe³⁺ + 2I⁻ → 2Fe²⁺ + I₂."},
 {"k": "extra", "src": "", "q": "On électrolyse une solution de sulfate de cuivre avec une cathode en fer et une anode en cuivre, sous 0,5 A pendant 1 heure. 1) Réactions aux électrodes. 2) Masse de cuivre déposée (F = 96 500 C/mol ; M(Cu) = 63,5 g/mol).",
  "a": "1) Cathode : Cu²⁺ + 2e⁻ → Cu ; anode : Cu → Cu²⁺ + 2e⁻ (électrolyse à anode soluble).\n2) Q = 0,5 × 3600 = 1800 C ; n(e⁻) = 1800/96 500 ≈ 1,87 × 10⁻² mol ; n(Cu) ≈ 9,3 × 10⁻³ mol ⇒ m ≈ 0,59 g."},
 {"k": "extra", "src": "", "q": "Lors de l’électrolyse de l’eau (rendue conductrice), on recueille 120 mL de dihydrogène. Quel volume de dioxygène obtient-on ? Écrire les demi-équations.",
  "a": "Cathode : 2H₂O + 2e⁻ → H₂ + 2HO⁻ ; anode : 2H₂O → O₂ + 4H⁺ + 4e⁻. Bilan : 2H₂O → 2H₂ + O₂ : 60 mL de dioxygène."},
 {"k": "int", "src": "", "q": "Un bijoutier veut argenter une bague de surface 4 cm² avec une couche de 10 μm d’argent (ρ = 10,5 g/cm³ ; M(Ag) = 108 g/mol ; F = 96 500 C/mol). Il électrolyse une solution de nitrate d’argent sous 0,2 A.\n1) Où place-t-il la bague ?\n2) Quelle masse d’argent faut-il déposer ?\n3) Combien de temps dure l’opération ?",
  "a": "1) À la cathode (Ag⁺ + e⁻ → Ag).\n2) V = 4 × 10⁻³ = 4 × 10⁻³ cm³ ⇒ m = 0,042 g.\n3) n(Ag) = 3,9 × 10⁻⁴ mol = n(e⁻) ⇒ Q ≈ 37,5 C ⇒ t = Q/I ≈ 188 s (un peu plus de 3 min)."},
]


# Exercices supplémentaires (k = "extra") : 4 par série, insérés après les exercices du manuel
# (avant la situation d’intégration). Calculs vérifiés numériquement.
EXTRA = {
"Chimie – Chapitre I : Ressources organiques naturelles et analyse élémentaire": [
 ("La combustion complète de 0,58 g d’un hydrocarbure CₓHᵧ donne 1,76 g de CO₂ et 0,90 g d’eau. La densité de sa vapeur par rapport à l’air est d = 2.\n1) Calculer les masses de carbone et d’hydrogène contenues dans l’échantillon. Le composé contient-il de l’oxygène ?\n2) Calculer sa masse molaire et déterminer sa formule brute.",
  "1) m(C) = 1,76 × 12/44 = 0,48 g ; m(H) = 0,90 × 2/18 = 0,10 g. m(C) + m(H) = 0,58 g = masse de l’échantillon : pas d’oxygène.\n2) M = 29 × 2 = 58 g/mol. n = 0,58/58 = 0,01 mol ⇒ x = (0,48/12)/0,01 = 4 ; y = 0,10/0,01 = 10 : C₄H₁₀ (butane ou méthylpropane)."),
 ("L’analyse d’un composé organique CₓHᵧO_z donne : %C = 48,65 % ; %H = 8,11 % ; le reste est de l’oxygène. Sa masse molaire est M = 74 g/mol.\n1) Calculer %O.\n2) Déterminer la formule brute du composé.",
  "1) %O = 100 − 48,65 − 8,11 = 43,24 %.\n2) 12x/48,65 = y/8,11 = 16z/43,24 = 74/100 ⇒ x = 0,74 × 48,65/12 = 3 ; y = 0,74 × 8,11 = 6 ; z = 0,74 × 43,24/16 = 2 : C₃H₆O₂."),
 ("On brûle complètement 11 g de propane C₃H₈ (V_m = 24 L/mol).\n1) Écrire l’équation-bilan de la combustion.\n2) Quel volume de dioxyde de carbone se forme-t-il ? Quelle masse d’eau ?\n3) Comment met-on en évidence expérimentalement chacun de ces produits ?",
  "1) C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O.\n2) n(C₃H₈) = 11/44 = 0,25 mol ⇒ n(CO₂) = 0,75 mol ⇒ V = 0,75 × 24 = 18 L ; n(H₂O) = 1 mol ⇒ m = 18 g.\n3) L’eau se condense en buée sur une paroi froide (présence d’hydrogène) ; le CO₂ trouble l’eau de chaux (présence de carbone)."),
 ("Dans une raffinerie, on obtient par distillation fractionnée du pétrole brut : gaz (butane, θ_éb ≈ 0 °C), essence (40 à 180 °C), kérosène (180 à 250 °C), gazole (250 à 350 °C) et un résidu (bitume).\n1) Le pétrole brut est-il une ressource renouvelable ? Pourquoi ?\n2) Dans quel ordre ces fractions se condensent-elles du haut vers le bas de la tour ? Justifier.\n3) Citer deux produits de la pétrochimie fabriqués à partir de ces fractions.",
  "1) Non : il provient de la lente dégradation de micro-organismes pendant des millions d’années ; ses réserves s’épuisent.\n2) Les constituants les plus volatils (θ_éb les plus basses) montent le plus haut : de haut en bas, gaz, essence, kérosène, gazole ; le bitume reste au bas de la tour.\n3) Par exemple des polymères : polyéthylène (sacs), PVC (tuyaux)."),
],
"Chimie – Chapitre II : Les alcanes": [
 ("La densité de vapeur d’un alcane par rapport à l’air est d ≈ 2,48.\n1) Calculer sa masse molaire et déterminer sa formule brute.\n2) Écrire les formules semi-développées et les noms de ses trois isomères.\n3) Lequel a la température d’ébullition la plus basse ? Pourquoi ?",
  "1) M = 29 × 2,48 ≈ 72 g/mol ; 14n + 2 = 72 ⇒ n = 5 : C₅H₁₂.\n2) Pentane CH₃–CH₂–CH₂–CH₂–CH₃ ; 2-méthylbutane CH₃–CH(CH₃)–CH₂–CH₃ ; 2,2-diméthylpropane (CH₃)₄C.\n3) Le 2,2-diméthylpropane (9 °C) : plus la chaîne est ramifiée, plus la température d’ébullition est basse."),
 ("La monochloration d’un alcane à la lumière donne un dérivé CₙH₂ₙ₊₁Cl contenant 33,3 % de chlore en masse (Cl = 35,5 g/mol).\n1) Écrire l’équation générale de la réaction.\n2) Déterminer n, la formule brute de l’alcane et celle du dérivé chloré.\n3) Un seul des isomères de cet alcane ne donne qu’un seul dérivé monochloré : lequel ?",
  "1) CₙH₂ₙ₊₂ + Cl₂ → CₙH₂ₙ₊₁Cl + HCl (substitution).\n2) M = 14n + 36,5 et 35,5/M = 0,333 ⇒ M = 106,5 ⇒ 14n = 70 ⇒ n = 5 : alcane C₅H₁₂, dérivé C₅H₁₁Cl.\n3) Le 2,2-diméthylpropane C(CH₃)₄ : ses 12 atomes d’hydrogène sont équivalents ; il ne donne que le 1-chloro-2,2-diméthylpropane."),
 ("On brûle complètement 20 cm³ d’un alcane gazeux dans un excès de dioxygène ; on obtient 60 cm³ de CO₂ (volumes mesurés dans les mêmes conditions).\n1) Écrire l’équation de combustion d’un alcane CₙH₂ₙ₊₂.\n2) Déterminer n et nommer l’alcane.\n3) Quel volume de dioxygène a été consommé ?",
  "1) CₙH₂ₙ₊₂ + (3n + 1)/2 O₂ → n CO₂ + (n + 1) H₂O.\n2) Les volumes sont proportionnels aux quantités : V(CO₂) = n × 20 = 60 cm³ ⇒ n = 3 : propane C₃H₈.\n3) (3 × 3 + 1)/2 = 5 ⇒ V(O₂) = 5 × 20 = 100 cm³."),
 ("1) Nommer : a) CH₃–CH(C₂H₅)–CH₂–CH₃ ; b) CH₃–CH(CH₃)–CH(CH₃)–CH₂–CH₃ ; c) CH₃–C(CH₃)₂–CH₂–CH₃.\n2) Écrire la formule semi-développée du 3-éthyl-2,4-diméthylpentane et sa formule brute.",
  "1) a) La chaîne la plus longue a 5 carbones : 3-méthylpentane (et non « 2-éthylbutane »). b) 2,3-diméthylpentane. c) 2,2-diméthylbutane.\n2) CH₃–CH(CH₃)–CH(C₂H₅)–CH(CH₃)–CH₃ : 9 atomes de carbone, C₉H₂₀."),
],
"Chimie – Chapitre III : Les alcynes": [
 ("On hydrogène complètement 2,6 g d’acétylène en présence de nickel (V_m = 24 L/mol).\n1) Écrire l’équation-bilan et nommer le produit.\n2) Quel volume de dihydrogène est consommé ? Quelle masse de produit obtient-on ?",
  "1) HC≡CH + 2 H₂ → CH₃–CH₃ (éthane).\n2) n(C₂H₂) = 2,6/26 = 0,1 mol ⇒ n(H₂) = 0,2 mol ⇒ V = 4,8 L ; n(C₂H₆) = 0,1 mol ⇒ m = 0,1 × 30 = 3,0 g."),
 ("Un alcyne A a pour masse molaire M = 54 g/mol.\n1) Déterminer sa formule brute.\n2) Écrire les formules semi-développées et les noms des alcynes isomères correspondants.\n3) L’hydratation de l’isomère à triple liaison interne donne une cétone : écrire l’équation et nommer le produit.",
  "1) CₙH₂ₙ₋₂ : 14n − 2 = 54 ⇒ n = 4 : C₄H₆.\n2) But-1-yne HC≡C–CH₂–CH₃ ; but-2-yne CH₃–C≡C–CH₃.\n3) CH₃–C≡C–CH₃ + H₂O → CH₃–CO–CH₂–CH₃ : butanone."),
 ("On fait barboter 4,2 g de propène dans de l’eau de brome en excès.\n1) Qu’observe-t-on ? Écrire l’équation et nommer le produit.\n2) Quelle masse de dibrome a réagi ? Quelle masse de produit obtient-on ?\n3) Écrire l’addition de HBr sur le propène et nommer le produit majoritaire.",
  "1) L’eau de brome se décolore : CH₂=CH–CH₃ + Br₂ → CH₂Br–CHBr–CH₃ (1,2-dibromopropane).\n2) n(C₃H₆) = 4,2/42 = 0,1 mol ⇒ m(Br₂) = 0,1 × 160 = 16 g ; m(produit) = 0,1 × 202 = 20,2 g.\n3) CH₂=CH–CH₃ + HBr → CH₃–CHBr–CH₃ (2-bromopropane, majoritaire, règle de Markovnikov)."),
 ("Le PVC est fabriqué à partir de l’acétylène : on additionne HCl pour obtenir le chlorure de vinyle, que l’on polymérise.\n1) Écrire les deux équations.\n2) Quelle masse de PVC obtient-on à partir de 52 kg d’acétylène (rendement 100 %) ?\n3) Une macromolécule de PVC a une masse molaire de 62 500 g/mol : combien de motifs contient-elle ?",
  "1) HC≡CH + HCl → CH₂=CHCl ; n CH₂=CHCl → –(CH₂–CHCl)ₙ–.\n2) n(C₂H₂) = 52 000/26 = 2000 mol = n(motifs) ; M(CH₂=CHCl) = 62,5 g/mol ⇒ m = 2000 × 62,5 = 125 000 g = 125 kg.\n3) n = 62 500/62,5 = 1000 motifs."),
],
"Chimie – Chapitre IV : Les composés aromatiques": [
 ("Un hydrocarbure aromatique de formule CₙH₂ₙ₋₆ a une masse molaire de 106 g/mol.\n1) Déterminer sa formule brute.\n2) Écrire et nommer ses isomères qui contiennent un noyau benzénique.",
  "1) 14n − 6 = 106 ⇒ n = 8 : C₈H₁₀.\n2) Quatre isomères : éthylbenzène C₆H₅–C₂H₅ ; 1,2-diméthylbenzène (ortho) ; 1,3-diméthylbenzène (méta) ; 1,4-diméthylbenzène (para)."),
 ("On réalise la mononitration de 9,2 g de toluène C₆H₅–CH₃ par un mélange d’acides nitrique et sulfurique ; le rendement est de 75 %.\n1) Écrire l’équation de la réaction. De quel type de réaction s’agit-il ?\n2) Calculer la masse de nitrotoluène obtenue.",
  "1) C₆H₅–CH₃ + HNO₃ → CH₃–C₆H₄–NO₂ + H₂O : substitution.\n2) n(toluène) = 9,2/92 = 0,1 mol ; n(nitrotoluène) = 0,75 × 0,1 = 0,075 mol ; M = 137 g/mol ⇒ m = 0,075 × 137 ≈ 10,3 g."),
 ("On hydrogène complètement 15,6 g de benzène en présence de nickel (V_m = 24 L/mol).\n1) Écrire l’équation et nommer le produit. Est-ce une substitution ou une addition ?\n2) Volume de dihydrogène nécessaire et masse de produit obtenue.",
  "1) C₆H₆ + 3 H₂ → C₆H₁₂ (cyclohexane) : addition.\n2) n(C₆H₆) = 15,6/78 = 0,2 mol ⇒ n(H₂) = 0,6 mol ⇒ V = 14,4 L ; m(C₆H₁₂) = 0,2 × 84 = 16,8 g."),
 ("1) Écrire l’équation de la combustion complète du benzène.\n2) Quel volume d’air (contenant 20 % de dioxygène en volume) faut-il pour brûler complètement 3,9 g de benzène (V_m = 24 L/mol) ?\n3) Calculer le pourcentage massique de carbone dans le benzène. Pourquoi sa flamme dans l’air est-elle fuligineuse ?",
  "1) C₆H₆ + 15/2 O₂ → 6 CO₂ + 3 H₂O.\n2) n(C₆H₆) = 3,9/78 = 0,05 mol ⇒ n(O₂) = 7,5 × 0,05 = 0,375 mol ⇒ V(O₂) = 9 L ⇒ V(air) = 9/0,20 = 45 L.\n3) %C = 72/78 ≈ 92,3 % : la molécule est très riche en carbone ; dans l’air la combustion est incomplète et il se forme du carbone (suie)."),
],
"Chimie – Chapitre V : Isomérie": [
 ("1) Écrire les formules semi-développées et les noms de tous les alcènes de formule C₄H₈ (en tenant compte de la stéréo-isomérie).\n2) Préciser pour chaque couple le type d’isomérie : but-1-ène / but-2-ène ; but-1-ène / méthylpropène ; (Z)-but-2-ène / (E)-but-2-ène.",
  "1) But-1-ène CH₂=CH–CH₂–CH₃ ; (Z)-but-2-ène et (E)-but-2-ène CH₃–CH=CH–CH₃ ; méthylpropène CH₂=C(CH₃)–CH₃ : quatre alcènes.\n2) Isomérie de position (place de la double liaison) ; isomérie de chaîne ; stéréo-isomérie de configuration Z/E."),
 ("Parmi les molécules suivantes, lesquelles possèdent un carbone asymétrique ? Le repérer par un astérisque.\na) CH₃–CHCl–CH₂–CH₃ ; b) CH₃–CHCl–CH₃ ; c) CH₃–CH(CH₃)–CH₂–CH₃ ; d) CH₃–CH(OH)–COOH ; e) CH₃–CH₂–CH(CH₃)–CH₂–CH₂–CH₃.",
  "a) Oui : C*2 porte H, Cl, CH₃, C₂H₅.\nb) Non : C2 porte deux CH₃.\nc) Non : C2 porte deux CH₃.\nd) Oui : C*2 porte H, OH, CH₃, COOH (acide lactique).\ne) Oui : C*3 porte H, CH₃, C₂H₅, C₃H₇.\nLes molécules a, d et e existent sous forme de deux énantiomères."),
 ("On considère les composés de formule brute C₃H₆O₂.\n1) Écrire les formules semi-développées et les noms de l’acide carboxylique et des deux esters correspondants.\n2) Quel type d’isomérie existe entre l’acide et un ester ? entre les deux esters ?",
  "1) Acide propanoïque CH₃–CH₂–COOH ; méthanoate d’éthyle H–COO–CH₂–CH₃ ; éthanoate de méthyle CH₃–COO–CH₃.\n2) Acide / ester : isomérie de fonction. Entre les deux esters : même fonction mais enchaînement différent des atomes : isomérie de constitution (de position du groupe –COO–)."),
 ("Préciser la relation entre les deux espèces de chaque couple (isomères de chaîne, de position, de fonction, stéréo-isomères de configuration ou simples conformations) :\na) butan-1-ol et butan-2-ol ; b) éthanol et méthoxyméthane ; c) pentane et 2-méthylbutane ; d) (Z)-pent-2-ène et (E)-pent-2-ène ; e) éthane éclipsé et éthane décalé ; f) propanal et propanone.",
  "a) Isomères de position. b) Isomères de fonction (alcool / éther-oxyde). c) Isomères de chaîne. d) Stéréo-isomères de configuration Z/E (isolables). e) Deux conformations d’une même molécule (rotation autour de C–C, non isolables). f) Isomères de fonction (aldéhyde / cétone)."),
],
"Chimie – Chapitre VI : Classification des couples et prévision des réactions": [
 ("On réalise trois expériences :\n– une lame de plomb plongée dans une solution de sulfate de cuivre se recouvre de cuivre ;\n– une lame de plomb plongée dans une solution de sulfate de zinc ne change pas ;\n– une lame de zinc plongée dans une solution de nitrate de plomb se recouvre de plomb.\n1) Écrire les équations des réactions observées.\n2) Classer les couples Cu²⁺/Cu, Pb²⁺/Pb et Zn²⁺/Zn par pouvoir oxydant croissant.",
  "1) Pb + Cu²⁺ → Pb²⁺ + Cu ; Zn + Pb²⁺ → Zn²⁺ + Pb.\n2) Pouvoir oxydant croissant : Zn²⁺ < Pb²⁺ < Cu²⁺ (pouvoir réducteur croissant : Cu < Pb < Zn)."),
 ("On ajoute 1,3 g de poudre de zinc à 100 mL d’une solution de sulfate de cuivre II de concentration 0,1 mol/L (Zn = 65 g/mol ; Cu = 63,5 g/mol).\n1) Écrire l’équation de la réaction. Quel est le réactif limitant ?\n2) Masse de cuivre déposé et masse de zinc restant.\n3) Concentration des ions Zn²⁺ en fin de réaction (volume inchangé).",
  "1) Zn + Cu²⁺ → Zn²⁺ + Cu. n(Zn) = 1,3/65 = 0,02 mol ; n(Cu²⁺) = 0,1 × 0,1 = 0,01 mol : Cu²⁺ est limitant.\n2) n(Cu) = 0,01 mol ⇒ m = 0,635 g ; il reste 0,01 mol de zinc, soit 0,65 g.\n3) [Zn²⁺] = 0,01/0,1 = 0,1 mol/L (la solution s’est décolorée)."),
 ("On prépare 250 mL d’une solution S de sulfate de fer II FeSO₄. On dose 10 mL de S, acidifiés, par une solution de permanganate de potassium à 0,02 mol/L : l’équivalence est obtenue pour 8,0 mL.\n1) Écrire l’équation du dosage. Comment repère-t-on l’équivalence ?\n2) Calculer la concentration de S.\n3) Quelle masse de FeSO₄ (M = 152 g/mol) a-t-on dissoute pour préparer S ?",
  "1) MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O. L’équivalence est atteinte quand la teinte rose (violette) du permanganate persiste.\n2) n(Fe²⁺) = 5 n(MnO₄⁻) ⇒ C = 5 × 0,02 × 8,0/10 = 0,08 mol/L.\n3) n = 0,08 × 0,250 = 0,02 mol ⇒ m = 0,02 × 152 = 3,04 g."),
 ("On considère la réaction : Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 7 H₂O.\n1) Calculer le nombre d’oxydation du chrome dans Cr₂O₇²⁻ et dans Cr³⁺, et celui du fer dans Fe²⁺ et Fe³⁺.\n2) Quel est l’oxydant ? le réducteur ? Quel élément est oxydé, lequel est réduit ?\n3) Vérifier que la diminution totale des n.o. est égale à leur augmentation totale.",
  "1) Dans Cr₂O₇²⁻ : 2x + 7(−2) = −2 ⇒ x = +VI ; dans Cr³⁺ : +III. Fer : +II dans Fe²⁺, +III dans Fe³⁺.\n2) Oxydant : Cr₂O₇²⁻ (le chrome est réduit) ; réducteur : Fe²⁺ (le fer est oxydé).\n3) Diminution : 2 atomes de Cr × 3 = 6 ; augmentation : 6 atomes de Fe × 1 = 6 : égalité vérifiée."),
],
"Chimie – Chapitre VII : Électrolyse": [
 ("On électrolyse une solution de chlorure de cuivre II CuCl₂ entre deux électrodes en graphite, sous une intensité de 2 A pendant 30 min (F = 96 500 C/mol ; Cu = 63,5 g/mol ; V_m = 24 L/mol).\n1) Écrire les réactions à la cathode et à l’anode, puis le bilan.\n2) Quantité d’électricité et quantité d’électrons transférés.\n3) Masse de cuivre déposée et volume de dichlore dégagé.",
  "1) Cathode (−) : Cu²⁺ + 2e⁻ → Cu ; anode (+) : 2Cl⁻ → Cl₂ + 2e⁻. Bilan : Cu²⁺ + 2Cl⁻ → Cu + Cl₂.\n2) Q = I t = 2 × 1800 = 3600 C ; n(e⁻) = 3600/96 500 ≈ 3,73 × 10⁻² mol.\n3) n(Cu) = n(Cl₂) = n(e⁻)/2 ≈ 1,87 × 10⁻² mol ⇒ m(Cu) ≈ 1,18 g ; V(Cl₂) ≈ 0,45 L."),
 ("On réalise une pile avec une lame de zinc dans une solution de Zn²⁺ et une lame de plomb dans une solution de Pb²⁺ (1 mol/L), reliées par un pont salin. E°(Zn²⁺/Zn) = −0,76 V ; E°(Pb²⁺/Pb) = −0,13 V.\n1) Polarités de la pile et f.é.m.\n2) Réactions aux électrodes et bilan.\n3) Après un certain temps de fonctionnement la lame de zinc a perdu 0,65 g. Quelle quantité d’électricité la pile a-t-elle débitée (Zn = 65 g/mol ; F = 96 500 C/mol) ?",
  "1) Pôle + : plomb (E° le plus haut) ; pôle − : zinc. E = −0,13 − (−0,76) = 0,63 V.\n2) Pôle − : Zn → Zn²⁺ + 2e⁻ ; pôle + : Pb²⁺ + 2e⁻ → Pb ; bilan : Zn + Pb²⁺ → Zn²⁺ + Pb.\n3) n(Zn) = 0,01 mol ⇒ n(e⁻) = 0,02 mol ⇒ Q = 0,02 × 96 500 = 1930 C."),
 ("Pour protéger une tôle d’acier, on la recouvre de zinc par électrolyse d’une solution de sulfate de zinc, sous 5 A pendant 20 min (Zn = 65 g/mol ; F = 96 500 C/mol).\n1) La tôle doit-elle être reliée au pôle + ou au pôle − du générateur ? Écrire la réaction à cette électrode.\n2) Calculer la masse de zinc déposée.",
  "1) Au pôle − : la tôle est la cathode, siège de la réduction Zn²⁺ + 2e⁻ → Zn.\n2) Q = 5 × 1200 = 6000 C ; n(e⁻) = 6000/96 500 ≈ 6,22 × 10⁻² mol ; n(Zn) ≈ 3,11 × 10⁻² mol ⇒ m ≈ 2,02 g."),
 ("On dispose de deux plaques de fer : l’une est fixée à un bloc de magnésium, l’autre à un morceau de cuivre ; on les laisse dans l’eau de mer. E°(Mg²⁺/Mg) = −2,37 V ; E°(Fe²⁺/Fe) = −0,44 V ; E°(Cu²⁺/Cu) = 0,34 V.\n1) Dans chaque cas, quel métal est oxydé ? Écrire la demi-équation correspondante.\n2) Laquelle des deux plaques de fer est protégée de la corrosion ? Comment appelle-t-on ce mode de protection ?",
  "1) Fer + magnésium : le magnésium, réducteur le plus fort (E° le plus bas), est oxydé : Mg → Mg²⁺ + 2e⁻. Fer + cuivre : c’est le fer qui est oxydé : Fe → Fe²⁺ + 2e⁻ (le contact du cuivre accélère même sa corrosion).\n2) La plaque reliée au magnésium est protégée : protection par anode sacrificielle (le magnésium s’use et doit être remplacé)."),
],
}


def _apply_extra(series, extra):
    for t, items in extra.items():
        lst = series[t]
        i = next((j for j, e in enumerate(lst) if e["k"] == "int"), len(lst))
        series[t] = lst[:i] + [dict(k="extra", src="", q=q, a=a) for q, a in items] + lst[i:]


_apply_extra(SERIES, EXTRA)
