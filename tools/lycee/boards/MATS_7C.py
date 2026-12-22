# سبورة كاملة لكل درس من كتاب الرياضيات 7C: الدرس كاملًا + تطبيقات بحلولها
BOARDS = {}

BOARDS["Chapitre 1 : Systèmes linéaires et méthode de Gauss"] = [
 {"h": "Situation de départ", "lines": ["Une entreprise fabrique trois produits avec trois matières premières : connaissant les quantités utilisées, comment retrouver les quantités produites ? On doit résoudre un système de plusieurs équations."]},
 {"h": "I. Définitions", "lines": [
  "Système linéaire de n équations à p inconnues : a₁₁x₁ + … + a₁ₚxₚ = b₁ ; … ; aₙ₁x₁ + … + aₙₚxₚ = bₙ.",
  "Si n = p le système est carré ; il est triangulaire supérieur si les coefficients situés sous la diagonale sont nuls.",
  "Une solution est un p-uplet (x₁ ; … ; xₚ) qui vérifie toutes les équations.",
  "Deux systèmes sont équivalents s’ils ont le même ensemble de solutions."]},
 {"h": "II. Opérations élémentaires", "lines": [
  "Échanger deux lignes : Lᵢ ↔ Lⱼ.",
  "Multiplier une ligne par un réel non nul : Lᵢ ← λLᵢ (λ ≠ 0).",
  "Ajouter à une ligne un multiple d’une autre : Lᵢ ← Lᵢ + λLⱼ.",
  "Théorème : ces opérations (et l’échange de deux inconnues) transforment un système en un système équivalent."]},
 {"h": "III. Méthode de Gauss", "lines": [
  "1) Placer en L₁ une équation où le coefficient de x₁ (le pivot) est non nul, de préférence égal à 1.",
  "2) Éliminer x₁ dans L₂, …, Lₙ par Lᵢ ← Lᵢ + λL₁.",
  "3) Recommencer avec x₂ sur les lignes L₂, …, Lₙ, et ainsi de suite jusqu’à un système triangulaire.",
  "4) Résoudre par substitution en remontant de la dernière équation à la première."]},
 {"h": "IV. Cas particuliers", "lines": [
  "Une ligne 0 = 0 : infinité de solutions (on exprime certaines inconnues en fonction d’une autre).",
  "Une ligne 0 = k avec k ≠ 0 : aucune solution (S = ∅).",
  "Sinon : solution unique."]},
 {"h": "À retenir", "lines": [
  "Gauss : on rend le système triangulaire par opérations élémentaires, puis on remonte.",
  "Un système linéaire a une solution, aucune ou une infinité."]},
 {"h": "Application 1", "lines": [
  "Résoudre : x + y + z = 6 ; x − y + 2z = 5 ; 2x + y − z = 1.",
  "Solution : L₂ ← L₂ − L₁ : −2y + z = −1 ; L₃ ← L₃ − 2L₁ : −y − 3z = −11 ; L₃ ← 2L₃ − L₂ : −7z = −21 ⇒ z = 3 ; puis y = 2 ; x = 1. S = {(1 ; 2 ; 3)}."]},
 {"h": "Application 2", "lines": [
  "Résoudre : x + y + z = 2 ; x + 2y + 3z = 5 ; 2x + 3y + 4z = 7.",
  "Solution : L₂ ← L₂ − L₁ : y + 2z = 3 ; L₃ ← L₃ − 2L₁ : y + 2z = 3 ; L₃ ← L₃ − L₂ : 0 = 0. Infinité de solutions : y = 3 − 2z ; x = z − 1 ; S = {(z − 1 ; 3 − 2z ; z), z ∈ ℝ}."]},
 {"h": "Application 3", "lines": [
  "Résoudre : x + y = 3 ; 2x + 2y = 7.",
  "Solution : L₂ ← L₂ − 2L₁ : 0 = 1, impossible : S = ∅."]},
]

BOARDS["Chapitre 1 : Matrices, déterminants et inverse"] = [
 {"h": "Situation de départ", "lines": ["Un tableau de nombres (quantités, prix…) peut se manipuler comme un seul objet : la matrice. Elle permet d’écrire et de résoudre un système d’un seul coup : AX = B."]},
 {"h": "I. Définitions", "lines": [
  "Matrice de format (n, m) : tableau de n lignes et m colonnes ; aᵢⱼ est à l’intersection de la ligne i et de la colonne j.",
  "Matrice carrée d’ordre n (n = m) ; matrice ligne (n = 1) ; matrice colonne (m = 1).",
  "Matrice nulle O ; matrice identité Iₙ (1 sur la diagonale, 0 ailleurs) ; matrices diagonale et triangulaire.",
  "Transposée ᵗA : on échange lignes et colonnes."]},
 {"h": "II. Opérations", "lines": [
  "Somme (même format) : (A + B)ᵢⱼ = aᵢⱼ + bᵢⱼ ; produit par un réel : (λA)ᵢⱼ = λaᵢⱼ.",
  "Produit A × B (colonnes de A = lignes de B) : cᵢⱼ = Σₖ aᵢₖ bₖⱼ (ligne i de A par colonne j de B).",
  "En général AB ≠ BA ; AI = IA = A ; (AB)C = A(BC) ; A(B + C) = AB + AC.",
  "Puissances : Aᵖ = A × A × … × A (p facteurs) ; on conjecture puis on démontre par récurrence."]},
 {"h": "III. Déterminant", "lines": [
  "Ordre 2 : det(a b ; c d) = ad − bc.",
  "Ordre 3 (développement suivant la 1ʳᵉ ligne) : det A = a₁₁·Δ₁₁ − a₁₂·Δ₁₂ + a₁₃·Δ₁₃ (Δᵢⱼ : déterminant d’ordre 2 obtenu en supprimant la ligne i et la colonne j).",
  "Règle de Sarrus possible pour l’ordre 3.",
  "det(AB) = det A × det B."]},
 {"h": "IV. Matrice inverse", "lines": [
  "A carrée est inversible s’il existe A⁻¹ telle que A A⁻¹ = A⁻¹ A = I ; c’est le cas si et seulement si det A ≠ 0.",
  "Ordre 2 : A⁻¹ = (1/(ad − bc)) (d −b ; −c a).",
  "Ordre 3 : A⁻¹ = (1/det A) ᵗ(com A) (transposée de la comatrice des cofacteurs (−1)ⁱ⁺ʲ Δᵢⱼ).",
  "(AB)⁻¹ = B⁻¹A⁻¹."]},
 {"h": "V. Application aux systèmes", "lines": [
  "Le système s’écrit AX = B ; si det A ≠ 0 il a une solution unique X = A⁻¹B.",
  "Méthode de Cramer : xᵢ = det Aᵢ / det A (Aᵢ : A dont la colonne i est remplacée par B)."]},
 {"h": "À retenir", "lines": [
  "Produit : ligne × colonne ; AB ≠ BA en général.",
  "det(a b ; c d) = ad − bc ; A inversible ⇔ det A ≠ 0.",
  "AX = B ⇒ X = A⁻¹B."]},
 {"h": "Application 1", "lines": [
  "A = (1 2 ; 3 4) et B = (0 1 ; 1 0). Calculer AB, BA et det A.",
  "Solution : AB = (2 1 ; 4 3) ; BA = (3 4 ; 1 2) ≠ AB ; det A = 4 − 6 = −2."]},
 {"h": "Application 2", "lines": [
  "Calculer l’inverse de A = (2 1 ; 5 3) et résoudre 2x + y = 4 ; 5x + 3y = 11.",
  "Solution : det A = 6 − 5 = 1 ; A⁻¹ = (3 −1 ; −5 2) ; X = A⁻¹(4 ; 11) = (12 − 11 ; −20 + 22) = (1 ; 2) : x = 1, y = 2."]},
 {"h": "Application 3", "lines": [
  "M = (1 1 ; 1 1). Calculer M² et en déduire Mᵖ pour p ≥ 1.",
  "Solution : M² = (2 2 ; 2 2) = 2M ; par récurrence Mᵖ = 2ᵖ⁻¹M (si Mᵖ = 2ᵖ⁻¹M alors Mᵖ⁺¹ = 2ᵖ⁻¹M² = 2ᵖM)."]},
]

BOARDS["Chapitre 2 : Divisibilité, division euclidienne, nombres premiers, PGCD"] = [
 {"h": "Situation de départ", "lines": ["On veut carreler une pièce de 168 cm sur 288 cm avec des carreaux carrés les plus grands possible, sans découpe. Quelle taille choisir ?"]},
 {"h": "I. Divisibilité dans ℤ", "lines": [
  "b divise a (b ≠ 0) s’il existe k ∈ ℤ tel que a = kb : on note b | a ; a est un multiple de b.",
  "Si c | a et c | b alors c | (au + bv) pour tous entiers u, v.",
  "Transitivité : si a | b et b | c alors a | c."]},
 {"h": "II. Division euclidienne", "lines": [
  "Pour a ∈ ℤ et b ∈ ℕ*, il existe un unique couple (q ; r) tel que a = bq + r avec 0 ≤ r < b.",
  "q : quotient ; r : reste ; b | a ⇔ r = 0."]},
 {"h": "III. Nombres premiers", "lines": [
  "Un entier p ≥ 2 est premier s’il n’a que deux diviseurs positifs : 1 et p.",
  "Il existe une infinité de nombres premiers.",
  "Test : n ≥ 2 est premier s’il n’est divisible par aucun nombre premier p tel que p² ≤ n.",
  "Décomposition : tout entier n ≥ 2 s’écrit de façon unique comme produit de facteurs premiers."]},
 {"h": "IV. PGCD et PPCM", "lines": [
  "PGCD(a ; b) : plus grand diviseur commun ; PPCM(a ; b) : plus petit multiple commun positif.",
  "Algorithme d’Euclide : PGCD(a ; b) = PGCD(b ; r) ; le dernier reste non nul est le PGCD.",
  "PGCD(a ; b) × PPCM(a ; b) = |ab|.",
  "a et b sont premiers entre eux si PGCD(a ; b) = 1."]},
 {"h": "À retenir", "lines": [
  "a = bq + r, 0 ≤ r < b.",
  "Euclide : PGCD(a ; b) = PGCD(b ; r).",
  "PGCD × PPCM = ab."]},
 {"h": "Application 1", "lines": [
  "Calculer PGCD(168 ; 288) et PPCM(168 ; 288). Répondre à la situation de départ.",
  "Solution : 288 = 168 × 1 + 120 ; 168 = 120 × 1 + 48 ; 120 = 48 × 2 + 24 ; 48 = 24 × 2 + 0 ⇒ PGCD = 24 ; PPCM = 168 × 288/24 = 2 016. Carreaux de 24 cm de côté."]},
 {"h": "Application 2", "lines": [
  "89 est-il premier ?",
  "Solution : 9² = 81 < 89 < 10² ; 89 n’est divisible ni par 2, 3, 5 ni 7 : 89 est premier."]},
 {"h": "Application 3", "lines": [
  "Déterminer le quotient et le reste de la division euclidienne de −17 par 5.",
  "Solution : −17 = 5 × (−4) + 3 avec 0 ≤ 3 < 5 : q = −4 ; r = 3."]},
]

