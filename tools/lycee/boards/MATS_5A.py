# سبورة كاملة لكل درس من كتاب الرياضيات 5A
BOARDS = {}

def B(t, sit, sections, retenir, apps):
    L = [{"h": "Situation de départ", "lines": [sit]}]
    for h, lines in sections: L.append({"h": h, "lines": lines})
    L.append({"h": "À retenir", "lines": retenir})
    for i, (q, a) in enumerate(apps, 1): L.append({"h": f"Application {i}", "lines": [q, "Solution : " + a]})
    BOARDS[t] = L

B("Chapitre 1 : Priorités de calcul et fractions",
 "Deux élèves calculent 5 + 3 × 2 : l’un trouve 16, l’autre 11. Qui a raison ? Il faut connaître les règles de priorité.",
 [("I. Règles de signes et parenthèses", [
   "a − (b − c) = a − b + c ; a + (b − c) = a + b − c.",
   "Produit ou quotient de deux nombres de même signe : positif ; de signes contraires : négatif."]),
  ("II. Priorités", [
   "1) Parenthèses (les plus intérieures d’abord) ; 2) puissances ; 3) multiplications et divisions (de gauche à droite) ; 4) additions et soustractions."]),
  ("III. Fractions", [
   "a/b + c/d = (ad + bc)/(bd) ; on peut prendre le plus petit dénominateur commun.",
   "a/b × c/d = (ac)/(bd) ; a/b ÷ c/d = a/b × d/c.",
   "Simplifier : diviser numérateur et dénominateur par un même nombre non nul."])],
 ["Ordre : parenthèses → puissances → × ÷ → + −.",
  "Diviser par une fraction = multiplier par son inverse."],
 [("Calculer A = 5 + 3 × 2 et B = (5 + 3) × 2.", "A = 5 + 6 = 11 ; B = 8 × 2 = 16."),
  ("Calculer C = 2/3 + 5/4 − 1/6.", "C = 8/12 + 15/12 − 2/12 = 21/12 = 7/4."),
  ("Calculer D = (3/5) ÷ (9/10).", "D = 3/5 × 10/9 = 30/45 = 2/3.")])

B("Chapitre 1 : Puissances",
 "Une bactérie se divise en deux toutes les heures. Combien de bactéries après 10 heures ? Les puissances permettent d’écrire ces grands nombres simplement.",
 [("I. Définition", [
   "aⁿ = a × a × … × a (n facteurs) ; a⁰ = 1 (a ≠ 0) ; a⁻ⁿ = 1/aⁿ.",
   "(−a)ⁿ = aⁿ si n est pair ; −aⁿ si n est impair."]),
  ("II. Règles de calcul", [
   "aⁿ × aᵐ = aⁿ⁺ᵐ ; aⁿ/aᵐ = aⁿ⁻ᵐ ; (aⁿ)ᵐ = aⁿᵐ.",
   "(ab)ⁿ = aⁿbⁿ ; (a/b)ⁿ = aⁿ/bⁿ."]),
  ("III. Puissances de 10 et écriture scientifique", [
   "10ⁿ = 1 suivi de n zéros ; 10⁻ⁿ = 0,0…01 (n chiffres après la virgule).",
   "Écriture scientifique : a × 10ⁿ avec 1 ≤ a < 10."])],
 ["aⁿ × aᵐ = aⁿ⁺ᵐ ; (aⁿ)ᵐ = aⁿᵐ ; a⁻ⁿ = 1/aⁿ.",
  "Écriture scientifique : a × 10ⁿ, 1 ≤ a < 10."],
 [("Résoudre la situation de départ.", "2¹⁰ = 1 024 bactéries."),
  ("Simplifier E = (2³ × 2⁵)/2⁴ et F = (3²)³ × 3⁻⁴.", "E = 2⁸/2⁴ = 2⁴ = 16 ; F = 3⁶ × 3⁻⁴ = 3² = 9."),
  ("Écrire en notation scientifique 0,00045 et 32 000 000.", "4,5 × 10⁻⁴ ; 3,2 × 10⁷.")])

