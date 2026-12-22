# سبورة كاملة لكل درس من كتاب الفيزياء والكيمياء 6A
BOARDS = {}

def B(t, sit, sections, retenir, apps):
    L = [{"h": "Situation de départ", "lines": [sit]}]
    for h, lines in sections: L.append({"h": h, "lines": lines})
    L.append({"h": "À retenir", "lines": retenir})
    for i, (q, a) in enumerate(apps, 1): L.append({"h": f"Application {i}", "lines": [q, "Solution : " + a]})
    BOARDS[t] = L

B("Physique – Chapitre 1 : Travail d’une force",
 "Un homme pousse une brouette sur 20 m ; un autre tient un sac immobile à bout de bras. Lequel fournit un travail au sens physique ?",
 [("I. Définition", [
   "Une force travaille si son point d’application se déplace.",
   "Force constante, déplacement rectiligne AB : W = F × AB × cos α (α : angle entre la force et le déplacement).",
   "Unité : le joule (J)."]),
  ("II. Nature du travail", [
   "0 ≤ α < 90° : W > 0 : travail moteur.",
   "α = 90° : W = 0 : travail nul.",
   "90° < α ≤ 180° : W < 0 : travail résistant."]),
  ("III. Cas particuliers", [
   "Poids : W(P) = m g (z_A − z_B) : ne dépend que de la différence d’altitude.",
   "Force de frottement opposée au mouvement : W(f) = −f × AB."])],
 ["W = F · AB · cos α.",
  "Moteur, nul, résistant.",
  "W(P) = m g (z_A − z_B)."],
 [("Une force de 200 N tire un chariot sur 15 m avec α = 30°. Calculer W.", "W = 200 × 15 × cos 30° ≈ 2 598 J (moteur)."),
  ("Un seau de 10 kg est monté de 6 m. Travail du poids (g = 10 N/kg) ?", "W = 10 × 10 × (0 − 6) = −600 J (résistant)."),
  ("Pourquoi l’homme qui tient un sac immobile ne fournit-il aucun travail ?", "le point d’application ne se déplace pas.")])

B("Physique – Chapitre 1 : Puissance d’une force",
 "Deux grues montent la même charge à la même hauteur, l’une en 10 s, l’autre en 20 s. Laquelle est la plus puissante ?",
 [("I. Puissance moyenne", [
   "P = W/Δt ; unité : le watt (W) ; 1 W = 1 J/s ; 1 kW = 1 000 W.",
   "Plus le travail est fait rapidement, plus la puissance est grande."]),
  ("II. Puissance instantanée", [
   "P = F × v × cos α (v : vitesse)."]),
  ("III. Énergie électrique consommée", [
   "W = P × Δt ; le kilowattheure : 1 kWh = 3,6 × 10⁶ J."])],
 ["P = W/Δt (watt).",
  "P = F v cos α.",
  "1 kWh = 3,6 × 10⁶ J."],
 [("Une grue monte 500 kg de 12 m en 20 s. Puissance (g = 10) ?", "W = 500 × 10 × 12 = 60 000 J ; P = 3 000 W."),
  ("Une voiture roule à 20 m/s avec une force motrice de 1 500 N. Puissance ?", "P = 1 500 × 20 = 30 000 W = 30 kW."),
  ("Un fer de 1 000 W fonctionne 2 h. Énergie consommée ?", "2 kWh = 7,2 × 10⁶ J.")])

B("Physique – Chapitre 2 : Radioactivité — noyau et lois de conservation",
 "Le carbone 14 se transforme spontanément en azote 14. Que se passe-t-il dans le noyau ?",
 [("I. Le noyau", [
   "Noyau ᴬ_Z X : Z protons, N = A − Z neutrons.",
   "Isotopes : même Z, A différent (¹²C, ¹⁴C).",
   "Certains noyaux instables se désintègrent spontanément : radioactivité."]),
  ("II. Lois de conservation (Soddy)", [
   "Au cours d’une désintégration, il y a conservation du nombre de masse A et du nombre de charge Z.",
   "Conservation de l’énergie : E = m c² ; la perte de masse se transforme en énergie."])],
 ["ᴬ_Z X : Z protons, A − Z neutrons.",
  "Conservation de A et de Z.",
  "E = m c²."],
 [("Composition du noyau ¹⁴₆C.", "6 protons et 8 neutrons."),
  ("Compléter : ²³⁸₉₂U → ²³⁴₉₀Th + ᴬ_Z X.", "A = 4, Z = 2 : ⁴₂He."),
  ("Énergie correspondant à une perte de masse de 1 × 10⁻³⁰ kg (c = 3 × 10⁸ m/s).", "E = 10⁻³⁰ × 9 × 10¹⁶ = 9 × 10⁻¹⁴ J.")])

