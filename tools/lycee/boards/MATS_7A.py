# سبورة كاملة لكل درس من كتاب الرياضيات 7A
BOARDS = {}

def B(t, sit, sections, retenir, apps):
    L = [{"h": "Situation de départ", "lines": [sit]}]
    for h, lines in sections: L.append({"h": h, "lines": lines})
    L.append({"h": "À retenir", "lines": retenir})
    for i, (q, a) in enumerate(apps, 1): L.append({"h": f"Application {i}", "lines": [q, "Solution : " + a]})
    BOARDS[t] = L

B("Chapitre 1 : Équations du second degré",
 "Deux nombres ont pour somme 17 et pour produit 72. Comment les trouver ?",
 [("I. Résolution de ax² + bx + c = 0 (a ≠ 0)", [
   "Δ = b² − 4ac.",
   "Δ > 0 : deux solutions x₁ = (−b − √Δ)/2a, x₂ = (−b + √Δ)/2a.",
   "Δ = 0 : une solution double −b/2a ; Δ < 0 : aucune solution réelle."]),
  ("II. Somme et produit des racines", [
   "x₁ + x₂ = −b/a ; x₁ × x₂ = c/a.",
   "Deux nombres de somme S et de produit P sont solutions de X² − SX + P = 0."]),
  ("III. Racines évidentes", [
   "a + b + c = 0 ⇒ racines 1 et c/a.",
   "a − b + c = 0 ⇒ racines −1 et −c/a.",
   "Si b = 0 ou c = 0 : on factorise directement (ex. 2x² − 8 = 2(x − 2)(x + 2) ; x² − 5x = x(x − 5))."])],
 ["Δ = b² − 4ac ; x = (−b ± √Δ)/2a.",
  "S = −b/a ; P = c/a.",
  "a + b + c = 0 ⇒ 1 et c/a."],
 [("Résoudre la situation de départ.", "X² − 17X + 72 = 0 ; Δ = 289 − 288 = 1 ⇒ 8 et 9."),
  ("Résoudre 3x² + 2x − 5 = 0.", "a + b + c = 0 ⇒ x = 1 ou x = −5/3."),
  ("Résoudre x² − 4x + 7 = 0.", "Δ = 16 − 28 < 0 : pas de solution.")])

B("Chapitre 1 : Inéquations du second degré — signe du trinôme",
 "Pour quelles valeurs de x l’aire x(12 − x) d’un rectangle dépasse-t-elle 32 m² ?",
 [("I. Signe de ax² + bx + c", [
   "Δ < 0 : signe de a pour tout x.",
   "Δ = 0 : signe de a, nul en −b/2a.",
   "Δ > 0 : signe de a à l’extérieur des racines, signe contraire entre les racines."]),
  ("II. Résolution", [
   "Ramener à P(x) ≥ 0 (ou ≤, >, <), étudier le signe, conclure par des intervalles.",
   "Quotients ou produits : tableau de signes (valeurs interdites exclues)."])],
 ["Signe de a à l’extérieur des racines.",
  "Tableau de signes pour produits et quotients."],
 [("Résoudre la situation de départ.", "−x² + 12x − 32 > 0 ; racines 4 et 8 ; S = ]4 ; 8[."),
  ("Résoudre x² − x − 6 ≥ 0.", "racines −2 et 3 ; S = ]−∞ ; −2] ∪ [3 ; +∞[."),
  ("Résoudre (x − 1)/(x² − 4) ≤ 0.", "tableau de signes : S = ]−∞ ; −2[ ∪ [1 ; 2[.")])