B("Chapitre 1 : Racines carrées",
 "Un carré a une aire de 50 m². Quelle est la longueur exacte de son côté ?",
 [("I. Définition", [
   "Pour a ≥ 0, √a est le nombre positif dont le carré est a : (√a)² = a.",
   "√(a²) = |a|."]),
  ("II. Règles", [
   "√(ab) = √a × √b (a, b ≥ 0) ; √(a/b) = √a/√b (b > 0).",
   "Attention : √(a + b) ≠ √a + √b en général (√9 + √16 = 7 mais √25 = 5).",
   "Simplifier : faire sortir les carrés parfaits : √45 = √(9 × 5) = 3√5."]),
  ("III. Rendre rationnel un dénominateur", [
   "1/√a = √a/a.",
   "Expression conjuguée de √a − √b : √a + √b ; (√a − √b)(√a + √b) = a − b."])],
 ["(√a)² = a ; √(a²) = |a|.",
  "√(ab) = √a√b ; √(a + b) ≠ √a + √b.",
  "Multiplier par le conjugué."],
 [("Résoudre la situation de départ.", "côté = √50 = √(25 × 2) = 5√2 m ≈ 7,07 m."),
  ("Simplifier A = √12 + √27 − √48.", "2√3 + 3√3 − 4√3 = √3."),
  ("Écrire sans radical au dénominateur B = 2/(√5 − 1).", "B = 2(√5 + 1)/(5 − 1) = (√5 + 1)/2.")])

B("Chapitre 1 : Ordre, valeur absolue et intervalles",
 "Une note est comprise entre 8 et 12. Comment écrire cette information de façon courte ? On utilise les intervalles et la valeur absolue.",
 [("I. Ordre et opérations", [
   "a ≤ b ⇔ a + c ≤ b + c.",
   "a ≤ b et k > 0 ⇒ ka ≤ kb ; k < 0 ⇒ ka ≥ kb (on change le sens).",
   "0 < a ≤ b ⇒ 1/b ≤ 1/a."]),
  ("II. Intervalles", [
   "[a ; b] : a ≤ x ≤ b ; ]a ; b[ : a < x < b ; [a ; +∞[ : x ≥ a ; ]−∞ ; b[ : x < b.",
   "Centre (a + b)/2 ; rayon (b − a)/2 ; amplitude b − a."]),
  ("III. Valeur absolue", [
   "|x| = x si x ≥ 0 ; |x| = −x si x < 0 ; |x − a| = distance entre x et a.",
   "|x| ≤ r ⇔ −r ≤ x ≤ r.",
   "|x − a| ≤ r ⇔ x ∈ [a − r ; a + r]."])],
 ["Multiplier par un négatif change le sens.",
  "|x − a| ≤ r ⇔ x ∈ [a − r ; a + r]."],
 [("Écrire 8 ≤ x ≤ 12 avec un intervalle puis avec une valeur absolue.", "x ∈ [8 ; 12] ; centre 10, rayon 2 : |x − 10| ≤ 2."),
  ("Sachant 2 ≤ x ≤ 5, encadrer −3x + 1.", "−15 ≤ −3x ≤ −6 ⇒ −14 ≤ −3x + 1 ≤ −5."),
  ("Résoudre |x − 3| = 4.", "x − 3 = 4 ou x − 3 = −4 ⇒ x = 7 ou x = −1.")])

B("Chapitre 1 : Calcul littéral — identités remarquables",
 "Comment calculer 101² de tête ? Avec une identité remarquable : (100 + 1)².",
 [("I. Développer", [
   "k(a + b) = ka + kb ; (a + b)(c + d) = ac + ad + bc + bd."]),
  ("II. Identités remarquables", [
   "(a + b)² = a² + 2ab + b² ; (a − b)² = a² − 2ab + b².",
   "(a + b)(a − b) = a² − b².",
   "(a + b)³ = a³ + 3a²b + 3ab² + b³ ; (a − b)³ = a³ − 3a²b + 3ab² − b³.",
   "a³ − b³ = (a − b)(a² + ab + b²) ; a³ + b³ = (a + b)(a² − ab + b²)."]),
  ("III. Factoriser", [
   "Mettre en facteur le facteur commun : ka + kb = k(a + b).",
   "Reconnaître une identité remarquable."])],
 ["(a ± b)² = a² ± 2ab + b².",
  "a² − b² = (a − b)(a + b).",
  "Factoriser : facteur commun ou identité."],
 [("Calculer 101² et 99 × 101 de tête.", "101² = 10 000 + 200 + 1 = 10 201 ; 99 × 101 = 100² − 1 = 9 999."),
  ("Développer A = (2x − 3)².", "A = 4x² − 12x + 9."),
  ("Factoriser B = (x + 1)² − 9 et C = 3x² − 6x.", "B = (x + 1 − 3)(x + 1 + 3) = (x − 2)(x + 4) ; C = 3x(x − 2).")])