B("Physique – Chapitre 2 : Radioactivité — émissions α, β⁻, β⁺, γ et enjeux",
 "Pourquoi les médecins utilisent-ils des produits radioactifs alors qu’on dit la radioactivité dangereuse ?",
 [("I. Types d’émissions", [
   "α : émission d’un noyau d’hélium ⁴₂He : ᴬ_Z X → ᴬ⁻⁴_(Z−2) Y + ⁴₂He.",
   "β⁻ : émission d’un électron ⁰₋₁e : ᴬ_Z X → ᴬ_(Z+1) Y + ⁰₋₁e.",
   "β⁺ : émission d’un positon ⁰₁e : ᴬ_Z X → ᴬ_(Z−1) Y + ⁰₁e.",
   "γ : rayonnement électromagnétique émis lors de la désexcitation du noyau fils ; très pénétrant."]),
  ("II. Applications", [
   "Médecine : radiothérapie, scintigraphie, stérilisation.",
   "Énergie : centrales nucléaires.",
   "Datation au carbone 14."]),
  ("III. Risques et protection", [
   "Les rayonnements détruisent les cellules (brûlures, cancers).",
   "Protection : distance, durée d’exposition courte, écrans (papier pour α, aluminium pour β, plomb ou béton pour γ)."])],
 ["α : Z − 2, A − 4 ; β⁻ : Z + 1 ; β⁺ : Z − 1.",
  "γ : désexcitation, très pénétrant.",
  "Se protéger : distance, durée, écrans."],
 [("Écrire la désintégration β⁻ du ¹⁴₆C.", "¹⁴₆C → ¹⁴₇N + ⁰₋₁e."),
  ("Le ²²⁶₈₈Ra est émetteur α. Noyau fils ?", "²²²₈₆Rn."),
  ("Quel écran arrête les rayons γ ?", "une épaisse couche de plomb ou de béton.")])

B("Physique – Chapitre 3 : Sources et formes d’énergie",
 "L’énergie du soleil devient électricité dans un panneau, puis lumière dans une lampe. L’énergie disparaît-elle ?",
 [("I. Formes d’énergie", [
   "Chimique (carburants, aliments), thermique, rayonnante (lumière), mécanique (cinétique, potentielle), électrique, nucléaire."]),
  ("II. Sources d’énergie", [
   "Non renouvelables : pétrole, gaz, charbon, uranium (stocks limités).",
   "Renouvelables : soleil, vent, eau, biomasse, géothermie."]),
  ("III. Conservation et chaîne d’énergie", [
   "L’énergie ne se crée pas et ne disparaît pas : elle se transforme.",
   "Chaîne d’énergie : réservoir → convertisseur → récepteur ; une partie est perdue sous forme de chaleur.",
   "Rendement = énergie utile / énergie reçue (< 1)."])],
 ["L’énergie se conserve, elle se transforme.",
  "Renouvelables / non renouvelables.",
  "Rendement = utile / reçue."],
 [("Chaîne énergétique d’un panneau solaire alimentant une lampe.", "rayonnante → électrique → lumineuse + thermique."),
  ("Un moteur reçoit 2 000 J et fournit 1 500 J de travail. Rendement ?", "1 500/2 000 = 0,75 = 75 %."),
  ("Classer : vent, gaz, soleil, charbon.", "renouvelables : vent, soleil ; non renouvelables : gaz, charbon.")])