BOARDS["Chapitre 2 : Bézout, Gauss, congruences, Fermat et équations diophantiennes"] = [
 {"h": "Situation de départ", "lines": ["Quel jour de la semaine sera-t-on dans 1 000 jours ? Les congruences permettent de répondre sans calendrier."]},
 {"h": "I. Théorèmes de Bézout et de Gauss", "lines": [
  "Bézout : a et b sont premiers entre eux ⇔ il existe u, v ∈ ℤ tels que au + bv = 1.",
  "Plus généralement il existe u, v tels que au + bv = PGCD(a ; b) (on les obtient en remontant l’algorithme d’Euclide).",
  "Gauss : si a | bc et PGCD(a ; b) = 1 alors a | c.",
  "Conséquence : si a et b premiers entre eux divisent n, alors ab divise n."]},
 {"h": "II. Congruences", "lines": [
  "a ≡ b [n] ⇔ n | (a − b) ⇔ a et b ont le même reste dans la division par n.",
  "Compatibilité : si a ≡ b et c ≡ d [n] alors a + c ≡ b + d, ac ≡ bd et aᵏ ≡ bᵏ [n].",
  "Critères : un nombre est divisible par 3 (ou 9) si la somme de ses chiffres l’est ; par 11 si la somme alternée de ses chiffres l’est."]},
 {"h": "III. Petit théorème de Fermat", "lines": [
  "Si p est premier et a non divisible par p : aᵖ⁻¹ ≡ 1 [p].",
  "Pour tout entier a : aᵖ ≡ a [p]."]},
 {"h": "IV. Équations diophantiennes ax + by = c", "lines": [
  "Elle a des solutions entières si et seulement si d = PGCD(a ; b) divise c.",
  "Méthode : trouver une solution particulière (x₀ ; y₀) (Bézout), puis a(x − x₀) = −b(y − y₀) et appliquer Gauss.",
  "Si PGCD(a ; b) = 1 : x = x₀ + bk ; y = y₀ − ak (k ∈ ℤ)."]},
 {"h": "V. Systèmes de numération", "lines": [
  "En base b : n = aₖbᵏ + … + a₁b + a₀ avec 0 ≤ aᵢ < b ; on obtient les chiffres par divisions successives par b.",
  "Bases usuelles : 10 (décimal), 2 (binaire), 8 (octal), 16 (hexadécimal, chiffres 0…9, A…F)."]},
 {"h": "À retenir", "lines": [
  "Bézout : au + bv = 1 ⇔ PGCD = 1 ; Gauss : a | bc et a ∧ b = 1 ⇒ a | c.",
  "Fermat : aᵖ⁻¹ ≡ 1 [p].",
  "ax + by = c : solutions ⇔ PGCD(a ; b) | c."]},
 {"h": "Application 1", "lines": [
  "Trouver u et v tels que 14u + 25v = 1.",
  "Solution : 25 = 14 + 11 ; 14 = 11 + 3 ; 11 = 3 × 3 + 2 ; 3 = 2 + 1. En remontant : 1 = 3 − 2 = 4 × 3 − 11 = 4 × 14 − 5 × 11 = 9 × 14 − 5 × 25 : u = 9 ; v = −5."]},
 {"h": "Application 2", "lines": [
  "Quel est le reste de 2¹⁰⁰ dans la division par 7 ?",
  "Solution : 2³ = 8 ≡ 1 [7] ; 100 = 3 × 33 + 1 ⇒ 2¹⁰⁰ = (2³)³³ × 2 ≡ 2 [7] : le reste est 2."]},
 {"h": "Application 3", "lines": [
  "Résoudre dans ℤ² : 14x + 25y = 1.",
  "Solution : solution particulière (9 ; −5). 14(x − 9) = −25(y + 5) ; 14 ∧ 25 = 1 ⇒ 25 | x − 9 : x = 9 + 25k ; y = −5 − 14k, k ∈ ℤ."]},
]

BOARDS["Chapitre 3 : Nombres complexes — forme algébrique, module, argument, équations"] = [
 {"h": "Situation de départ", "lines": ["L’équation x² + 1 = 0 n’a pas de solution réelle. En inventant un nombre i tel que i² = −1, on peut résoudre toutes les équations du second degré."]},
 {"h": "I. Forme algébrique", "lines": [
  "ℂ : ensemble des nombres z = a + ib avec a, b réels et i² = −1.",
  "a = Re(z) partie réelle ; b = Im(z) partie imaginaire ; z réel si b = 0 ; imaginaire pur si a = 0.",
  "a + ib = a’ + ib’ ⇔ a = a’ et b = b’.",
  "Opérations comme dans ℝ en remplaçant i² par −1."]},
 {"h": "II. Représentation géométrique", "lines": [
  "Dans un repère orthonormé (O ; u⃗, v⃗), z = a + ib est l’affixe du point M(a ; b) et du vecteur OM⃗.",
  "Affixe de AB⃗ : z_B − z_A ; milieu de [AB] : (z_A + z_B)/2."]},
 {"h": "III. Conjugué", "lines": [
  "z̄ = a − ib (symétrique de M par rapport à l’axe des abscisses).",
  "z + z̄ = 2Re(z) ; z − z̄ = 2i Im(z) ; z z̄ = a² + b².",
  "Conjugué d’une somme, d’un produit, d’un quotient = somme, produit, quotient des conjugués.",
  "z réel ⇔ z̄ = z ; z imaginaire pur ⇔ z̄ = −z.",
  "Pour écrire un quotient sous forme algébrique, on multiplie par le conjugué du dénominateur."]},
 {"h": "IV. Module et argument", "lines": [
  "Module : |z| = √(a² + b²) = OM ; AB = |z_B − z_A|.",
  "|zz’| = |z||z’| ; |z/z’| = |z|/|z’| ; |z + z’| ≤ |z| + |z’|.",
  "Argument (z ≠ 0) : θ = (u⃗, OM⃗) [2π] avec cos θ = a/|z| et sin θ = b/|z|.",
  "arg(zz’) = arg z + arg z’ ; arg(z/z’) = arg z − arg z’ ; arg(zⁿ) = n arg z [2π].",
  "Forme trigonométrique : z = r(cos θ + i sin θ), r = |z|."]},
 {"h": "V. Équations du second degré", "lines": [
  "az² + bz + c = 0 (a ≠ 0) ; Δ = b² − 4ac.",
  "Coefficients réels : Δ > 0 : deux racines réelles ; Δ = 0 : une racine double −b/2a ; Δ < 0 : deux racines complexes conjuguées (−b ± i√(−Δ))/2a.",
  "Coefficients complexes : on cherche δ tel que δ² = Δ (δ = x + iy : x² − y² = Re Δ ; 2xy = Im Δ ; x² + y² = |Δ|), puis z = (−b ± δ)/2a."]},
 {"h": "À retenir", "lines": [
  "i² = −1 ; z z̄ = |z|².",
  "|z| = √(a² + b²) ; cos θ = a/|z|, sin θ = b/|z|.",
  "Δ < 0 : z = (−b ± i√−Δ)/2a."]},
 {"h": "Application 1", "lines": [
  "Écrire sous forme algébrique (2 + i)/(1 − i).",
  "Solution : (2 + i)(1 + i)/((1 − i)(1 + i)) = (2 + 2i + i − 1)/2 = 1/2 + (3/2)i."]},
 {"h": "Application 2", "lines": [
  "Module et argument de z = 1 + i√3, puis forme trigonométrique.",
  "Solution : |z| = √(1 + 3) = 2 ; cos θ = 1/2, sin θ = √3/2 ⇒ θ = π/3 ; z = 2(cos π/3 + i sin π/3)."]},
 {"h": "Application 3", "lines": [
  "Résoudre dans ℂ : z² − 2z + 5 = 0.",
  "Solution : Δ = 4 − 20 = −16 = (4i)² ; z₁ = (2 + 4i)/2 = 1 + 2i ; z₂ = 1 − 2i."]},
]

BOARDS["Chapitre 4 : Nombres complexes — forme exponentielle, géométrie, racines n-ièmes"] = [
 {"h": "Situation de départ", "lines": ["Multiplier un nombre complexe par i revient à faire tourner son point d’un quart de tour. Les complexes sont un outil puissant pour la géométrie."]},
 {"h": "I. Notation exponentielle", "lines": [
  "On note e^(iθ) = cos θ + i sin θ ; tout z ≠ 0 s’écrit z = r e^(iθ) (r = |z|, θ = arg z).",
  "e^(iθ) × e^(iθ’) = e^(i(θ + θ’)) ; 1/e^(iθ) = e^(−iθ) ; (e^(iθ))ⁿ = e^(inθ).",
  "Formule de Moivre : (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ.",
  "Formules d’Euler : cos θ = (e^(iθ) + e^(−iθ))/2 ; sin θ = (e^(iθ) − e^(−iθ))/(2i) (utiles pour linéariser)."]},
 {"h": "II. Interprétation géométrique", "lines": [
  "Pour A, B, C distincts : |(z_C − z_A)/(z_B − z_A)| = AC/AB et arg((z_C − z_A)/(z_B − z_A)) = (AB⃗, AC⃗) [2π].",
  "A, B, C alignés ⇔ (z_C − z_A)/(z_B − z_A) réel ; (AB) ⊥ (AC) ⇔ ce quotient est imaginaire pur.",
  "|z − z_A| = R : cercle de centre A de rayon R ; |z − z_A| = |z − z_B| : médiatrice de [AB]."]},
 {"h": "III. Écritures complexes des transformations", "lines": [
  "Translation de vecteur d’affixe b : z’ = z + b.",
  "Homothétie de centre Ω(ω), de rapport k : z’ − ω = k(z − ω).",
  "Rotation de centre Ω, d’angle θ : z’ − ω = e^(iθ)(z − ω)."]},
 {"h": "IV. Racines n-ièmes", "lines": [
  "Racines n-ièmes de l’unité : zₖ = e^(2ikπ/n), k = 0, 1, …, n − 1 ; elles forment un polygone régulier inscrit dans le cercle unité ; leur somme est nulle.",
  "Racines n-ièmes de a = r e^(iθ) : zₖ = r^(1/n) e^(i(θ + 2kπ)/n), k = 0, …, n − 1.",
  "Racines cubiques de l’unité : 1, j = e^(2iπ/3), j² ; 1 + j + j² = 0."]},
 {"h": "À retenir", "lines": [
  "z = r e^(iθ) ; e^(iθ)e^(iθ’) = e^(i(θ+θ’)).",
  "arg((z_C − z_A)/(z_B − z_A)) = (AB⃗, AC⃗).",
  "Rotation : z’ − ω = e^(iθ)(z − ω)."]},
 {"h": "Application 1", "lines": [
  "Écrire (1 + i)⁸ sous forme algébrique.",
  "Solution : 1 + i = √2 e^(iπ/4) ⇒ (1 + i)⁸ = (√2)⁸ e^(2iπ) = 16."]},
 {"h": "Application 2", "lines": [
  "A(1), B(3 + 2i), C(−1 + 2i). Montrer que ABC est rectangle isocèle en A.",
  "Solution : (z_C − z_A)/(z_B − z_A) = (−2 + 2i)/(2 + 2i) = (−2 + 2i)(2 − 2i)/8 = 8i/8 = i : module 1 (AC = AB) et argument π/2 : triangle rectangle isocèle en A."]},
 {"h": "Application 3", "lines": [
  "Résoudre z³ = 8i.",
  "Solution : 8i = 8 e^(iπ/2) ⇒ zₖ = 2 e^(i(π/6 + 2kπ/3)) : z₀ = √3 + i ; z₁ = 2e^(5iπ/6) = −√3 + i ; z₂ = 2e^(3iπ/2) = −2i."]},
]