B("Chapitre 2 : Équations et inéquations du premier degré",
 "Un père a 40 ans et son fils 12 ans. Dans combien d’années l’âge du père sera-t-il le double de celui du fils ?",
 [("I. Équations", [
   "ax + b = 0 (a ≠ 0) ⇔ x = −b/a.",
   "On peut ajouter ou retrancher un même nombre aux deux membres, multiplier ou diviser par un même nombre non nul.",
   "Équation-produit : A × B = 0 ⇔ A = 0 ou B = 0."]),
  ("II. Inéquations", [
   "Mêmes règles, mais multiplier ou diviser par un nombre négatif change le sens.",
   "Solutions sous forme d’intervalle, représentées sur une droite graduée."]),
  ("III. Résoudre un problème", [
   "1) Choisir l’inconnue ; 2) mettre en équation ; 3) résoudre ; 4) vérifier ; 5) conclure par une phrase."])],
 ["ax + b = 0 ⇔ x = −b/a.",
  "Produit nul : un facteur nul.",
  "Diviser par un négatif : changer le sens."],
 [("Résoudre la situation de départ.", "40 + x = 2(12 + x) ⇒ 40 + x = 24 + 2x ⇒ x = 16 : dans 16 ans (56 et 28 ans)."),
  ("Résoudre (2x − 1)(x + 3) = 0.", "x = 1/2 ou x = −3."),
  ("Résoudre 3 − 2x ≥ 7.", "−2x ≥ 4 ⇒ x ≤ −2 : S = ]−∞ ; −2].")])

B("Chapitre 2 : Systèmes de deux équations à deux inconnues",
 "Dans une ferme il y a des poules et des moutons : 20 têtes et 56 pattes. Combien de poules et de moutons ?",
 [("I. Méthodes de résolution", [
   "Substitution : exprimer une inconnue en fonction de l’autre et remplacer.",
   "Combinaison : multiplier les équations pour obtenir des coefficients opposés, puis additionner.",
   "Déterminant : Δ = ab’ − a’b ; si Δ ≠ 0 : x = (cb’ − c’b)/Δ et y = (ac’ − a’c)/Δ."]),
  ("II. Nombre de solutions et interprétation", [
   "Δ ≠ 0 : une solution unique ; Δ = 0 : aucune solution ou une infinité.",
   "Graphiquement : chaque équation est une droite ; la solution est le point d’intersection."])],
 ["Substitution, combinaison, déterminant.",
  "Δ = ab’ − a’b ≠ 0 ⇒ solution unique.",
  "Solution = point d’intersection des droites."],
 [("Résoudre la situation de départ.", "x + y = 20 ; 2x + 4y = 56 ⇒ 2y = 16 ⇒ y = 8 moutons, x = 12 poules."),
  ("Résoudre par combinaison : 3x + 2y = 7 ; 5x − 2y = 9.", "addition : 8x = 16 ⇒ x = 2 ; y = 1/2."),
  ("Le système 2x + y = 3 ; 4x + 2y = 5 a-t-il des solutions ?", "Δ = 4 − 4 = 0 ; la 2e équation donne 2x + y = 2,5 ≠ 3 : aucune solution (droites parallèles).")])