B("Chapitre 2 : Généralités sur les fonctions — domaine, parité, symétries",
 "La courbe de f(x) = x² − 4x + 1 semble symétrique par rapport à une droite verticale. Laquelle ?",
 [("I. Domaine", [
   "Dénominateur ≠ 0 ; radicande ≥ 0."]),
  ("II. Parité", [
   "Df symétrique par rapport à 0.",
   "Paire : f(−x) = f(x) (symétrie par rapport à (Oy)) ; impaire : f(−x) = −f(x) (symétrie par rapport à O)."]),
  ("III. Éléments de symétrie", [
   "Axe x = a : f(2a − x) = f(x).",
   "Centre Ω(a ; b) : f(2a − x) + f(x) = 2b."])],
 ["Paire : f(−x) = f(x) ; impaire : f(−x) = −f(x).",
  "Axe x = a ; centre Ω(a ; b)."],
 [("Montrer que x = 2 est axe de symétrie de f(x) = x² − 4x + 1.", "f(4 − x) = (4 − x)² − 4(4 − x) + 1 = x² − 4x + 1 = f(x)."),
  ("Domaine de f(x) = √(x + 3)/(x − 1).", "x ≥ −3 et x ≠ 1 : [−3 ; 1[ ∪ ]1 ; +∞[."),
  ("Montrer que Ω(1 ; 2) est centre de symétrie de f(x) = (2x + 1)/(x − 1).", "f(x) = 2 + 3/(x − 1) ; f(2 − x) = 2 − 3/(x − 1) ; somme = 4 = 2 × 2.")])

B("Chapitre 2 : Limites, asymptotes et dérivées",
 "Pour tracer la courbe de f(x) = (x² + 1)/x, il faut connaître son comportement aux bornes et ses variations.",
 [("I. Limites", [
   "En ±∞ : polynôme → terme de plus haut degré ; fraction → quotient des termes de plus haut degré.",
   "Formes indéterminées : ∞ − ∞, 0 × ∞, ∞/∞, 0/0."]),
  ("II. Asymptotes", [
   "Verticale x = a : limite infinie en a.",
   "Horizontale y = b : limite b en ±∞.",
   "Oblique y = ax + b : f(x) − (ax + b) → 0."]),
  ("III. Dérivées et variations", [
   "(xⁿ)’ = nxⁿ⁻¹ ; (uv)’ = u’v + uv’ ; (u/v)’ = (u’v − uv’)/v².",
   "Signe de f’ ⇒ variations ; tableau de variations.",
   "Tangente : y = f’(a)(x − a) + f(a)."])],
 ["Asymptotes verticale, horizontale, oblique.",
  "Signe de f’ ⇒ tableau de variations."],
 [("f(x) = (x² + 1)/x : asymptotes.", "x = 0 (verticale) ; f(x) = x + 1/x ⇒ y = x (oblique)."),
  ("Variations de f(x) = x + 1/x.", "f’ = (x² − 1)/x² ; max local f(−1) = −2 ; min local f(1) = 2."),
  ("Calculer lim (x→+∞) (x − √x).", "x(1 − 1/√x) → +∞.")])

B("Chapitre 3 : Fonction logarithme népérien",
 "Un capital double au bout de combien d’années à 5 % par an ? Il faut résoudre 1,05ⁿ = 2 : le logarithme est l’outil.",
 [("I. Définition", [
   "ln est définie sur ]0 ; +∞[ ; c’est la primitive de 1/x qui s’annule en 1 : (ln x)’ = 1/x.",
   "ln 1 = 0 ; ln e = 1 (e ≈ 2,718).",
   "ln est strictement croissante : ln x < ln y ⇔ x < y ; ln x > 0 ⇔ x > 1."]),
  ("II. Propriétés algébriques", [
   "ln(xy) = ln x + ln y ; ln(x/y) = ln x − ln y ; ln(1/x) = −ln x ; ln(xʳ) = r ln x ; ln √x = ½ ln x.",
   "ln x = y ⇔ x = eʸ ; ln x = ln y ⇔ x = y (x, y > 0)."]),
  ("III. Limites et dérivée", [
   "lim (x→0⁺) ln x = −∞ ; lim (x→+∞) ln x = +∞.",
   "lim ln x / x = 0 en +∞ ; lim x ln x = 0 en 0⁺.",
   "(ln u)’ = u’/u (u > 0)."])],
 ["ln(xy) = ln x + ln y ; ln(xʳ) = r ln x.",
  "(ln x)’ = 1/x ; (ln u)’ = u’/u.",
  "ln x = ln y ⇔ x = y."],
 [("Résoudre la situation de départ.", "n ln 1,05 = ln 2 ⇒ n = ln 2/ln 1,05 ≈ 14,2 : après 15 ans."),
  ("Résoudre ln(2x − 1) = ln(x + 3).", "2x − 1 = x + 3 ⇒ x = 4 (et 2x − 1 > 0 vérifié)."),
  ("Dériver f(x) = ln(x² + 1).", "f’(x) = 2x/(x² + 1).")])