B("Physique – Chapitre 3 : Énergie et développement durable (Mauritanie et monde)",
 "La Mauritanie a du soleil, du vent et du gaz. Comment produire l’énergie dont elle a besoin sans détruire l’environnement ?",
 [("I. La situation mondiale", [
   "Les énergies fossiles dominent mais polluent (CO₂, réchauffement climatique).",
   "Les renouvelables progressent mais sont intermittentes (pas de soleil la nuit, vent variable)."]),
  ("II. Objectifs (horizon 2035)", [
   "Décarboner la production d’électricité, économiser l’énergie, partager l’accès à l’énergie."]),
  ("III. Atouts de la Mauritanie", [
   "Fort ensoleillement (centrales solaires), vent côtier (éoliennes de Nouakchott), fleuve Sénégal (Manantali), gaz offshore, projets d’hydrogène vert."]),
  ("IV. Gestes durables", [
   "Éteindre les appareils inutiles, lampes économiques, isolation, transports collectifs."])],
 ["Fossiles : polluants ; renouvelables : intermittentes.",
  "Mauritanie : soleil, vent, fleuve, gaz, hydrogène vert."],
 [("Citer deux inconvénients des énergies fossiles.", "émission de CO₂ (réchauffement) et épuisement des réserves."),
  ("Pourquoi faut-il stocker l’énergie solaire ?", "elle n’est disponible que le jour (intermittence)."),
  ("Une lampe de 60 W est remplacée par une de 12 W allumée 5 h/jour. Énergie économisée en 30 jours ?", "48 W × 150 h = 7,2 kWh.")])

B("Chimie – Chapitre 1 : Les alcanes",
 "Le gaz butane de la cuisine et l’essence sont des hydrocarbures. Comment nommer ces molécules ?",
 [("I. Définition", [
   "Hydrocarbures saturés : seulement des liaisons simples C–C et C–H.",
   "Formule brute : CₙH₂ₙ₊₂.",
   "Le carbone est tétravalent (4 liaisons) ; géométrie tétraédrique."]),
  ("II. Nomenclature", [
   "Méthane (C1), éthane (C2), propane (C3), butane (C4), pentane (C5), hexane (C6).",
   "Groupe alkyle CₙH₂ₙ₊₁– : méthyl, éthyl…",
   "Chaîne principale la plus longue ; numéroter pour donner les plus petits indices aux ramifications."]),
  ("III. Isomérie", [
   "Isomères : même formule brute, formules développées différentes (butane et 2-méthylpropane)."])],
 ["Alcane : CₙH₂ₙ₊₂, liaisons simples.",
  "Chaîne la plus longue + plus petits indices."],
 [("Formule brute de l’alcane à 5 atomes de carbone.", "C₅H₁₂ (pentane)."),
  ("Nommer CH₃–CH(CH₃)–CH₂–CH₃.", "2-méthylbutane."),
  ("Écrire les deux isomères de C₄H₁₀.", "butane CH₃–CH₂–CH₂–CH₃ et 2-méthylpropane CH₃–CH(CH₃)–CH₃.")])

B("Chimie – Chapitre 1 : Alcènes, alcynes et composés aromatiques",
 "L’éthylène fait mûrir les fruits et l’acétylène sert à souder. Quelle est leur particularité ?",
 [("I. Alcènes", [
   "Une double liaison C=C ; formule CₙH₂ₙ ; suffixe « ène » (éthène, propène, but-1-ène).",
   "Numéroter pour donner le plus petit indice à la double liaison."]),
  ("II. Alcynes", [
   "Une triple liaison C≡C ; formule CₙH₂ₙ₋₂ ; suffixe « yne » (éthyne = acétylène)."]),
  ("III. Composés aromatiques", [
   "Benzène C₆H₆ : cycle plan de 6 carbones, électrons délocalisés, liaisons égales.",
   "Aromatique : contient un noyau benzénique (toluène…).",
   "Le benzène est toxique (cancérigène : leucémie)."])],
 ["Alcène C=C : CₙH₂ₙ ; alcyne C≡C : CₙH₂ₙ₋₂.",
  "Benzène C₆H₆ : cycle plan, électrons délocalisés."],
 [("Nommer CH₂=CH–CH₂–CH₃ et CH₃–CH=CH–CH₃.", "but-1-ène ; but-2-ène."),
  ("Formule brute de l’alcyne à 3 carbones.", "C₃H₄ (propyne)."),
  ("Pourquoi faut-il éviter de respirer les vapeurs de benzène ?", "il est toxique et cancérigène.")])