B("Chapitre 3 : Fonctions numériques — généralités",
 "Le prix à payer dépend du nombre de kilogrammes achetés : c’est une fonction. Comment la décrire ?",
 [("I. Vocabulaire", [
   "Une fonction f associe à chaque x de son domaine Df un unique nombre f(x) : l’image de x.",
   "Antécédents de a : solutions de f(x) = a.",
   "Domaine : dénominateur ≠ 0 ; nombre sous la racine ≥ 0."]),
  ("II. Parité et symétries", [
   "f paire : f(−x) = f(x) : courbe symétrique par rapport à (Oy).",
   "f impaire : f(−x) = −f(x) : symétrique par rapport à O.",
   "Axe x = a : f(2a − x) = f(x)."]),
  ("III. Sens de variation", [
   "Taux d’accroissement : (f(b) − f(a))/(b − a).",
   "Positif sur I : f croissante ; négatif : f décroissante."])],
 ["Image f(x) ; antécédents : résoudre f(x) = a.",
  "Paire / impaire.",
  "Taux positif ⇒ croissante."],
 [("f(x) = x² − 4. Calculer f(3) et les antécédents de 0.", "f(3) = 5 ; x² = 4 ⇒ x = 2 ou −2."),
  ("Domaine de g(x) = 1/(x − 3) et de h(x) = √(2x − 4).", "Dg = ℝ \\ {3} ; Dh = [2 ; +∞[."),
  ("Étudier la parité de f(x) = x³ + x.", "f(−x) = −x³ − x = −f(x) : impaire.")])

B("Chapitre 3 : Étude et représentation de fonctions",
 "Comment tracer avec précision la courbe d’une fonction et l’utiliser pour résoudre des équations ?",
 [("I. Plan d’étude", [
   "Domaine → parité → variations → tableau de valeurs → courbe."]),
  ("II. Fonctions affines", [
   "f(x) = ax + b : droite ; a : coefficient directeur ; b : ordonnée à l’origine.",
   "a > 0 : croissante ; a < 0 : décroissante ; a = 0 : constante."]),
  ("III. Fonctions de référence", [
   "x ↦ x² : parabole, décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[, minimum 0 en 0.",
   "x ↦ 1/x : hyperbole, décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[.",
   "x ↦ √x : croissante sur [0 ; +∞[."]),
  ("IV. Lecture graphique", [
   "Image : lire l’ordonnée du point d’abscisse x.",
   "Résoudre f(x) = k : abscisses des points d’intersection avec la droite y = k.",
   "Résoudre f(x) ≥ g(x) : abscisses où C_f est au-dessus de C_g."])],
 ["Affine : droite y = ax + b.",
  "x² : parabole ; 1/x : hyperbole.",
  "Lecture graphique des solutions."],
 [("Tracer f(x) = 2x − 3 : deux points suffisent.", "f(0) = −3 et f(2) = 1 : droite passant par (0 ; −3) et (2 ; 1)."),
  ("Résoudre graphiquement x² = 4.", "intersections de la parabole avec y = 4 : x = −2 et x = 2."),
  ("Tableau de variations de f(x) = x² − 2 sur [−2 ; 3].", "décroissante sur [−2 ; 0] (de 2 à −2), croissante sur [0 ; 3] (de −2 à 7).")])

B("Chapitre 4 : Vecteurs dans le plan",
 "Un bateau avance de 3 km vers l’est puis de 4 km vers le nord. Quel déplacement unique remplace ces deux trajets ?",
 [("I. Vecteurs", [
   "Un vecteur AB→ est défini par une direction, un sens, une norme (longueur AB).",
   "AB→ = DC→ ⇔ ABCD est un parallélogramme.",
   "Relation de Chasles : AB→ + BC→ = AC→."]),
  ("II. Produit par un réel, colinéarité", [
   "ku→ : même direction ; même sens si k > 0 ; norme |k| × ‖u→‖.",
   "u→ et v→ colinéaires ⇔ u→ = kv→.",
   "A, B, C alignés ⇔ AC→ = kAB→."]),
  ("III. Coordonnées", [
   "AB→(x_B − x_A ; y_B − y_A).",
   "AB = √((x_B − x_A)² + (y_B − y_A)²) (repère orthonormé).",
   "Milieu I((x_A + x_B)/2 ; (y_A + y_B)/2)."])],
 ["Chasles : AB→ + BC→ = AC→.",
  "Colinéaires : u→ = kv→.",
  "AB→(x_B − x_A ; y_B − y_A)."],
 [("Résoudre la situation de départ.", "déplacement de longueur √(3² + 4²) = 5 km (vers le nord-est)."),
  ("A(1 ; 2), B(4 ; 6). Calculer AB→, AB et le milieu I.", "AB→(3 ; 4) ; AB = 5 ; I(2,5 ; 4)."),
  ("A(0 ; 1), B(2 ; 5), C(3 ; 7). Alignés ?", "AB→(2 ; 4), AC→(3 ; 6) = 1,5 AB→ : alignés.")])