B("Chapitre 4 : Fonction exponentielle",
 "Une population de bactéries suit N(t) = 100 e^(0,5t). Combien sont-elles après 4 heures ?",
 [("I. Définition", [
   "exp est la réciproque de ln : y = eˣ ⇔ x = ln y (y > 0).",
   "e⁰ = 1 ; e¹ = e ; eˣ > 0 pour tout x."]),
  ("II. Propriétés", [
   "e^(x + y) = eˣ × eʸ ; e^(x − y) = eˣ/eʸ ; e⁻ˣ = 1/eˣ ; (eˣ)ⁿ = e^(nx).",
   "ln(eˣ) = x ; e^(ln x) = x (x > 0) ; eˣ = eʸ ⇔ x = y ; eˣ < eʸ ⇔ x < y.",
   "eˣ = a ⇔ x = ln a (a > 0)."]),
  ("III. Étude", [
   "(eˣ)’ = eˣ ; (eᵘ)’ = u’eᵘ : strictement croissante.",
   "lim (x→−∞) eˣ = 0 (asymptote horizontale y = 0) ; lim (x→+∞) eˣ = +∞ ; eˣ/x → +∞ en +∞ (branche parabolique de direction (Oy))."])],
 ["e^(x + y) = eˣeʸ ; eˣ > 0.",
  "eˣ = a ⇔ x = ln a.",
  "(eᵘ)’ = u’eᵘ."],
 [("Résoudre la situation de départ.", "N(4) = 100e² ≈ 739 bactéries."),
  ("Résoudre e^(2x − 1) = 5.", "2x − 1 = ln 5 ⇒ x = (1 + ln 5)/2."),
  ("Dériver f(x) = x eˣ.", "f’(x) = eˣ + xeˣ = (1 + x)eˣ.")])

B("Chapitre 5 : Suites numériques — définition, monotonie, bornes",
 "On note Uₙ le nombre d’habitants d’un village l’année n. Comment décrire et étudier cette liste ?",
 [("I. Définitions", [
   "Explicite : Uₙ = f(n) ; par récurrence : U₀ donné et Uₙ₊₁ = g(Uₙ)."]),
  ("II. Monotonie", [
   "Croissante : Uₙ₊₁ − Uₙ ≥ 0 ; décroissante : Uₙ₊₁ − Uₙ ≤ 0.",
   "Si Uₙ > 0 : comparer Uₙ₊₁/Uₙ à 1.",
   "Si Uₙ = f(n) : même sens de variation que f sur [0 ; +∞[."]),
  ("III. Bornes", [
   "Majorée : Uₙ ≤ M ; minorée : Uₙ ≥ m ; bornée : les deux."])],
 ["Uₙ₊₁ − Uₙ ≥ 0 ⇒ croissante.",
  "Bornée = majorée et minorée."],
 [("Uₙ = n² − 3n. Calculer U₀, U₁, U₂, U₃.", "0 ; −2 ; −2 ; 0."),
  ("Étudier la monotonie de Uₙ = (n + 1)/(n + 2).", "Uₙ₊₁ − Uₙ = 1/((n + 2)(n + 3)) > 0 : croissante."),
  ("Montrer que Uₙ = (n + 1)/(n + 2) est bornée.", "0 < Uₙ < 1.")])