B("Chimie – Chapitre 2 : Combustion et substitution",
 "Quand une bouteille de gaz brûle mal, la flamme devient jaune et noircit la marmite. Pourquoi ?",
 [("I. Combustion", [
   "Complète (dioxygène en excès) : CO₂ + H₂O ; flamme bleue.",
   "CₙH₂ₙ₊₂ + (3n + 1)/2 O₂ → n CO₂ + (n + 1) H₂O.",
   "Incomplète (manque de dioxygène) : carbone (suie), monoxyde de carbone CO (toxique) ; flamme jaune."]),
  ("II. Substitution", [
   "Un atome H d’un alcane est remplacé par un autre atome (Cl).",
   "Chloration du méthane (réaction photochimique, à la lumière) : CH₄ + Cl₂ → CH₃Cl + HCl, puis CH₂Cl₂, CHCl₃, CCl₄."])],
 ["Combustion complète : CO₂ + H₂O.",
  "Incomplète : C, CO (danger).",
  "Substitution : H remplacé par Cl."],
 [("Écrire la combustion complète du propane.", "C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O."),
  ("Pourquoi faut-il aérer une pièce où fonctionne un réchaud ?", "pour éviter la combustion incomplète qui produit du CO mortel."),
  ("Écrire la première étape de la chloration du méthane.", "CH₄ + Cl₂ → CH₃Cl + HCl.")])

B("Chimie – Chapitre 2 : Addition et polymérisation",
 "Les sacs plastiques et les tuyaux PVC sont fabriqués à partir de petites molécules. Comment ?",
 [("I. Addition", [
   "La liaison double (ou triple) s’ouvre et des atomes s’y fixent.",
   "Hydrogénation : CH₂=CH₂ + H₂ → CH₃–CH₃.",
   "Halogénation : CH₂=CH₂ + Br₂ → CH₂Br–CH₂Br (décoloration de l’eau de brome : test des alcènes).",
   "Avec HCl : CH₂=CH₂ + HCl → CH₃–CH₂Cl ; hydratation : + H₂O → éthanol."]),
  ("II. Polymérisation", [
   "n monomères identiques s’additionnent pour former une macromolécule (polymère).",
   "n CH₂=CH₂ → –(CH₂–CH₂)ₙ– : polyéthylène (PE, sacs).",
   "Chlorure de vinyle → PVC (tuyaux).",
   "Les plastiques se dégradent très lentement : pollution ; recycler."])],
 ["Addition : ouverture de la liaison multiple.",
  "Eau de brome décolorée : alcène.",
  "Polymérisation : n monomères → polymère."],
 [("Écrire l’hydrogénation du propène.", "CH₂=CH–CH₃ + H₂ → CH₃–CH₂–CH₃."),
  ("Comment distinguer l’éthane de l’éthène ?", "l’éthène décolore l’eau de brome, pas l’éthane."),
  ("Masse molaire d’un polyéthylène de degré n = 1 000 (M(C₂H₄) = 28 g/mol).", "28 000 g/mol.")])

B("Chimie – Chapitre 3 : Les alcools",
 "L’alcool à 90° de la pharmacie est de l’éthanol. Comment reconnaître un alcool et le transformer ?",
 [("I. Définition et nomenclature", [
   "Groupe hydroxyle –OH lié à un carbone tétragonal : R–OH.",
   "Formule brute : CₙH₂ₙ₊₂O ; M = 14n + 18.",
   "Nom : alcane correspondant + « ol » avec l’indice du carbone fonctionnel (propan-2-ol)."]),
  ("II. Classes", [
   "Primaire : le carbone fonctionnel est lié à 1 carbone au plus ; secondaire : 2 ; tertiaire : 3."]),
  ("III. Réactions", [
   "Combustion : CO₂ + H₂O.",
   "Oxydation ménagée : primaire → aldéhyde puis acide carboxylique ; secondaire → cétone ; tertiaire : pas d’oxydation.",
   "Déshydratation : alcène (ou éther).",
   "Obtention de l’éthanol : fermentation du glucose ou hydratation de l’éthylène."])],
 ["R–OH ; CₙH₂ₙ₊₂O ; M = 14n + 18.",
  "Primaire → aldéhyde → acide ; secondaire → cétone ; tertiaire : rien."],
 [("Un alcool a M = 60 g/mol. Formule brute ?", "14n + 18 = 60 ⇒ n = 3 : C₃H₈O."),
  ("Classe du propan-2-ol et produit de son oxydation ménagée.", "secondaire ; propanone (cétone)."),
  ("Écrire la combustion complète de l’éthanol.", "C₂H₆O + 3 O₂ → 2 CO₂ + 3 H₂O.")])