B("Chapitre 4 : Droites dans un repère",
 "Le tarif d’un taxi est 100 MRU + 50 MRU par km. Sa représentation est une droite : comment trouver son équation ?",
 [("I. Équations d’une droite", [
   "Équation réduite : y = mx + p (m : coefficient directeur ; p : ordonnée à l’origine), ou x = k (droite verticale).",
   "m = (y_B − y_A)/(x_B − x_A).",
   "Équation cartésienne : ax + by + c = 0 ; vecteur directeur (−b ; a) ; vecteur normal (a ; b).",
   "M ∈ (AB) ⇔ AM→ et AB→ colinéaires."]),
  ("II. Positions relatives", [
   "Parallèles : m = m’.",
   "Perpendiculaires (repère orthonormé) : m × m’ = −1.",
   "Sécantes : point d’intersection = solution du système."])],
 ["y = mx + p ; m = Δy/Δx.",
  "Parallèles : m = m’ ; perpendiculaires : mm’ = −1."],
 [("Équation de la droite du taxi.", "y = 50x + 100 (x en km, y en MRU)."),
  ("Équation de (AB) avec A(1 ; 3) et B(3 ; 7).", "m = 4/2 = 2 ; 3 = 2 + p ⇒ p = 1 : y = 2x + 1."),
  ("Équation de la perpendiculaire à y = 2x + 1 passant par O.", "m’ = −1/2 : y = −x/2.")])

B("Chapitre 5 : Proportionnalité et pourcentages",
 "Un commerçant augmente ses prix de 10 % puis les baisse de 10 %. Revient-il au prix de départ ?",
 [("I. Proportionnalité", [
   "Deux grandeurs sont proportionnelles si on passe de l’une à l’autre en multipliant par un même nombre (coefficient de proportionnalité).",
   "Produit en croix : a/b = c/d ⇔ a × d = b × c.",
   "Fonction linéaire f(x) = px : représentée par une droite passant par l’origine."]),
  ("II. Pourcentages", [
   "t % de A : A × t/100.",
   "Augmenter de t % : multiplier par (1 + t/100).",
   "Diminuer de t % : multiplier par (1 − t/100).",
   "Évolutions successives : on multiplie les coefficients.",
   "Taux d’évolution : (valeur finale − valeur initiale)/valeur initiale × 100."]),
  ("III. Échelles", [
   "Échelle = distance sur le plan / distance réelle (même unité)."])],
 ["a/b = c/d ⇔ ad = bc.",
  "+t % : × (1 + t/100) ; −t % : × (1 − t/100)."],
 [("Résoudre la situation de départ pour un prix de 1 000 MRU.", "1 000 × 1,1 × 0,9 = 990 MRU : il ne revient pas au prix de départ (baisse de 1 %)."),
  ("5 kg de riz coûtent 1 750 MRU. Prix de 8 kg ?", "8 × 1 750/5 = 2 800 MRU."),
  ("Sur une carte à l’échelle 1/200 000, deux villes sont à 6 cm. Distance réelle ?", "6 × 200 000 = 1 200 000 cm = 12 km.")])