B("Chapitre 5 : Suites arithmétiques et géométriques",
 "Un ouvrier gagne 25 000 MRU la 1ʳᵉ année. On lui propose +1 000 MRU par an ou +4 % par an. Quelle offre est meilleure sur 10 ans ?",
 [("I. Suite arithmétique", [
   "Uₙ₊₁ = Uₙ + r ; Uₙ = U₀ + nr = Uₚ + (n − p)r ; r = (Uₙ − Uₚ)/(n − p).",
   "Trois termes consécutifs : 2Uₙ = Uₙ₋₁ + Uₙ₊₁.",
   "Somme : S = (nombre de termes) × (premier + dernier)/2."]),
  ("II. Suite géométrique", [
   "Uₙ₊₁ = qUₙ ; Uₙ = U₀qⁿ = Uₚqⁿ⁻ᵖ.",
   "Somme : U₀ + … + Uₙ = U₀(1 − qⁿ⁺¹)/(1 − q) (q ≠ 1).",
   "Augmentation de t % : q = 1 + t/100 ; baisse : q = 1 − t/100.",
   "Limite : |q| < 1 ⇒ qⁿ → 0 ; q > 1 ⇒ qⁿ → +∞."])],
 ["Arithmétique : Uₙ = U₀ + nr.",
  "Géométrique : Uₙ = U₀qⁿ ; S = U₀(1 − qⁿ⁺¹)/(1 − q)."],
 [("Offre A sur 10 ans.", "salaires de 25 000 à 34 000 : S = 10 × (25 000 + 34 000)/2 = 295 000 MRU."),
  ("Offre B sur 10 ans (q = 1,04).", "S = 25 000 × (1 − 1,04¹⁰)/(1 − 1,04) ≈ 300 153 MRU : l’offre B est meilleure."),
  ("U₀ = 5, q = 3. Calculer U₄.", "5 × 81 = 405.")])

B("Chapitre 6 : Dénombrement",
 "Combien de plaques d’immatriculation peut-on former avec 2 lettres puis 3 chiffres ?",
 [("I. Principe multiplicatif", [
   "Cardinal d’un ensemble fini : nombre de ses éléments ; card(∅) = 0.",
   "card(A ∪ B) = card A + card B − card(A ∩ B).",
   "card(A × B) = card A × card B ; arbre de choix."]),
  ("II. Listes, arrangements, permutations", [
   "p-listes (ordre, répétition) : nᵖ.",
   "Arrangements (ordre, sans répétition) : Aₙᵖ = n(n − 1)…(n − p + 1) = n!/(n − p)!.",
   "Permutations : n! (0! = 1)."]),
  ("III. Combinaisons", [
   "Sans ordre, sans répétition : Cₙᵖ = Aₙᵖ/p! = n!/(p!(n − p)!).",
   "Cₙᵖ = Cₙⁿ⁻ᵖ ; Cₙ⁰ = Cₙⁿ = 1."])],
 ["Ordre + répétition : nᵖ ; ordre sans répétition : Aₙᵖ.",
  "Sans ordre : Cₙᵖ."],
 [("Résoudre la situation de départ (26 lettres).", "26² × 10³ = 676 000 plaques."),
  ("De combien de façons 6 personnes peuvent-elles s’asseoir sur 6 chaises ?", "6! = 720."),
  ("Combien de groupes de 4 dans une classe de 12 ?", "C₁₂⁴ = 495.")])

B("Chapitre 6 : Probabilités",
 "On tire 2 cartes dans un jeu de 32. Quelle est la probabilité d’obtenir 2 as ?",
 [("I. Vocabulaire", [
   "Univers Ω ; événement (partie de Ω) ; événement élémentaire ; impossible ∅ ; certain Ω.",
   "A ∩ B, A ∪ B, Ā ; incompatibles : A ∩ B = ∅."]),
  ("II. Calcul", [
   "Équiprobabilité : p(A) = card A / card Ω.",
   "0 ≤ p(A) ≤ 1 ; p(Ā) = 1 − p(A).",
   "p(A ∪ B) = p(A) + p(B) − p(A ∩ B) ; si A et B sont incompatibles : p(A ∪ B) = p(A) + p(B)."])],
 ["p(A) = card A / card Ω.",
  "p(Ā) = 1 − p(A)."],
 [("Résoudre la situation de départ.", "C₄² / C₃₂² = 6/496 = 3/248."),
  ("Probabilité d’obtenir au moins un as.", "1 − C₂₈²/C₃₂² = 1 − 378/496 = 118/496 = 59/248."),
  ("Une urne : 4 rouges, 6 noires ; on tire 1 boule. p(rouge) ?", "4/10 = 0,4.")])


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