BOARDS["Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes"] = [
 {"h": "Situation de départ", "lines": ["Avant de tracer la courbe d’une fonction, on cherche ce qui peut simplifier l’étude : symétries, comportement aux bornes, droites dont la courbe se rapproche."]},
 {"h": "I. Domaine, parité, périodicité", "lines": [
  "D_f : ensemble des réels x pour lesquels f(x) existe (dénominateur ≠ 0, radicande ≥ 0, argument du ln > 0).",
  "f paire : D_f symétrique et f(−x) = f(x) : courbe symétrique par rapport à (Oy).",
  "f impaire : f(−x) = −f(x) : courbe symétrique par rapport à O.",
  "f périodique de période T : f(x + T) = f(x) ; on l’étudie sur un intervalle de longueur T."]},
 {"h": "II. Éléments de symétrie", "lines": [
  "La droite x = a est axe de symétrie ⇔ f(2a − x) = f(x) pour tout x de D_f (D_f symétrique par rapport à a).",
  "Le point Ω(a ; b) est centre de symétrie ⇔ f(2a − x) + f(x) = 2b."]},
 {"h": "III. Limites : théorèmes usuels", "lines": [
  "Opérations sur les limites ; formes indéterminées : ∞ − ∞, 0 × ∞, ∞/∞, 0/0.",
  "Comparaison : si f ≤ g et lim f = +∞ alors lim g = +∞ ; théorème des gendarmes : g ≤ f ≤ h et lim g = lim h = l ⇒ lim f = l.",
  "Fonction composée : si lim_{x→a} u(x) = b et lim_{X→b} v(X) = c alors lim_{x→a} v(u(x)) = c.",
  "Limite à gauche et à droite en a : lim_{x→a⁻} et lim_{x→a⁺}."]},
 {"h": "IV. Asymptotes", "lines": [
  "lim_{x→a} f(x) = ±∞ : droite x = a asymptote verticale.",
  "lim_{x→±∞} f(x) = b : droite y = b asymptote horizontale.",
  "lim_{x→±∞} [f(x) − (ax + b)] = 0 : droite y = ax + b asymptote oblique ; a = lim f(x)/x et b = lim [f(x) − ax].",
  "Position relative : signe de f(x) − (ax + b).",
  "Branches paraboliques : lim f(x)/x = ±∞ (direction (Oy)) ou 0 (direction (Ox))."]},
 {"h": "À retenir", "lines": [
  "Paire : f(−x) = f(x) ; impaire : f(−x) = −f(x).",
  "Centre Ω(a ; b) : f(2a − x) + f(x) = 2b.",
  "Asymptote oblique : lim [f(x) − (ax + b)] = 0."]},
 {"h": "Application 1", "lines": [
  "Étudier la parité de f(x) = x³ − 3x et de g(x) = x² + cos x.",
  "Solution : f(−x) = −x³ + 3x = −f(x) : f impaire ; g(−x) = x² + cos x = g(x) : g paire."]},
 {"h": "Application 2", "lines": [
  "f(x) = (x² + 1)/(x − 1). Déterminer les asymptotes de sa courbe.",
  "Solution : lim_{x→1} f(x) = ±∞ : x = 1 asymptote verticale. f(x) = x + 1 + 2/(x − 1) ⇒ f(x) − (x + 1) → 0 en ±∞ : y = x + 1 asymptote oblique."]},
 {"h": "Application 3", "lines": [
  "Montrer que Ω(1 ; 2) est centre de symétrie de la courbe de f(x) = (2x + 1)/(x − 1).",
  "Solution : f(2 − x) = (5 − 2x)/(1 − x) = (2x − 5)/(x − 1) ; f(2 − x) + f(x) = (4x − 4)/(x − 1) = 4 = 2 × 2 : Ω est centre de symétrie."]},
]

BOARDS["Chapitre 5 : Continuité, dérivabilité, point d’inflexion, bijection réciproque"] = [
 {"h": "Situation de départ", "lines": ["L’équation x³ + x − 1 = 0 n’a pas de solution évidente. Peut-on quand même prouver qu’elle a une solution et l’encadrer ?"]},
 {"h": "I. Continuité", "lines": [
  "f est continue en a si lim_{x→a} f(x) = f(a) ; continue sur I si elle l’est en tout point de I.",
  "Prolongement par continuité : si f n’est pas définie en a mais lim_{x→a} f(x) = l (finie), on pose g(a) = l.",
  "Les fonctions usuelles (polynômes, rationnelles, racine, sin, cos, ln, exp) sont continues sur leur domaine.",
  "L’image d’un intervalle par une fonction continue est un intervalle."]},
 {"h": "II. Théorème des valeurs intermédiaires", "lines": [
  "Si f est continue sur [a ; b], tout réel k compris entre f(a) et f(b) a au moins un antécédent dans [a ; b].",
  "Si de plus f est strictement monotone, l’équation f(x) = k a une solution unique (théorème de la bijection).",
  "Cas usuel : f(a)·f(b) < 0 ⇒ f(x) = 0 a une solution dans ]a ; b[ ; on l’encadre par dichotomie."]},
 {"h": "III. Dérivabilité", "lines": [
  "f est dérivable en a si lim_{h→0} (f(a + h) − f(a))/h = f’(a) existe et est finie.",
  "Tangente en A(a ; f(a)) : y = f’(a)(x − a) + f(a).",
  "Dérivable à gauche et à droite avec des nombres dérivés différents : point anguleux (deux demi-tangentes).",
  "Si le taux d’accroissement tend vers ±∞ : tangente verticale.",
  "Dérivable ⇒ continue (la réciproque est fausse : |x| en 0)."]},
 {"h": "IV. Dérivées et applications", "lines": [
  "(u + v)’ = u’ + v’ ; (uv)’ = u’v + uv’ ; (u/v)’ = (u’v − uv’)/v² ; (v ∘ u)’ = u’ × v’ ∘ u ; (uⁿ)’ = n u’ uⁿ⁻¹ ; (√u)’ = u’/(2√u).",
  "Signe de f’ ⇒ sens de variation ; f’ s’annule en changeant de signe ⇒ extremum.",
  "Point d’inflexion : f’’ s’annule en changeant de signe (la courbe traverse sa tangente).",
  "Inégalité des accroissements finis : si m ≤ f’ ≤ M sur [a ; b] alors m(b − a) ≤ f(b) − f(a) ≤ M(b − a)."]},
 {"h": "V. Bijection réciproque", "lines": [
  "Si f est continue et strictement monotone sur I, elle réalise une bijection de I sur J = f(I) ; f⁻¹ : J → I.",
  "f⁻¹ est continue, de même sens de variation que f ; les courbes de f et f⁻¹ sont symétriques par rapport à la droite y = x.",
  "Si f’(x₀) ≠ 0 avec y₀ = f(x₀) : (f⁻¹)’(y₀) = 1/f’(x₀)."]},
 {"h": "À retenir", "lines": [
  "TVI + stricte monotonie ⇒ solution unique.",
  "Tangente : y = f’(a)(x − a) + f(a).",
  "(f⁻¹)’(y₀) = 1/f’(f⁻¹(y₀))."]},
 {"h": "Application 1", "lines": [
  "Montrer que x³ + x − 1 = 0 a une unique solution α dans [0 ; 1] et l’encadrer à 10⁻¹ près.",
  "Solution : f(x) = x³ + x − 1 est continue et strictement croissante (f’ = 3x² + 1 > 0) ; f(0) = −1 < 0 et f(1) = 1 > 0 ⇒ α unique. f(0,6) ≈ −0,18 et f(0,7) ≈ 0,04 ⇒ 0,6 < α < 0,7."]},
 {"h": "Application 2", "lines": [
  "Équation de la tangente à la courbe de f(x) = x² − 3x au point d’abscisse 1.",
  "Solution : f(1) = −2 ; f’(x) = 2x − 3 ⇒ f’(1) = −1 ; y = −(x − 1) − 2 = −x − 1."]},
 {"h": "Application 3", "lines": [
  "f(x) = x³ − 3x² + 1. Étudier la concavité et trouver le point d’inflexion.",
  "Solution : f’(x) = 3x² − 6x ; f’’(x) = 6x − 6 s’annule en x = 1 en changeant de signe : point d’inflexion I(1 ; −1)."]},
]