B("Chapitre 6 : Statistiques — vocabulaire, effectifs et fréquences",
 "On interroge les élèves d’une classe sur leur nombre de frères et sœurs. Comment organiser les réponses ?",
 [("I. Vocabulaire", [
   "Population : ensemble étudié ; individu : chaque élément ; caractère : ce que l’on étudie ; modalités : valeurs possibles.",
   "Caractère qualitatif (couleur, sport…) ou quantitatif discret (nombre d’enfants) ou continu (taille, regroupé en classes)."]),
  ("II. Effectifs et fréquences", [
   "Effectif nᵢ : nombre d’individus ayant la modalité xᵢ ; effectif total N.",
   "Fréquence fᵢ = nᵢ/N (souvent en %) ; somme des fréquences = 1.",
   "Effectifs cumulés croissants.",
   "Classe [a ; b[ : amplitude b − a ; centre (a + b)/2."])],
 ["Fréquence = effectif / effectif total.",
  "Classe [a ; b[ : centre (a + b)/2."],
 [("Sur 40 élèves, 12 font du football. Fréquence en % ?", "12/40 = 0,3 = 30 %."),
  ("Donner l’amplitude et le centre de la classe [150 ; 160[.", "amplitude 10 ; centre 155."),
  ("Nombre de frères : 0 (4), 1 (10), 2 (8), 3 (3). Effectifs cumulés ?", "4 ; 14 ; 22 ; 25.")])

B("Chapitre 6 : Statistiques — mode, moyenne, médiane, dispersion, diagrammes",
 "Deux classes ont la même moyenne. Ont-elles pour autant des résultats semblables ?",
 [("I. Paramètres de position", [
   "Mode : modalité (ou classe) de plus grand effectif.",
   "Moyenne : x̄ = Σ nᵢxᵢ / N (pour des classes, xᵢ = centre).",
   "Médiane : valeur qui partage la série ordonnée en deux moitiés de même effectif."]),
  ("II. Paramètres de dispersion", [
   "Étendue = plus grande valeur − plus petite valeur.",
   "Variance V = Σ nᵢ(xᵢ − x̄)²/N = Σ nᵢxᵢ²/N − x̄² ; écart-type σ = √V."]),
  ("III. Diagrammes", [
   "Diagramme en bâtons (discret), histogramme (classes), diagramme circulaire : angle = fréquence × 360°."])],
 ["x̄ = Σ nᵢxᵢ / N.",
  "Médiane : partage en deux moitiés.",
  "σ = √V : mesure la dispersion."],
 [("Notes : 6, 8, 10, 10, 12, 14, 17. Moyenne, médiane, mode, étendue.", "x̄ = 77/7 = 11 ; médiane 10 ; mode 10 ; étendue 11."),
  ("Dans un diagramme circulaire, quel angle pour une fréquence de 25 % ?", "0,25 × 360° = 90°."),
  ("Série : 2 (3 fois), 4 (5 fois), 6 (2 fois). Calculer la variance.", "x̄ = 38/10 = 3,8 ; Σnx² = 12 + 80 + 72 = 164 ; V = 16,4 − 14,44 = 1,96 ; σ = 1,4.")])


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


_fig('Chapitre 2 : Systèmes de deux équations à deux inconnues', 'II. Nombre', 43, [0.17, 0.31, 0.8, 0.575], 'Demi-plan solution de −2x + y + 1 > 0 (au-dessus de la droite d₁)')
_fig('Chapitre 3 : Fonctions numériques — généralités', 'I. Vocabulaire', 50, [0.62, 0.225, 0.86, 0.375], 'Courbe représentative : point M(x ; f(x))')
_fig('Chapitre 3 : Fonctions numériques — généralités', 'I. Vocabulaire', 50, [0.6, 0.54, 0.96, 0.92], 'Courbe de f(x) = x² − 4x − 4 tracée à partir du tableau de valeurs')
_fig('Chapitre 3 : Fonctions numériques — généralités', 'III. Sens', 53, [0.13, 0.32, 0.54, 0.47], 'Tableau de variation de f(x) = x²')
_fig('Chapitre 3 : Fonctions numériques — généralités', 'III. Sens', 53, [0.36, 0.56, 0.8, 0.89], 'Courbe de f(x) = x²')
_fig('Chapitre 4 : Vecteurs dans le plan', 'I. Vecteurs', 70, [0.08, 0.21, 0.92, 0.39], 'Relation de Chasles et règle du parallélogramme')
_fig('Chapitre 4 : Vecteurs dans le plan', 'II. Produit', 70, [0.08, 0.585, 0.92, 0.77], 'Vecteur k·u⃗ avec k > 0 et avec k < 0')
_fig('Chapitre 4 : Droites dans un repère', 'I. Équations', 76, [0.16, 0.23, 0.81, 0.49], 'Droite (d) tracée à partir de deux points A et B')
_fig('Chapitre 5 : Proportionnalité et pourcentages', 'I. Proportionnalité', 85, [0.07, 0.195, 0.93, 0.44], 'Situation de proportionnalité : droite passant par l’origine')
_fig('Chapitre 6 : Statistiques — mode, moyenne, médiane, dispersion, diagrammes', 'III. Diagrammes', 101, [0.15, 0.51, 0.61, 0.735], 'Diagramme à bandes')
_fig('Chapitre 6 : Statistiques — mode, moyenne, médiane, dispersion, diagrammes', 'III. Diagrammes', 102, [0.3, 0.5, 0.67, 0.725], 'Diagramme circulaire')