_fig('Chapitre 1 : Inéquations du second degré — signe du trinôme', 'I. Signe', 12, [0.093, 0.252, 0.89, 0.467], 'Signe de ax² + bx + c suivant le signe de Δ')
_fig('Chapitre 2 : Généralités sur les fonctions — domaine, parité, symétries', 'III. Éléments', 24, [0.527, 0.784, 0.88, 0.914], 'Ω(a ; b) centre de symétrie de 𝒞f')
_fig('Chapitre 2 : Généralités sur les fonctions — domaine, parité, symétries', 'III. Éléments', 25, [0.634, 0.062, 0.799, 0.233], 'Droite x = a axe de symétrie de 𝒞f')
_fig('Chapitre 2 : Limites, asymptotes et dérivées', 'II. Asymptotes', 33, [0.292, 0.347, 0.902, 0.596], 'Asymptotes verticale et horizontale')
_fig('Chapitre 2 : Limites, asymptotes et dérivées', 'II. Asymptotes', 27, [0.563, 0.614, 0.878, 0.846], 'Asymptote oblique')
_fig('Chapitre 2 : Limites, asymptotes et dérivées', 'III. Dérivées', 31, [0.102, 0.062, 0.838, 0.243], 'Maximum relatif : f’ s’annule en changeant de signe (+ puis −)')
_fig('Chapitre 2 : Limites, asymptotes et dérivées', 'III. Dérivées', 31, [0.528, 0.324, 0.839, 0.47], 'Minimum relatif : tangente horizontale')
_fig('Chapitre 3 : Fonction logarithme népérien', 'III. Limites', 46, [0.122, 0.707, 0.798, 0.906], 'Tableau de variation et courbe de ln')
_fig('Chapitre 4 : Fonction exponentielle', 'III. Étude', 56, [0.102, 0.224, 0.541, 0.366], 'Tableau de variation de exp')
_fig('Chapitre 4 : Fonction exponentielle', 'III. Étude', 56, [0.544, 0.24, 0.905, 0.411], 'Courbe de la fonction exponentielle')
_fig('Chapitre 6 : Dénombrement', 'I. Principe', 82, [0.586, 0.527, 0.932, 0.709], 'Diagramme de Venn')
_fig('Chapitre 6 : Dénombrement', 'II. Listes', 83, [0.093, 0.373, 0.754, 0.588], 'Arbre des permutations de A, B, C')
_fig('Chapitre 6 : Probabilités', 'II. Calcul', 89, [0.1, 0.065, 0.431, 0.227], 'Arbre pondéré : tirage d’une boule (V, R, J)')
_fig('Chapitre 6 : Probabilités', 'II. Calcul', 89, [0.099, 0.515, 0.471, 0.693], 'Arbre des issues : trois lancers d’une pièce')

# جدول التطعيم (جدول بمدخلين) مكانه مع الرئيسي في الكتاب، لا بعد التوفيقات
_t = 'Chapitre 6 : Dénombrement'
_i = next(k for k, s in enumerate(BOARDS[_t]) if s["h"].startswith('I. Principe'))
BOARDS[_t].insert(_i + 1, {"h": "Tableau à double entrée (vaccination)", "lines": [
    "Dans un tableau à double entrée, chaque case donne le cardinal d’une intersection et les marges donnent les totaux : ici 150 personnes sont malades et vaccinées, sur 700 vaccinées et 250 malades."],
    "table": [["", "Vacciné", "Non vacciné", "Total"], ["Malade", "150", "100", "250"], ["Non malade", "550", "200", "750"], ["Total", "700", "300", "1 000"]]})