BOARDS["Chapitre 6 : Fonctions logarithme népérien et exponentielle"] = [
 {"h": "Situation de départ", "lines": ["Une population double tous les 10 ans. Au bout de combien d’années aura-t-elle été multipliée par 50 ? Les fonctions ln et exp répondent à ce genre de question."]},
 {"h": "I. Logarithme népérien", "lines": [
  "ln est la primitive sur ]0 ; +∞[ de x ↦ 1/x qui s’annule en 1 : ln 1 = 0 ; (ln x)’ = 1/x.",
  "ln(ab) = ln a + ln b ; ln(a/b) = ln a − ln b ; ln(1/a) = −ln a ; ln(aⁿ) = n ln a ; ln √a = ½ ln a.",
  "ln est strictement croissante : ln a = ln b ⇔ a = b ; ln a < ln b ⇔ a < b ; ln x > 0 ⇔ x > 1.",
  "Le nombre e vérifie ln e = 1 (e ≈ 2,718).",
  "Limites : lim_{x→0⁺} ln x = −∞ ; lim_{x→+∞} ln x = +∞ ; lim ln x / x = 0 (x→+∞) ; lim x ln x = 0 (x→0⁺) ; lim_{x→0} ln(1 + x)/x = 1.",
  "(ln u)’ = u’/u (u > 0) ; une primitive de u’/u est ln|u|."]},
 {"h": "II. Exponentielle", "lines": [
  "exp est la bijection réciproque de ln : y = eˣ ⇔ x = ln y (y > 0).",
  "eˣ > 0 ; e⁰ = 1 ; eᵃ⁺ᵇ = eᵃeᵇ ; e⁻ᵃ = 1/eᵃ ; (eᵃ)ⁿ = eⁿᵃ ; ln(eˣ) = x ; e^(ln x) = x (x > 0).",
  "(eˣ)’ = eˣ ; (eᵘ)’ = u’eᵘ ; exp est strictement croissante.",
  "Limites : lim_{x→−∞} eˣ = 0 ; lim_{x→+∞} eˣ = +∞ ; lim eˣ/x = +∞ ; lim x eˣ = 0 (x→−∞) ; lim_{x→0} (eˣ − 1)/x = 1.",
  "Les courbes de ln et exp sont symétriques par rapport à la droite y = x."]},
 {"h": "III. Puissances et croissances comparées", "lines": [
  "Pour a > 0 : aˣ = e^(x ln a) ; logarithme de base a : log_a x = ln x/ln a (log décimal : base 10).",
  "x^α = e^(α ln x) pour x > 0.",
  "En +∞ : l’exponentielle l’emporte sur les puissances, qui l’emportent sur le logarithme : lim eˣ/xⁿ = +∞ ; lim (ln x)/xⁿ = 0."]},
 {"h": "À retenir", "lines": [
  "ln(ab) = ln a + ln b ; eᵃ⁺ᵇ = eᵃeᵇ.",
  "(ln u)’ = u’/u ; (eᵘ)’ = u’eᵘ.",
  "lim ln x/x = 0 ; lim eˣ/x = +∞."]},
 {"h": "Application 1", "lines": [
  "Résoudre : ln(x − 1) + ln(x + 1) = ln 3.",
  "Solution : domaine x > 1 ; ln(x² − 1) = ln 3 ⇒ x² = 4 ⇒ x = 2 (x = −2 rejeté) : S = {2}."]},
 {"h": "Application 2", "lines": [
  "Résoudre : e²ˣ − 3eˣ + 2 = 0.",
  "Solution : X = eˣ > 0 : X² − 3X + 2 = 0 ⇒ X = 1 ou X = 2 ⇒ x = 0 ou x = ln 2."]},
 {"h": "Application 3", "lines": [
  "Une population double tous les 10 ans : P(t) = P₀ × 2^(t/10). Quand aura-t-elle été multipliée par 50 ?",
  "Solution : 2^(t/10) = 50 ⇒ (t/10) ln 2 = ln 50 ⇒ t = 10 ln 50/ln 2 ≈ 56,4 ans."]},
]

BOARDS["Chapitre 7 : Primitives et intégrale"] = [
 {"h": "Situation de départ", "lines": ["Connaissant la vitesse d’un mobile à chaque instant, comment retrouver la distance parcourue ? Il faut « remonter » de la dérivée à la fonction : c’est la primitive."]},
 {"h": "I. Primitives", "lines": [
  "F est une primitive de f sur I si F’ = f sur I.",
  "Toute fonction continue sur un intervalle admet des primitives ; elles diffèrent d’une constante : F + k.",
  "Il existe une seule primitive prenant une valeur donnée en un point donné."]},
 {"h": "II. Primitives usuelles", "lines": [
  "xⁿ → xⁿ⁺¹/(n + 1) (n ≠ −1) ; 1/x → ln|x| ; 1/x² → −1/x ; 1/√x → 2√x.",
  "eˣ → eˣ ; cos x → sin x ; sin x → −cos x ; 1 + tan²x → tan x.",
  "Composées : u’uⁿ → uⁿ⁺¹/(n + 1) ; u’/u → ln|u| ; u’/√u → 2√u ; u’eᵘ → eᵘ ; u’cos u → sin u ; u’ sin u → −cos u."]},
 {"h": "III. Intégrale", "lines": [
  "Si F est une primitive de f continue sur [a ; b] : ∫ₐᵇ f(x) dx = F(b) − F(a) = [F(x)]ₐᵇ.",
  "Pour f ≥ 0 : ∫ₐᵇ f(x) dx est l’aire (en unités d’aire) du domaine entre la courbe, l’axe des abscisses et les droites x = a, x = b.",
  "x ↦ ∫ₐˣ f(t) dt est la primitive de f qui s’annule en a."]},
 {"h": "IV. Propriétés", "lines": [
  "Linéarité : ∫(αf + βg) = α∫f + β∫g.",
  "Chasles : ∫ₐᶜ f = ∫ₐᵇ f + ∫_b^c f ; ∫_b^a f = −∫ₐᵇ f.",
  "Positivité : f ≥ 0 sur [a ; b] (a ≤ b) ⇒ ∫ₐᵇ f ≥ 0 ; f ≤ g ⇒ ∫f ≤ ∫g ; |∫f| ≤ ∫|f|.",
  "Inégalité de la moyenne : m ≤ f ≤ M ⇒ m(b − a) ≤ ∫ₐᵇ f ≤ M(b − a) ; valeur moyenne μ = (1/(b − a)) ∫ₐᵇ f.",
  "f paire : ∫₋ₐᵃ f = 2∫₀ᵃ f ; f impaire : ∫₋ₐᵃ f = 0 ; f de période T : ∫ₐ^(a+T) f = ∫₀ᵀ f."]},
 {"h": "À retenir", "lines": [
  "F’ = f ; ∫ₐᵇ f = F(b) − F(a).",
  "u’uⁿ → uⁿ⁺¹/(n + 1) ; u’/u → ln|u| ; u’eᵘ → eᵘ.",
  "Aire = ∫ f si f ≥ 0."]},
 {"h": "Application 1", "lines": [
  "Déterminer la primitive F de f(x) = 3x² − 4x + 1 telle que F(1) = 2.",
  "Solution : F(x) = x³ − 2x² + x + k ; F(1) = 0 + k = 2 ⇒ F(x) = x³ − 2x² + x + 2."]},
 {"h": "Application 2", "lines": [
  "Calculer I = ∫₀¹ 2x/(x² + 1) dx.",
  "Solution : de la forme u’/u : I = [ln(x² + 1)]₀¹ = ln 2."]},
 {"h": "Application 3", "lines": [
  "Calculer l’aire du domaine limité par la courbe de f(x) = x², l’axe (Ox) et les droites x = 0 et x = 3.",
  "Solution : A = ∫₀³ x² dx = [x³/3]₀³ = 9 unités d’aire."]},
]

BOARDS["Chapitre 7 : Techniques d’intégration, aires et volumes"] = [
 {"h": "Situation de départ", "lines": ["Comment calculer ∫ x eˣ dx, alors que x eˣ n’est la dérivée d’aucune fonction usuelle évidente ? Et comment calculer le volume d’un ballon de rugby ?"]},
 {"h": "I. Intégration par parties", "lines": [
  "Si u et v sont dérivables à dérivées continues sur [a ; b] : ∫ₐᵇ u(x)v’(x) dx = [u(x)v(x)]ₐᵇ − ∫ₐᵇ u’(x)v(x) dx.",
  "On choisit u qui se simplifie en dérivant (polynôme, ln) et v’ facile à intégrer (eˣ, cos, sin)."]},
 {"h": "II. Changement de variable", "lines": [
  "∫ₐᵇ f(u(x)) u’(x) dx = ∫_{u(a)}^{u(b)} f(t) dt.",
  "Linéarisation : cos²x = (1 + cos 2x)/2 ; sin²x = (1 − cos 2x)/2 (ou formules d’Euler)."]},
 {"h": "III. Calcul d’aires", "lines": [
  "Aire entre la courbe de f, l’axe (Ox) et x = a, x = b : A = ∫ₐᵇ |f(x)| dx.",
  "Aire entre deux courbes (f ≥ g sur [a ; b]) : A = ∫ₐᵇ (f(x) − g(x)) dx.",
  "Unité d’aire : u.a = ‖i⃗‖ × ‖j⃗‖ (en cm²)."]},
 {"h": "IV. Calcul de volumes", "lines": [
  "Si S(z) est l’aire de la section par le plan de cote z : V = ∫ₐᵇ S(z) dz.",
  "Solide de révolution autour de (Ox) : V = π ∫ₐᵇ f(x)² dx.",
  "Exemples : cône : V = πR²h/3 ; sphère : V = 4πR³/3."]},
 {"h": "À retenir", "lines": [
  "IPP : ∫uv’ = [uv] − ∫u’v.",
  "Aire entre deux courbes : ∫(f − g).",
  "Volume de révolution : π∫f²."]},
 {"h": "Application 1", "lines": [
  "Calculer I = ∫₀¹ x eˣ dx.",
  "Solution : u = x, v’ = eˣ ⇒ u’ = 1, v = eˣ : I = [x eˣ]₀¹ − ∫₀¹ eˣ dx = e − (e − 1) = 1."]},
 {"h": "Application 2", "lines": [
  "Calculer J = ∫₁ᵉ ln x dx.",
  "Solution : u = ln x, v’ = 1 ⇒ u’ = 1/x, v = x : J = [x ln x]₁ᵉ − ∫₁ᵉ 1 dx = e − (e − 1) = 1."]},
 {"h": "Application 3", "lines": [
  "Calculer le volume engendré par la rotation autour de (Ox) de la courbe y = √x pour 0 ≤ x ≤ 4.",
  "Solution : V = π ∫₀⁴ x dx = π [x²/2]₀⁴ = 8π unités de volume."]},
]