B("Chimie – Chapitre 4 : Les engrais",
 "Pourquoi un agriculteur ajoute-t-il des engrais à son champ, et pourquoi ne faut-il pas en abuser ?",
 [("I. Rôle des engrais", [
   "Apporter au sol les éléments nutritifs consommés par les plantes.",
   "Azote N : croissance des feuilles ; phosphore P : racines et floraison ; potassium K : fruits et résistance."]),
  ("II. Types", [
   "Organiques (fumier, compost) : action lente, améliorent le sol.",
   "Minéraux (urée, nitrates, phosphates, NPK) : action rapide.",
   "Formule NPK 15-15-15 : pourcentages de N, P₂O₅ et K₂O."]),
  ("III. Excès et environnement", [
   "Pollution des nappes (nitrates), eutrophisation des eaux (prolifération d’algues).",
   "Doser selon les besoins.",
   "Ressource mauritanienne : phosphate de Bofal."])],
 ["N : feuilles ; P : racines ; K : fruits.",
  "Organiques lents ; minéraux rapides.",
  "Excès : eutrophisation."],
 [("Un sac de 50 kg d’engrais NPK 15-10-20 : masse d’azote ?", "15 % de 50 kg = 7,5 kg."),
  ("Pourcentage d’azote dans l’urée CO(NH₂)₂ (M = 60 g/mol).", "28/60 ≈ 46,7 %."),
  ("Qu’est-ce que l’eutrophisation ?", "l’enrichissement excessif des eaux en nutriments qui provoque la prolifération d’algues et l’asphyxie du milieu.")])


# Rappel des figures du manuel, placées dans la section qui les explique.
def F(t, h, page, rect, caption):
    sec = next(s for s in BOARDS[t] if s["h"] == h)
    assert "fig" not in sec, (t, h)
    sec["fig"] = {"page": page, "rect": rect, "caption": caption}

_L = "Physique – Chapitre 1 : Travail d’une force"
F(_L, "I. Définition", 12, [0.09, 0.55, 0.90, 0.77], "Force constante F⃗ faisant l’angle α avec le déplacement AB⃗")
F(_L, "II. Nature du travail", 13, [0.10, 0.095, 0.90, 0.25], "Travail moteur (α < 90°), nul (α = 90°) ou résistant (α > 90°)")
F(_L, "III. Cas particuliers", 13, [0.64, 0.36, 0.90, 0.53], "Travail du poids entre A et B : il ne dépend que de z_A − z_B")
_L = "Physique – Chapitre 3 : Sources et formes d’énergie"
F(_L, "III. Conservation et chaîne d’énergie", 37, [0.11, 0.44, 0.88, 0.71], "Chaînes d’énergie d’une lampe solaire (charge le jour, décharge la nuit)")
_L = "Chimie – Chapitre 1 : Les alcanes"
F(_L, "III. Isomérie", 50, [0.09, 0.47, 0.90, 0.83], "Les deux isomères de C₄H₁₀ : butane et isobutane (2-méthylpropane)")
_L = "Chimie – Chapitre 1 : Alcènes, alcynes et composés aromatiques"
F(_L, "III. Composés aromatiques", 54, [0.21, 0.16, 0.80, 0.28], "Structure du benzène C₆H₆ et noyau benzénique")
_L = "Chimie – Chapitre 2 : Combustion et substitution"
F(_L, "II. Substitution", 63, [0.09, 0.80, 0.90, 0.94], "Chloration du méthane : rien dans l’obscurité, réaction à la lumière")
_L = "Chimie – Chapitre 2 : Addition et polymérisation"
F(_L, "I. Addition", 66, [0.18, 0.27, 0.76, 0.36], "L’éthylène décolore l’eau de brome (réaction d’addition)")