# ── أسطر ناقصة مقارنة بخلاصة الكتاب (مراجعة مختص الرياضيات) ──
def _addl(t, h, lines):
    s = next(s for s in BOARDS[t] if s["h"].startswith(h) and s.get("lines"))
    s["lines"] = s["lines"] + lines


_addl("Chapitre 1 : Priorités de calcul et fractions", "III. Fractions", ["L’inverse de a/b (a, b ≠ 0) est b/a."])
_addl("Chapitre 1 : Puissances", "I. Définition", ["0⁰ n’a pas de sens.", "Pièges : −2⁶ ≠ (−2)⁶ (−64 et 64) ; 5 + 3² ≠ (5 + 3)² (14 et 64)."])
_addl("Chapitre 1 : Racines carrées", "II. Règles", ["Équation x² = a : si a < 0, pas de solution ; si a = 0, une solution 0 ; si a > 0, deux solutions √a et −√a."])
_addl("Chapitre 1 : Ordre, valeur absolue et intervalles", "I. Ordre", ["On peut ajouter membre à membre deux inégalités de même sens ; pour des réels positifs, on peut aussi les multiplier membre à membre."])
_addl("Chapitre 1 : Ordre, valeur absolue et intervalles", "III. Valeur absolue", ["|x| est le plus grand des nombres x et −x ; |ab| = |a| × |b| ; |a + b| ≤ |a| + |b|.", "|a| = m ⇔ a = m ou a = −m (m ≥ 0) ; x ∈ [a ; b] ⇔ |x − (a + b)/2| ≤ (b − a)/2."])
_addl("Chapitre 1 : Calcul littéral — identités remarquables", "II. Identités", ["Attention : (a + b)² ≠ a² + b²."])
_addl("Chapitre 2 : Systèmes de deux équations à deux inconnues", "II. Nombre", ["Δx = cb′ − c′b ; Δy = ac′ − a′c. Si Δ = 0 : pas de solution si Δx ≠ 0 ou Δy ≠ 0 ; une infinité si Δx = Δy = 0."])
_addl("Chapitre 3 : Fonctions numériques — généralités", "II. Parité", ["f est périodique de période T si f(x + T) = f(x) pour tout x de Df.", "Centre de symétrie (a ; b) : f(2a − x) + f(x) = 2b."])
_addl("Chapitre 4 : Droites dans un repère", "I. Équations", ["Droite parallèle à (Ox) : y = p ; parallèle à (Oy) : x = k."])
_addl("Chapitre 5 : Proportionnalité et pourcentages", "I. Proportionnalité", ["La fonction linéaire vérifie f(x + x′) = f(x) + f(x′) et f(kx) = kf(x)."])
_addl("Chapitre 6 : Statistiques — mode, moyenne, médiane, dispersion, diagrammes", "I. Paramètres", ["Médiane : si N est impair, la valeur centrale ; si N est pair, la demi-somme des deux valeurs centrales ; pour des classes, on la lit sur le polygone des effectifs cumulés.", "Classe modale : classe de plus grand effectif."])