BOARDS["Chapitre 8 : Équations différentielles"] = [
 {"h": "Situation de départ", "lines": ["Une tasse de thé refroidit d’autant plus vite qu’elle est chaude. Ce phénomène se traduit par une équation reliant une fonction à sa dérivée."]},
 {"h": "I. Équation y’ = ay", "lines": [
  "Les solutions de y’ = ay (a réel) sont les fonctions y(x) = C e^(ax), C ∈ ℝ.",
  "Avec la condition y(x₀) = y₀ il existe une solution unique : y(x) = y₀ e^(a(x − x₀))."]},
 {"h": "II. Équation y’ = ay + b", "lines": [
  "Solution particulière constante (a ≠ 0) : y₀ = −b/a.",
  "Solutions générales : y(x) = C e^(ax) − b/a.",
  "Plus généralement y’ = ay + f(x) : solution = solution générale de y’ = ay + une solution particulière."]},
 {"h": "III. Équation y’’ + ω²y = 0", "lines": [
  "Solutions : y(x) = A cos ωx + B sin ωx (= R cos(ωx + φ)).",
  "Les conditions initiales y(0) et y’(0) déterminent A et B (oscillations harmoniques)."]},
 {"h": "IV. Équation ay’’ + by’ + cy = 0", "lines": [
  "Équation caractéristique : ar² + br + c = 0 ; Δ = b² − 4ac.",
  "Δ > 0 (racines r₁, r₂) : y = A e^(r₁x) + B e^(r₂x).",
  "Δ = 0 (racine double r) : y = (Ax + B) e^(rx).",
  "Δ < 0 (racines α ± iβ) : y = e^(αx)(A cos βx + B sin βx)."]},
 {"h": "À retenir", "lines": [
  "y’ = ay ⇒ y = Ce^(ax) ; y’ = ay + b ⇒ y = Ce^(ax) − b/a.",
  "y’’ + ω²y = 0 ⇒ y = A cos ωx + B sin ωx.",
  "ay’’ + by’ + cy = 0 : équation caractéristique."]},
 {"h": "Application 1", "lines": [
  "Résoudre y’ = −2y + 6 avec y(0) = 1.",
  "Solution : y = C e^(−2x) + 3 ; y(0) = C + 3 = 1 ⇒ C = −2 : y = 3 − 2e^(−2x)."]},
 {"h": "Application 2", "lines": [
  "Résoudre y’’ + 4y = 0 avec y(0) = 1 et y’(0) = 2.",
  "Solution : y = A cos 2x + B sin 2x ; y(0) = A = 1 ; y’(0) = 2B = 2 ⇒ B = 1 : y = cos 2x + sin 2x."]},
 {"h": "Application 3", "lines": [
  "Résoudre y’’ − 3y’ + 2y = 0.",
  "Solution : r² − 3r + 2 = 0 ⇒ r = 1 ou r = 2 : y = A eˣ + B e²ˣ (A, B réels)."]},
]

BOARDS["Chapitre 9 : Angles orientés, cocyclicité, barycentre, déterminant"] = [
 {"h": "Situation de départ", "lines": ["Quatre points sont-ils sur un même cercle ? Les angles orientés donnent un critère simple pour le savoir."]},
 {"h": "I. Angles orientés", "lines": [
  "(u⃗, v⃗) est défini à 2kπ près ; mesure principale dans ]−π ; π].",
  "Chasles : (u⃗, v⃗) + (v⃗, w⃗) = (u⃗, w⃗) [2π] ; (v⃗, u⃗) = −(u⃗, v⃗) ; (−u⃗, v⃗) = (u⃗, v⃗) + π.",
  "Colinéaires ⇔ (u⃗, v⃗) = 0 [π] ; orthogonaux ⇔ (u⃗, v⃗) = π/2 [π]."]},
 {"h": "II. Angle inscrit et cocyclicité", "lines": [
  "Angle inscrit : si M est sur le cercle de centre O passant par A et B : 2(MA⃗, MB⃗) = (OA⃗, OB⃗) [2π].",
  "Angle tangente-corde : si (Ax) est tangente en A : 2(Ax⃗, AB⃗) = (OA⃗, OB⃗) [2π].",
  "Quatre points A, B, C, D distincts non alignés sont cocycliques ⇔ (CA⃗, CB⃗) = (DA⃗, DB⃗) [π].",
  "Ensemble des points M tels que (MA⃗, MB⃗) = θ [π] (θ ≠ 0 [π]) : un cercle passant par A et B (privé de A et B)."]},
 {"h": "III. Barycentre", "lines": [
  "G barycentre de (A, α), (B, β) (α + β ≠ 0) : αGA⃗ + βGB⃗ = 0⃗ ⇔ AG⃗ = (β/(α + β)) AB⃗.",
  "Pour tout point M : αMA⃗ + βMB⃗ + γMC⃗ = (α + β + γ) MG⃗.",
  "Coordonnées : x_G = (αx_A + βx_B + γx_C)/(α + β + γ), de même pour y (et z).",
  "Associativité : on peut remplacer des points par leur barycentre partiel affecté de la somme de leurs coefficients.",
  "Isobarycentre de A, B, C : centre de gravité du triangle."]},
 {"h": "IV. Déterminant de deux vecteurs", "lines": [
  "det(u⃗, v⃗) = xy’ − x’y pour u⃗(x ; y), v⃗(x’ ; y’).",
  "u⃗ et v⃗ colinéaires ⇔ det(u⃗, v⃗) = 0.",
  "|det(AB⃗, AC⃗)| est l’aire du parallélogramme construit sur AB⃗, AC⃗ ; aire du triangle ABC = ½ |det(AB⃗, AC⃗)|.",
  "det(u⃗, v⃗) = ‖u⃗‖‖v⃗‖ sin(u⃗, v⃗)."]},
 {"h": "À retenir", "lines": [
  "Cocycliques : (CA⃗, CB⃗) = (DA⃗, DB⃗) [π].",
  "Barycentre : αMA⃗ + βMB⃗ = (α + β)MG⃗.",
  "det(u⃗, v⃗) = xy’ − x’y."]},
 {"h": "Application 1", "lines": [
  "A(1 ; 2), B(4 ; −1). Déterminer le barycentre G de (A, 2), (B, 1).",
  "Solution : x_G = (2 × 1 + 4)/3 = 2 ; y_G = (2 × 2 − 1)/3 = 1 : G(2 ; 1)."]},
 {"h": "Application 2", "lines": [
  "A(1 ; 1), B(3 ; 2), C(0 ; 4). Calculer l’aire du triangle ABC.",
  "Solution : AB⃗(2 ; 1), AC⃗(−1 ; 3) ; det = 2 × 3 − 1 × (−1) = 7 ; aire = 7/2 u.a."]},
 {"h": "Application 3", "lines": [
  "Simplifier (u⃗, v⃗) + (v⃗, −u⃗) sachant que u⃗ et v⃗ sont non nuls.",
  "Solution : par Chasles = (u⃗, −u⃗) = π [2π]."]},
]

BOARDS["Chapitre 10 : Produit scalaire, géométrie de l’espace, produit vectoriel"] = [
 {"h": "Situation de départ", "lines": ["Comment calculer l’angle entre deux arêtes d’un cube, ou la distance d’un point à un plan ? Le produit scalaire et le produit vectoriel le permettent."]},
 {"h": "I. Produit scalaire", "lines": [
  "u⃗·v⃗ = ‖u⃗‖‖v⃗‖ cos(u⃗, v⃗) ; en repère orthonormé : u⃗·v⃗ = xx’ + yy’ + zz’.",
  "‖u⃗‖ = √(x² + y² + z²) ; u⃗ ⊥ v⃗ ⇔ u⃗·v⃗ = 0.",
  "u⃗·v⃗ = ½(‖u⃗ + v⃗‖² − ‖u⃗‖² − ‖v⃗‖²) ; projection : AB⃗·AC⃗ = AB⃗·AH⃗ (H projeté de C sur (AB))."]},
 {"h": "II. Droites et plans de l’espace", "lines": [
  "Droite passant par A, de vecteur directeur u⃗(a ; b ; c) : x = x_A + at ; y = y_A + bt ; z = z_A + ct (t ∈ ℝ).",
  "Plan passant par A, dirigé par u⃗ et v⃗ : M = A + su⃗ + tv⃗.",
  "Plan de vecteur normal n⃗(a ; b ; c) : ax + by + cz + d = 0.",
  "Distance de M₀ au plan P : d = |ax₀ + by₀ + cz₀ + d|/√(a² + b² + c²).",
  "Sphère de centre Ω, de rayon R : (x − x_Ω)² + (y − y_Ω)² + (z − z_Ω)² = R²."]},
 {"h": "III. Produit vectoriel", "lines": [
  "u⃗ ∧ v⃗ est orthogonal à u⃗ et à v⃗ ; (u⃗, v⃗, u⃗ ∧ v⃗) est direct ; ‖u⃗ ∧ v⃗‖ = ‖u⃗‖‖v⃗‖ |sin(u⃗, v⃗)|.",
  "Coordonnées : u⃗ ∧ v⃗ = (yz’ − zy’ ; zx’ − xz’ ; xy’ − yx’).",
  "u⃗ ∧ v⃗ = 0⃗ ⇔ u⃗ et v⃗ colinéaires ; v⃗ ∧ u⃗ = −u⃗ ∧ v⃗.",
  "Aire du triangle ABC = ½ ‖AB⃗ ∧ AC⃗‖ ; un vecteur normal au plan (ABC) est AB⃗ ∧ AC⃗.",
  "Distance de M à la droite (A, u⃗) : d = ‖AM⃗ ∧ u⃗‖/‖u⃗‖."]},
 {"h": "À retenir", "lines": [
  "u⃗·v⃗ = xx’ + yy’ + zz’ ; plan : ax + by + cz + d = 0.",
  "d(M, P) = |ax₀ + by₀ + cz₀ + d|/√(a² + b² + c²).",
  "Aire(ABC) = ½‖AB⃗ ∧ AC⃗‖."]},
 {"h": "Application 1", "lines": [
  "A(1 ; 0 ; 0), B(0 ; 1 ; 0), C(0 ; 0 ; 1). Déterminer une équation du plan (ABC).",
  "Solution : AB⃗(−1 ; 1 ; 0), AC⃗(−1 ; 0 ; 1) ; n⃗ = AB⃗ ∧ AC⃗ = (1 ; 1 ; 1) ; plan : x + y + z − 1 = 0."]},
 {"h": "Application 2", "lines": [
  "Calculer la distance de l’origine O au plan (ABC) précédent et l’aire du triangle ABC.",
  "Solution : d = |−1|/√3 = √3/3 ; aire = ½‖(1 ; 1 ; 1)‖ = √3/2."]},
 {"h": "Application 3", "lines": [
  "Calculer l’angle entre u⃗(1 ; 1 ; 0) et v⃗(1 ; 0 ; 1).",
  "Solution : u⃗·v⃗ = 1 ; ‖u⃗‖ = ‖v⃗‖ = √2 ⇒ cos θ = 1/2 ⇒ θ = π/3."]},
]

BOARDS["Chapitre 11 : Transformations du plan — translations, homothéties, réflexions, rotations"] = [
 {"h": "Situation de départ", "lines": ["Un motif de carrelage se répète en glissant, en tournant ou en se reflétant. Chaque mouvement est une transformation du plan."]},
 {"h": "I. Transformation du plan", "lines": [
  "Application qui associe à tout point M un unique point M’, et telle que tout point est l’image d’un unique point (bijection).",
  "Point invariant : f(M) = M ; composée g ∘ f ; transformation réciproque f⁻¹."]},
 {"h": "II. Translation", "lines": [
  "t_u⃗ : MM’⃗ = u⃗ ; écriture complexe z’ = z + b ; analytique : x’ = x + a, y’ = y + b.",
  "Aucun point invariant (u⃗ ≠ 0⃗) ; t_u⃗ ∘ t_v⃗ = t_{u⃗+v⃗}."]},
 {"h": "III. Homothétie", "lines": [
  "h(Ω, k), k ≠ 0 : ΩM’⃗ = k ΩM⃗ ; z’ − ω = k(z − ω).",
  "M’N’⃗ = k MN⃗ : elle multiplie les distances par |k| et les aires par k² ; elle conserve les angles et le parallélisme."]},
 {"h": "IV. Réflexion", "lines": [
  "Symétrie orthogonale d’axe Δ : Δ est la médiatrice de [MM’] (M ∉ Δ).",
  "Elle conserve les distances et change l’orientation des angles ; s ∘ s = Id.",
  "Composée de deux réflexions d’axes parallèles : translation ; d’axes sécants en O : rotation de centre O."]},
 {"h": "V. Rotation", "lines": [
  "r(Ω, θ) : ΩM’ = ΩM et (ΩM⃗, ΩM’⃗) = θ [2π] ; z’ − ω = e^(iθ)(z − ω).",
  "Elle conserve les distances et les angles orientés ; r(Ω, θ) ∘ r(Ω, θ’) = r(Ω, θ + θ’)."]},
 {"h": "À retenir", "lines": [
  "Translation z’ = z + b ; homothétie z’ − ω = k(z − ω) ; rotation z’ − ω = e^(iθ)(z − ω).",
  "Translations, réflexions et rotations conservent les distances."]},
 {"h": "Application 1", "lines": [
  "Déterminer l’écriture complexe de la rotation de centre Ω(1 + i), d’angle π/2.",
  "Solution : z’ − (1 + i) = i(z − 1 − i) ⇒ z’ = iz + 2."]},
 {"h": "Application 2", "lines": [
  "Nature de la transformation z’ = −2z + 3.",
  "Solution : homothétie de rapport −2 ; centre ω = −2ω + 3 ⇒ ω = 1 : homothétie de centre Ω(1), de rapport −2."]},
 {"h": "Application 3", "lines": [
  "Image du point A(2 + i) par la translation de vecteur u⃗(−1 + 3i), puis par la rotation de centre O d’angle π.",
  "Solution : z_A’ = 2 + i − 1 + 3i = 1 + 4i ; par la rotation : z’’ = −z_A’ = −1 − 4i."]},
]

BOARDS["Chapitre 12 : Isométries, déplacements et similitudes"] = [
 {"h": "Situation de départ", "lines": ["Une photocopie agrandie et tournée d’une figure conserve sa forme. Quelle transformation transforme la figure en son image ?"]},
 {"h": "I. Isométries", "lines": [
  "Une isométrie conserve les distances : M’N’ = MN.",
  "Elle conserve l’alignement, le parallélisme, l’orthogonalité, les milieux, les barycentres, les angles géométriques et les aires.",
  "Déplacements (conservent les angles orientés) : translations et rotations.",
  "Antidéplacements (changent les angles orientés en leurs opposés) : réflexions et symétries glissées.",
  "Une isométrie ayant trois points fixes non alignés est l’identité ; deux points fixes A et B : identité ou réflexion d’axe (AB)."]},
 {"h": "II. Similitudes directes", "lines": [
  "Similitude directe de rapport k > 0 : M’N’ = k MN et elle conserve les angles orientés.",
  "Écriture complexe : z’ = az + b avec a ≠ 0 ; rapport k = |a| ; angle θ = arg a.",
  "Si a = 1 : translation. Si a ≠ 1 : un seul point fixe, le centre Ω d’affixe ω = b/(1 − a) ; z’ − ω = a(z − ω).",
  "Forme réduite : s = h(Ω, k) ∘ r(Ω, θ) = r(Ω, θ) ∘ h(Ω, k).",
  "Pour A ≠ B et A’ ≠ B’ il existe une unique similitude directe qui transforme A en A’ et B en B’."]},
 {"h": "III. Propriétés", "lines": [
  "Elle multiplie les longueurs par k et les aires par k².",
  "Elle conserve les angles orientés, l’alignement, le parallélisme, l’orthogonalité et le contact.",
  "Image d’un cercle de centre O, de rayon R : cercle de centre s(O), de rayon kR.",
  "La composée de deux similitudes directes (k, θ) et (k’, θ’) est une similitude directe de rapport kk’ et d’angle θ + θ’."]},
 {"h": "À retenir", "lines": [
  "Isométrie : conserve les distances ; déplacement : translation ou rotation.",
  "Similitude directe : z’ = az + b ; k = |a| ; θ = arg a ; ω = b/(1 − a)."]},
 {"h": "Application 1", "lines": [
  "Déterminer les éléments caractéristiques de s : z’ = (1 + i)z + 2.",
  "Solution : k = |1 + i| = √2 ; θ = π/4 ; ω = 2/(1 − 1 − i) = 2/(−i) = 2i : centre Ω(2i)."]},
 {"h": "Application 2", "lines": [
  "Écriture complexe de la similitude de centre O, de rapport 2 et d’angle π/3.",
  "Solution : z’ = 2e^(iπ/3) z = (1 + i√3) z."]},
 {"h": "Application 3", "lines": [
  "Déterminer la similitude directe qui transforme A(0) en A’(1) et B(1) en B’(1 + 2i).",
  "Solution : z’ = az + b ; b = 1 ; a + 1 = 1 + 2i ⇒ a = 2i : z’ = 2iz + 1 (rapport 2, angle π/2, centre ω = 1/(1 − 2i) = (1 + 2i)/5)."]},
]

BOARDS["Chapitre 13 : Courbes paramétrées"] = [
 {"h": "Situation de départ", "lines": ["Le mouvement d’une valve de roue de vélo décrit une courbe en arches : la cycloïde. On la décrit en donnant x et y en fonction du temps."]},
 {"h": "I. Notion de courbe paramétrée", "lines": [
  "Courbe paramétrée : ensemble des points M(t) de coordonnées x = f(t), y = g(t), t ∈ I.",
  "Exemples : cercle x = R cos t, y = R sin t ; ellipse x = a cos t, y = b sin t."]},
 {"h": "II. Tangente", "lines": [
  "Si (f’(t₀) ; g’(t₀)) ≠ (0 ; 0), ce vecteur dirige la tangente en M(t₀).",
  "f’(t₀) = 0 et g’(t₀) ≠ 0 : tangente parallèle à (Oy) ; g’(t₀) = 0 et f’(t₀) ≠ 0 : tangente parallèle à (Ox).",
  "Pente de la tangente : g’(t₀)/f’(t₀)."]},
 {"h": "III. Interprétation cinématique", "lines": [
  "Si t est le temps : vecteur vitesse V⃗(t) = (f’(t) ; g’(t)), tangent à la trajectoire ; vecteur accélération a⃗(t) = (f’’(t) ; g’’(t))."]},
 {"h": "IV. Construction", "lines": [
  "Réduire l’intervalle d’étude (périodicité, parités de f et g ⇒ symétries).",
  "Étudier les variations de f et de g et les réunir dans un même tableau.",
  "Placer les points remarquables et leurs tangentes, étudier les branches infinies, puis tracer et compléter par symétrie.",
  "Si f(−t) = f(t) et g(−t) = −g(t) : symétrie par rapport à (Ox) ; f(−t) = −f(t) et g(−t) = g(t) : symétrie par rapport à (Oy)."]},
 {"h": "À retenir", "lines": [
  "M(t) : x = f(t), y = g(t) ; vecteur tangent (f’(t) ; g’(t)).",
  "Étude conjointe des variations de f et g."]},
 {"h": "Application 1", "lines": [
  "Reconnaître la courbe x = 2 cos t, y = 2 sin t, t ∈ [0 ; 2π].",
  "Solution : x² + y² = 4 : cercle de centre O, de rayon 2."]},
 {"h": "Application 2", "lines": [
  "Courbe x = t², y = t³. Donner la tangente au point t = 1 et une équation cartésienne.",
  "Solution : M(1 ; 1), vecteur (2t ; 3t²) = (2 ; 3) : pente 3/2, tangente y = (3/2)x − 1/2. Pour t ≥ 0, t = √x ⇒ y = x^(3/2) ; pour tout t : y² = x³."]},
 {"h": "Application 3", "lines": [
  "Pour x = cos t, y = sin 2t, réduire l’intervalle d’étude.",
  "Solution : période 2π ; x(−t) = x(t) et y(−t) = −y(t) : symétrie par rapport à (Ox), on étudie sur [0 ; π] ; x(π − t) = −x(t) et y(π − t) = −y(t) : symétrie par rapport à O, on étudie sur [0 ; π/2]."]},
]

BOARDS["Chapitre 14 : Les coniques"] = [
 {"h": "Situation de départ", "lines": ["Les planètes tournent sur des ellipses, les paraboles d’antennes concentrent les signaux en un foyer. Ces courbes sont les coniques."]},
 {"h": "I. Définition par foyer et directrice", "lines": [
  "Soit F un point, D une droite (F ∉ D) et e > 0. La conique de foyer F, de directrice D et d’excentricité e est l’ensemble des points M tels que MF = e × d(M, D).",
  "e = 1 : parabole ; e < 1 : ellipse ; e > 1 : hyperbole.",
  "L’axe focal est la perpendiculaire à D passant par F ; c’est un axe de symétrie."]},
 {"h": "II. Parabole", "lines": [
  "Équation réduite : y² = 2px (p > 0) ; foyer F(p/2 ; 0) ; directrice x = −p/2 ; sommet O.",
  "Tangente en M₀(x₀ ; y₀) : y₀y = p(x + x₀)."]},
 {"h": "III. Ellipse", "lines": [
  "Équation réduite : x²/a² + y²/b² = 1 (a > b > 0) ; c² = a² − b² ; foyers F(c ; 0) et F’(−c ; 0).",
  "Excentricité e = c/a < 1 ; directrices x = ±a²/c ; sommets (±a ; 0) et (0 ; ±b).",
  "Définition bifocale : MF + MF’ = 2a.",
  "Paramétrage : x = a cos t, y = b sin t."],
  "fig": {"page": 171, "rect": [0.09, 0.455, 0.475, 0.625], "caption": "Ellipse : sommets, foyers et axes"}},
 {"h": "IV. Hyperbole", "lines": [
  "Équation réduite : x²/a² − y²/b² = 1 ; c² = a² + b² ; foyers (±c ; 0) ; e = c/a > 1.",
  "Asymptotes : y = ±(b/a)x ; définition bifocale : |MF − MF’| = 2a.",
  "Hyperbole équilatère (a = b) : asymptotes perpendiculaires."],
  "fig": {"page": 172, "rect": [0.08, 0.265, 0.92, 0.405], "caption": "Hyperboles et leurs asymptotes"}},
 {"h": "À retenir", "lines": [
  "MF = e·d(M, D) : parabole e = 1, ellipse e < 1, hyperbole e > 1.",
  "Ellipse c² = a² − b² ; hyperbole c² = a² + b² ; e = c/a."]},
 {"h": "Application 1", "lines": [
  "Déterminer foyer et directrice de la parabole y² = 8x.",
  "Solution : 2p = 8 ⇒ p = 4 ; foyer F(2 ; 0) ; directrice x = −2."]},
 {"h": "Application 2", "lines": [
  "Éléments de l’ellipse x²/25 + y²/9 = 1.",
  "Solution : a = 5, b = 3, c = √(25 − 9) = 4 ; foyers (±4 ; 0) ; e = 4/5 ; directrices x = ±25/4."]},
 {"h": "Application 3", "lines": [
  "Éléments de l’hyperbole x²/16 − y²/9 = 1.",
  "Solution : a = 4, b = 3, c = 5 ; foyers (±5 ; 0) ; e = 5/4 ; asymptotes y = ±(3/4)x."]},
]

BOARDS["Chapitre 15 : Dénombrement, probabilités et loi binomiale"] = [
 {"h": "Situation de départ", "lines": ["On tire au hasard 3 élèves dans une classe de 30 pour former un comité. Combien de comités possibles ? Quelle est la chance qu’un élève donné en fasse partie ?"]},
 {"h": "I. Dénombrement", "lines": [
  "Cardinal d’un produit cartésien : card(A × B) = card A × card B.",
  "p-listes d’un ensemble à n éléments : nᵖ.",
  "Arrangements (p éléments distincts ordonnés) : Aₙᵖ = n!/(n − p)! ; permutations : n!.",
  "Combinaisons (parties à p éléments) : Cₙᵖ = n!/(p!(n − p)!).",
  "Cₙᵖ = Cₙⁿ⁻ᵖ ; Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ (triangle de Pascal).",
  "Binôme de Newton : (a + b)ⁿ = Σₖ Cₙᵏ aᵏ bⁿ⁻ᵏ."]},
 {"h": "II. Probabilités", "lines": [
  "Univers Ω, événements, événement contraire Ā : P(Ā) = 1 − P(A).",
  "P(A ∪ B) = P(A) + P(B) − P(A ∩ B).",
  "Équiprobabilité : P(A) = card A / card Ω."]},
 {"h": "III. Probabilité conditionnelle et indépendance", "lines": [
  "P_B(A) = P(A ∩ B)/P(B) (P(B) ≠ 0) ; P(A ∩ B) = P(B) × P_B(A).",
  "Formule des probabilités totales : si B₁, …, Bₙ forment une partition : P(A) = Σ P(Bᵢ) P_{Bᵢ}(A) (arbre pondéré).",
  "A et B indépendants ⇔ P(A ∩ B) = P(A) × P(B)."]},
 {"h": "IV. Variable aléatoire et loi binomiale", "lines": [
  "Loi d’une variable X : les valeurs xᵢ et les probabilités pᵢ ; E(X) = Σ xᵢpᵢ ; V(X) = Σ pᵢ(xᵢ − E)² ; σ = √V.",
  "Épreuve de Bernoulli : succès (probabilité p) ou échec.",
  "n épreuves identiques et indépendantes : X = nombre de succès suit B(n ; p) : P(X = k) = Cₙᵏ pᵏ (1 − p)ⁿ⁻ᵏ.",
  "E(X) = np ; V(X) = np(1 − p)."]},
 {"h": "À retenir", "lines": [
  "Cₙᵖ = n!/(p!(n − p)!) ; Aₙᵖ = n!/(n − p)!.",
  "P_B(A) = P(A ∩ B)/P(B).",
  "Binomiale : P(X = k) = Cₙᵏ pᵏ(1 − p)ⁿ⁻ᵏ ; E = np."]},
 {"h": "Application 1", "lines": [
  "Combien de comités de 3 élèves dans une classe de 30 ? Probabilité qu’un élève donné en fasse partie ?",
  "Solution : C₃₀³ = 4 060 ; comités le contenant : C₂₉² = 406 ; P = 406/4 060 = 1/10."]},
 {"h": "Application 2", "lines": [
  "Une urne contient 4 boules rouges et 6 noires. On tire successivement sans remise deux boules. Probabilité d’avoir deux rouges ?",
  "Solution : P = (4/10) × (3/9) = 12/90 = 2/15."]},
 {"h": "Application 3", "lines": [
  "On lance 5 fois un dé équilibré. X = nombre de 6 obtenus. Calculer P(X = 2) et E(X).",
  "Solution : X suit B(5 ; 1/6) ; P(X = 2) = C₅² (1/6)²(5/6)³ = 10 × 125/7 776 ≈ 0,161 ; E(X) = 5/6."]},
]

BOARDS["Chapitre 15 : Lois continues, fluctuation et estimation"] = [
 {"h": "Situation de départ", "lines": ["La durée de vie d’une ampoule peut prendre n’importe quelle valeur positive. Comment calculer la probabilité qu’elle dure plus de 1 000 heures ?"]},
 {"h": "I. Loi à densité", "lines": [
  "X continue sur I a pour densité f (f ≥ 0, ∫_I f = 1) si P(a ≤ X ≤ b) = ∫ₐᵇ f(t) dt.",
  "P(X = a) = 0 ; les inégalités larges ou strictes donnent la même probabilité.",
  "Espérance : E(X) = ∫_I t f(t) dt."]},
 {"h": "II. Loi uniforme sur [a ; b]", "lines": [
  "Densité f(t) = 1/(b − a) sur [a ; b].",
  "P(c ≤ X ≤ d) = (d − c)/(b − a) ; E(X) = (a + b)/2."]},
 {"h": "III. Loi exponentielle de paramètre λ > 0", "lines": [
  "Densité f(t) = λe^(−λt) sur [0 ; +∞[.",
  "P(X ≤ t) = 1 − e^(−λt) ; P(X > t) = e^(−λt) ; E(X) = 1/λ.",
  "Absence de mémoire : P_{X>t}(X > t + h) = P(X > h)."]},
 {"h": "IV. Loi normale", "lines": [
  "Loi normale centrée réduite N(0 ; 1) : densité (1/√(2π)) e^(−t²/2), courbe en cloche symétrique ; P(−1,96 ≤ Z ≤ 1,96) ≈ 0,95.",
  "X suit N(μ ; σ²) ⇔ Z = (X − μ)/σ suit N(0 ; 1).",
  "P(μ − σ ≤ X ≤ μ + σ) ≈ 0,68 ; P(μ − 2σ ≤ X ≤ μ + 2σ) ≈ 0,95."]},
 {"h": "V. Fluctuation et estimation", "lines": [
  "Intervalle de fluctuation au seuil 95 % d’une fréquence (n ≥ 30, np ≥ 5, n(1 − p) ≥ 5) : [p − 1,96√(p(1 − p)/n) ; p + 1,96√(p(1 − p)/n)].",
  "Prise de décision : si la fréquence observée f est hors de cet intervalle, on rejette l’hypothèse sur p (risque 5 %).",
  "Intervalle de confiance au niveau 95 % : [f − 1/√n ; f + 1/√n]."]},
 {"h": "À retenir", "lines": [
  "P(a ≤ X ≤ b) = ∫ₐᵇ f.",
  "Exponentielle : P(X > t) = e^(−λt), E = 1/λ.",
  "Confiance : [f − 1/√n ; f + 1/√n]."]},
 {"h": "Application 1", "lines": [
  "La durée de vie X (heures) d’une ampoule suit une loi exponentielle d’espérance 2 000 h. Calculer P(X > 1 000).",
  "Solution : λ = 1/2 000 ; P(X > 1 000) = e^(−0,5) ≈ 0,61."]},
 {"h": "Application 2", "lines": [
  "X suit la loi uniforme sur [0 ; 10]. Calculer P(2 ≤ X ≤ 5) et E(X).",
  "Solution : P = 3/10 = 0,3 ; E(X) = 5."]},
 {"h": "Application 3", "lines": [
  "Sur 400 personnes interrogées, 220 préfèrent un produit. Donner un intervalle de confiance à 95 % de la proportion p.",
  "Solution : f = 0,55 ; 1/√400 = 0,05 ⇒ p ∈ [0,50 ; 0,60]."]},
]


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


_fig('Chapitre 1 : Systèmes linéaires et méthode de Gauss', 'II. Opérations élémentaires', 7, [0.07, 0.79, 0.785, 0.88], 'Opérations élémentaires sur les lignes et leur codage')
_fig('Chapitre 2 : Divisibilité, division euclidienne, nombres premiers, PGCD', 'III. Nombres premiers', 27, [0.07, 0.265, 0.52, 0.53], 'Crible d’Ératosthène : nombres premiers inférieurs à 100')
_fig('Chapitre 2 : Divisibilité, division euclidienne, nombres premiers, PGCD', 'IV. PGCD', 28, [0.33, 0.425, 0.83, 0.478], 'Algorithme d’Euclide : PGCD(324 ; 385) = 1')
_fig('Chapitre 3 : Nombres complexes — forme algébrique, module, argument, équations', 'II. Représentation géométrique', 37, [0.727, 0.495, 0.939, 0.65], 'Point image M(z), module |z| et argument')
_fig('Chapitre 3 : Nombres complexes — forme algébrique, module, argument, équations', 'III. Conjugué', 37, [0.676, 0.646, 0.928, 0.824], 'Points images de z et de z̄ : symétriques par rapport à l’axe des abscisses')
_fig('Chapitre 3 : Nombres complexes — forme algébrique, module, argument, équations', 'IV. Module et argument', 38, [0.575, 0.626, 0.905, 0.833], 'Forme trigonométrique : z = r(cos θ + i sin θ)')
_fig('Chapitre 4 : Nombres complexes — forme exponentielle, géométrie, racines n-ièmes', 'II. Interprétation géométrique', 46, [0.662, 0.31, 0.922, 0.487], 'arg((c − a)/(b − a)) = (AB→ ; AC→)')
_fig('Chapitre 4 : Nombres complexes — forme exponentielle, géométrie, racines n-ièmes', 'II. Interprétation géométrique', 47, [0.648, 0.71, 0.89, 0.866], 'Ensemble des points M tels que (MA→ ; MB→) = π/2 [π] : cercle de diamètre [AB]')
_fig('Chapitre 4 : Nombres complexes — forme exponentielle, géométrie, racines n-ièmes', 'III. Écritures complexes', 48, [0.573, 0.065, 0.928, 0.247], 'Translation de vecteur w→ : z′ = z + a')
_fig('Chapitre 4 : Nombres complexes — forme exponentielle, géométrie, racines n-ièmes', 'III. Écritures complexes', 48, [0.584, 0.255, 0.939, 0.481], 'Rotation de centre O et d’angle α : z′ = e^(iα) z')
_fig('Chapitre 4 : Nombres complexes — forme exponentielle, géométrie, racines n-ièmes', 'IV. Racines n-ièmes', 48, [0.71, 0.788, 0.939, 0.947], 'Racines cubiques de l’unité : 1, j, j²')
_fig('Chapitre 4 : Nombres complexes — forme exponentielle, géométrie, racines n-ièmes', 'IV. Racines n-ièmes', 49, [0.65, 0.419, 0.935, 0.616], 'Racines n-ièmes de l’unité : sommets d’un polygone régulier')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'I. Domaine, parité', 63, [0.09, 0.407, 0.486, 0.58], 'Fonction paire : courbe symétrique par rapport à (Oy)')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'I. Domaine, parité', 63, [0.516, 0.407, 0.872, 0.601], 'Fonction impaire : courbe symétrique par rapport à O')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'I. Domaine, parité', 63, [0.51, 0.711, 0.898, 0.82], 'Fonction périodique de période T')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'II. Éléments de symétrie', 64, [0.682, 0.058, 0.909, 0.164], 'Axe de symétrie x = a')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'II. Éléments de symétrie', 64, [0.583, 0.476, 0.846, 0.602], 'Centre de symétrie Ω(a ; b)')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'IV. Asymptotes', 66, [0.602, 0.091, 0.916, 0.25], 'Asymptote verticale x = x₀')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'IV. Asymptotes', 66, [0.526, 0.266, 0.909, 0.396], 'Asymptote horizontale y = y₀')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'IV. Asymptotes', 66, [0.583, 0.415, 0.915, 0.579], 'Asymptote oblique y = ax + b')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'IV. Asymptotes', 66, [0.591, 0.602, 0.819, 0.749], 'Branche parabolique de direction (Oy)')
_fig('Chapitre 5 : Généralités sur les fonctions — parité, symétries, limites, asymptotes', 'IV. Asymptotes', 66, [0.59, 0.757, 0.91, 0.897], 'Branche parabolique de direction (Ox)')
_fig('Chapitre 5 : Continuité, dérivabilité, point d’inflexion, bijection réciproque', 'V. Bijection', 70, [0.665, 0.52, 0.885, 0.625], 'Courbes de f et f⁻¹ symétriques par rapport à y = x')
_fig('Chapitre 6 : Fonctions logarithme népérien et exponentielle', 'I. Logarithme', 79, [0.425, 0.657, 0.65, 0.761], 'Courbe de la fonction ln')
_fig('Chapitre 6 : Fonctions logarithme népérien et exponentielle', 'III. Puissances', 81, [0.34, 0.43, 0.67, 0.6], 'Fonctions x ↦ aˣ : a > 1 et 0 < a < 1')
_fig('Chapitre 7 : Primitives et intégrale', 'III. Intégrale', 89, [0.556, 0.299, 0.871, 0.603], 'Aire sous la courbe : ∫ₐᵇ f(t) dt')
_fig('Chapitre 7 : Primitives et intégrale', 'IV. Propriétés', 90, [0.452, 0.5, 0.909, 0.86], 'Intégrales des fonctions paires, impaires et périodiques')
_fig('Chapitre 7 : Techniques d’intégration, aires et volumes', 'III. Calcul d’aires', 92, [0.649, 0.607, 0.907, 0.793], 'Aire entre deux courbes : f(x) = x² − 2x + 2 et g(x) = −x² + 6')
_fig('Chapitre 8 : Équations différentielles', 'IV. Équation ay’’', 110, [0.504, 0.681, 0.892, 0.822], 'Oscillateur mécanique amorti (ressort)')
_fig('Chapitre 9 : Angles orientés, cocyclicité, barycentre, déterminant', 'I. Angles orientés', 117, [0.685, 0.211, 0.908, 0.303], 'Angle orienté de deux droites (d₁ ; d₂)')
_fig('Chapitre 9 : Angles orientés, cocyclicité, barycentre, déterminant', 'II. Angle inscrit', 116, [0.584, 0.663, 0.911, 0.873], 'Théorème de l’angle inscrit et de la tangente')
_fig('Chapitre 9 : Angles orientés, cocyclicité, barycentre, déterminant', 'IV. Déterminant', 119, [0.585, 0.606, 0.78, 0.721], 'Aire d’un triangle : S = (1/2)|det(AB→ ; AC→)|')
_fig('Chapitre 10 : Produit scalaire, géométrie de l’espace, produit vectoriel', 'I. Produit scalaire', 124, [0.503, 0.353, 0.869, 0.509], 'Produit scalaire et projection orthogonale')
_fig('Chapitre 10 : Produit scalaire, géométrie de l’espace, produit vectoriel', 'II. Droites et plans', 127, [0.09, 0.355, 0.93, 0.65], 'Positions relatives de deux droites de l’espace')
_fig('Chapitre 10 : Produit scalaire, géométrie de l’espace, produit vectoriel', 'II. Droites et plans', 127, [0.09, 0.665, 0.93, 0.875], 'Positions relatives de deux plans de l’espace')
_fig('Chapitre 10 : Produit scalaire, géométrie de l’espace, produit vectoriel', 'II. Droites et plans', 128, [0.09, 0.065, 0.93, 0.31], 'Positions relatives d’une droite et d’un plan')
_fig('Chapitre 10 : Produit scalaire, géométrie de l’espace, produit vectoriel', 'II. Droites et plans', 128, [0.09, 0.315, 0.93, 0.535], 'Positions relatives d’une sphère et d’un plan')
_fig('Chapitre 10 : Produit scalaire, géométrie de l’espace, produit vectoriel', 'III. Produit vectoriel', 128, [0.224, 0.605, 0.44, 0.764], 'Orientation de l’espace : repère direct')
_fig('Chapitre 10 : Produit scalaire, géométrie de l’espace, produit vectoriel', 'III. Produit vectoriel', 130, [0.549, 0.073, 0.718, 0.189], 'Aire d’un triangle : (1/2)‖AB→ ∧ AC→‖')
_fig('Chapitre 11 : Transformations du plan — translations, homothéties, réflexions, rotations', 'III. Homothétie', 137, [0.089, 0.756, 0.29, 0.876], 'Homothéties transformant un trapèze')
_fig('Chapitre 11 : Transformations du plan — translations, homothéties, réflexions, rotations', 'III. Homothétie', 139, [0.219, 0.663, 0.782, 0.776], 'Homothéties transformant un cercle en un autre')
_fig('Chapitre 11 : Transformations du plan — translations, homothéties, réflexions, rotations', 'IV. Réflexion', 138, [0.1, 0.251, 0.327, 0.353], 'Réflexions d’un losange ABCD')
_fig('Chapitre 11 : Transformations du plan — translations, homothéties, réflexions, rotations', 'V. Rotation', 139, [0.098, 0.117, 0.375, 0.248], 'Rotation : triangle isocèle rectangle')
_fig('Chapitre 11 : Transformations du plan — translations, homothéties, réflexions, rotations', 'V. Rotation', 139, [0.11, 0.312, 0.312, 0.459], 'Rotations : triangle équilatéral de centre O')
_fig('Chapitre 12 : Isométries, déplacements et similitudes', 'I. Isométries', 147, [0.5, 0.64, 0.97, 0.855], 'Symétrie glissante d’axe Δ et de vecteur u→')
_fig('Chapitre 12 : Isométries, déplacements et similitudes', 'II. Similitudes', 150, [0.54, 0.69, 0.68, 0.9], 'Similitudes : triangle isocèle rectangle et triangle équilatéral')
_fig('Chapitre 13 : Courbes paramétrées', 'I. Notion', 161, [0.12, 0.345, 0.88, 0.71], 'Tableau de variation conjoint de x = cos t et y = sin 2t')
_fig('Chapitre 13 : Courbes paramétrées', 'IV. Construction', 162, [0.56, 0.093, 0.91, 0.256], 'Construction de la courbe sur [0 ; π/2]')
_fig('Chapitre 13 : Courbes paramétrées', 'IV. Construction', 162, [0.56, 0.346, 0.909, 0.594], 'Courbe complète : courbe de Lissajous')
_fig('Chapitre 14 : Les coniques', 'I. Définition', 169, [0.62, 0.592, 0.885, 0.871], 'Sommets d’une conique selon sa nature')
_fig('Chapitre 14 : Les coniques', 'II. Parabole', 170, [0.62, 0.051, 0.874, 0.371], 'Construction point par point d’une parabole')
_fig('Chapitre 14 : Les coniques', 'II. Parabole', 170, [0.05, 0.485, 0.89, 0.865], 'Parabole y² = 2px et x² = 2py selon le signe de p')
_fig('Chapitre 14 : Les coniques', 'III. Ellipse', 172, [0.625, 0.653, 0.873, 0.773], 'Ellipse de foyers F et F′ : MF + MF′ = 2a')
_fig('Chapitre 14 : Les coniques', 'III. Ellipse', 173, [0.544, 0.128, 0.853, 0.285], 'Construction de l’ellipse à l’aide du cercle directeur')
_fig('Chapitre 14 : Les coniques', 'IV. Hyperbole', 173, [0.456, 0.608, 0.898, 0.821], 'Construction de l’hyperbole à l’aide du cercle directeur')
_fig('Chapitre 15 : Dénombrement, probabilités et loi binomiale', 'IV. Variable aléatoire', 185, [0.721, 0.109, 0.897, 0.241], 'Variable aléatoire X : nombre de « pile »')
_fig('Chapitre 15 : Dénombrement, probabilités et loi binomiale', 'IV. Variable aléatoire', 186, [0.1, 0.272, 0.442, 0.426], 'Représentation graphique de la fonction de répartition F')


# ── أسطر ناقصة مقارنة بخلاصة الكتاب (مراجعة مختص الرياضيات) ──
def _addl2(t, h, lines):
    s = next(s for s in BOARDS[t] if s["h"].startswith(h) and s.get("lines"))
    s["lines"] = s["lines"] + lines


_addl2('Chapitre 6 : Fonctions logarithme népérien et exponentielle', "III. Puissances", ["(aˣ)’ = (ln a) aˣ ; aᵇ = e^(b ln a) (a > 0)."])
_addl2('Chapitre 7 : Primitives et intégrale', "III. Intégrale", ["Si u et v sont dérivables : F(x) = ∫_u(x)^v(x) f(t) dt a pour dérivée F’(x) = v’(x) f(v(x)) − u’(x) f(u(x))."])
_addl2('Chapitre 8 : Équations différentielles', "IV. Équation", ["Il existe une unique solution vérifiant y(x₀) = y₀ et y’(x₀) = y’₀."])
_addl2('Chapitre 15 : Dénombrement, probabilités et loi binomiale', "IV. Variable", ["Fonction de répartition : F(x) = P(X ≤ x) ; formule de König : V(X) = E(X²) − E(X)²."])
_addl2("Chapitre 11 : Transformations du plan — translations, homothéties, réflexions, rotations", "V. Rotation", ["Composée de deux rotations d’angles θ₁ et θ₂ : rotation d’angle θ₁ + θ₂, ou translation si θ₁ + θ₂ = 0 [2π] ; (t_u⃗)⁻¹ = t_(−u⃗)."])
