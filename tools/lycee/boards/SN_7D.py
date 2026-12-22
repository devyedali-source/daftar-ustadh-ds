# سبورة كاملة لكل درس من كتاب علوم الطبيعة 7D
BOARDS = {}

def B(t, sit, sections, retenir, apps):
    L = [{"h": "Situation de départ", "lines": [sit]}]
    for h, lines in sections: L.append({"h": h, "lines": lines})
    L.append({"h": "À retenir", "lines": retenir})
    for i, (q, a) in enumerate(apps, 1): L.append({"h": f"Application {i}", "lines": [q, "Solution : " + a]})
    BOARDS[t] = L

B("Chapitre I : Appareil génital mâle et spermatogenèse",
 "Un homme produit des millions de spermatozoïdes chaque jour pendant toute sa vie adulte. Où et comment sont-ils fabriqués ?",
 [("I. Anatomie de l’appareil génital mâle", [
   "Gonades : deux testicules (4 à 5 cm) logés dans les bourses (température plus basse que le corps).",
   "Voies génitales : épididymes (canal pelotonné de 6 m, maturation des spermatozoïdes), canaux déférents, urètre (commun au sperme et à l’urine).",
   "Glandes annexes : vésicules séminales, prostate, glandes de Cowper : liquide séminal (fructose, ions, pH favorable).",
   "Pénis : deux corps caverneux et un corps spongieux (érection)."]),
  ("II. Structure du testicule", [
   "Tubes séminifères (lieu de la spermatogenèse) entourés de tissu conjonctif.",
   "Entre les tubes : cellules de Leydig (sécrètent la testostérone) et capillaires.",
   "Dans la paroi des tubes : cellules de Sertoli (nourrissent et protègent les cellules germinales)."]),
  ("III. La spermatogenèse", [
   "Se déroule de la périphérie vers la lumière du tube, de la puberté à la fin de la vie ; dure environ 74 jours.",
   "Multiplication : spermatogonies (2n) par mitoses.",
   "Accroissement : spermatocytes I (2n).",
   "Maturation (méiose) : spermatocytes I → spermatocytes II (n) → spermatides (n).",
   "Différenciation (spermiogenèse) : spermatide → spermatozoïde (tête avec noyau et acrosome, pièce intermédiaire riche en mitochondries, flagelle).",
   "Un spermatocyte I donne 4 spermatozoïdes."])],
 ["Testicule : tubes séminifères (spermatozoïdes) + cellules de Leydig (testostérone).",
  "Spermatogonie → spermatocyte I → spermatocyte II → spermatide → spermatozoïde.",
  "Méiose : 2n → n."],
 [("Combien de spermatozoïdes produisent 100 spermatocytes I ?", "100 × 4 = 400 spermatozoïdes."),
  ("Pourquoi les testicules sont-ils situés hors de l’abdomen ?", "la spermatogenèse nécessite une température inférieure de 2 à 3 °C à celle du corps."),
  ("Quel est le rôle des mitochondries de la pièce intermédiaire du spermatozoïde ?", "produire l’ATP nécessaire aux battements du flagelle (mobilité).")])

B("Chapitre I : Fonction endocrine du testicule et régulation hormonale",
 "Chez un homme castré, la barbe pousse moins et la voix change peu. Quelle substance produite par le testicule commande ces caractères ?",
 [("I. Les hormones du testicule", [
   "Testostérone (cellules de Leydig) : différenciation des voies génitales mâles, développement des caractères sexuels primaires et secondaires (pilosité, voix, musculature), achèvement de la spermatogenèse.",
   "Cellules de Sertoli : AMH (régression des voies génitales femelles chez l’embryon) et inhibine (freine la FSH).",
   "Castration : régression des caractères sexuels secondaires, stérilité, hausse de FSH et LH."]),
  ("II. Contrôle par le complexe hypothalamo-hypophysaire", [
   "Hypothalamus : GnRH (pulsatile) → antéhypophyse : FSH et LH.",
   "LH stimule les cellules de Leydig (testostérone).",
   "FSH stimule les cellules de Sertoli et la spermatogenèse.",
   "Ablation de l’hypophyse : atrophie des testicules."]),
  ("III. Rétrocontrôle négatif", [
   "La testostérone freine la sécrétion de GnRH et de LH ; l’inhibine freine la FSH.",
   "Ce rétrocontrôle maintient un taux de testostérone à peu près constant."])],
 ["Leydig → testostérone ; Sertoli → inhibine, AMH.",
  "GnRH → FSH, LH → testicule.",
  "Testostérone et inhibine : rétrocontrôle négatif."],
 [("Pourquoi la castration augmente-t-elle les taux de FSH et LH ?", "il n’y a plus de testostérone ni d’inhibine pour exercer le rétrocontrôle négatif."),
  ("Un homme sportif prend de fortes doses de testostérone. Que deviennent ses testicules ?", "le rétrocontrôle négatif abaisse LH et FSH : les testicules s’atrophient et la spermatogenèse diminue."),
  ("Quelle hormone hypophysaire agit sur les cellules de Leydig ?", "la LH.")])

B("Chapitre I : Appareil génital femelle, ovaire et ovogenèse",
 "À la naissance, une fille possède déjà tous ses ovocytes, contrairement au garçon qui fabrique ses spermatozoïdes en continu. Comment se forment les gamètes femelles ?",
 [("I. Anatomie", [
   "Deux ovaires (gonades) ; deux trompes de Fallope commençant par les pavillons (lieu de la fécondation) ; l’utérus (gestation) ; le vagin ; la vulve.",
   "Glandes annexes : glandes de Bartholin, glandes cervicales (glaire), glandes mammaires."]),
  ("II. L’ovaire et la folliculogenèse", [
   "Zone corticale (follicules) et zone médullaire (vaisseaux).",
   "Follicule primordial (ovocyte I + cellules aplaties) → primaire → secondaire (granulosa pluristratifiée, zone pellucide, thèques) → cavitaire (antrum) → follicule mûr de De Graaf.",
   "Après l’ovulation, le follicule devient corps jaune."]),
  ("III. L’ovogenèse", [
   "Multiplication des ovogonies pendant la vie fœtale.",
   "Les ovocytes I commencent la méiose et se bloquent en prophase I jusqu’à la puberté.",
   "Avant l’ovulation : fin de la division I → ovocyte II + 1er globule polaire ; blocage en métaphase II.",
   "La division II ne s’achève qu’en cas de fécondation (ovule + 2e globule polaire).",
   "Un ovocyte I donne un seul gamète."])],
 ["Ovaire : follicules → ovocyte ; corps jaune.",
  "Ovocyte I bloqué en prophase I ; ovocyte II expulsé à l’ovulation.",
  "Méiose achevée seulement si fécondation."],
 [("Comparer le nombre de gamètes produits par un spermatocyte I et par un ovocyte I.", "4 spermatozoïdes contre 1 seul ovule (+ globules polaires)."),
  ("À quel stade se trouve le gamète femelle expulsé lors de l’ovulation ?", "ovocyte II bloqué en métaphase II."),
  ("Où se produit la fécondation ?", "dans le tiers supérieur de la trompe (ampoule).")])

B("Chapitre I : Les cycles sexuels de la femme",
 "Les règles reviennent environ tous les 28 jours. Que se passe-t-il dans l’ovaire et dans l’utérus pendant ce cycle ?",
 [("I. Le cycle ovarien", [
   "Phase folliculaire (J1 à J14) : croissance des follicules ; un seul devient mûr, les autres dégénèrent.",
   "Ovulation (vers J14) : le follicule mûr éclate et libère l’ovocyte II ; elle a lieu 14 jours avant la fin du cycle.",
   "Phase lutéinique (J14 à J28) : le follicule rompu devient corps jaune (maximum vers J21) puis régresse en l’absence de fécondation."]),
  ("II. Les hormones ovariennes", [
   "Œstrogènes (follicule) : faibles au début, pic juste avant l’ovulation, second sommet en phase lutéinique.",
   "Progestérone (corps jaune) : seulement en phase lutéinique, maximum vers J21.",
   "En fin de cycle, chute des deux hormones → règles."]),
  ("III. Le cycle utérin et autres modifications", [
   "Menstruation (J1 à J5) : élimination de la muqueuse utérine.",
   "Phase proliférative : l’endomètre s’épaissit (œstrogènes).",
   "Phase sécrétoire : glandes en tube de dentelle, dentelle utérine prête pour la nidation (progestérone).",
   "Glaire cervicale : fluide et perméable à l’ovulation, épaisse ensuite.",
   "Température : augmente de 0,3 à 0,5 °C après l’ovulation (progestérone)."])],
 ["Phase folliculaire → ovulation (J14) → phase lutéinique.",
  "Œstrogènes : follicule ; progestérone : corps jaune.",
  "Chute hormonale → règles."],
 [("Une femme a des cycles de 32 jours. À quel jour ovule-t-elle ?", "32 − 14 = J18."),
  ("Pourquoi la température augmente-t-elle après l’ovulation ?", "sous l’effet de la progestérone sécrétée par le corps jaune."),
  ("Pourquoi les règles apparaissent-elles à la fin du cycle ?", "le corps jaune régresse ; la chute des œstrogènes et de la progestérone provoque la destruction de l’endomètre.")])

B("Chapitre I : Régulation hormonale du cycle de la femme",
 "Pourquoi les cycles de l’ovaire et de l’utérus sont-ils parfaitement synchronisés ? Qui commande l’ovaire ?",
 [("I. Le complexe hypothalamo-hypophysaire", [
   "Hypothalamus : GnRH déversée dans le système porte vers l’antéhypophyse.",
   "Antéhypophyse : FSH et LH ; posthypophyse : ocytocine et ADH.",
   "Hypophysectomie d’une ratte : atrophie des ovaires et de l’utérus ; greffe d’hypophyse : restauration.",
   "L’hypophyse agit sur l’utérus par l’intermédiaire des ovaires."]),
  ("II. Action des gonadostimulines", [
   "FSH : croissance des follicules et sécrétion d’œstrogènes.",
   "Pic de LH (avec hausse de FSH) : déclenche l’ovulation (environ 36 h après).",
   "LH : formation et entretien du corps jaune."]),
  ("III. Rétrocontrôles", [
   "Œstrogènes à faible dose et progestérone : rétrocontrôle négatif sur l’hypothalamus et l’hypophyse.",
   "Œstrogènes à forte dose (pic préovulatoire) : rétrocontrôle positif → pic de LH → ovulation.",
   "En phase lutéinique, le rétrocontrôle négatif bloque le développement de nouveaux follicules."])],
 ["GnRH → FSH, LH → ovaire → œstrogènes, progestérone → utérus.",
  "Pic d’œstrogènes → rétrocontrôle positif → pic de LH → ovulation.",
  "Progestérone : rétrocontrôle négatif."],
 [("Que se passe-t-il chez une ratte hypophysectomisée et ovariectomisée à qui l’on injecte des extraits d’hypophyse ?", "l’utérus ne se développe pas : l’hypophyse agit sur l’utérus par l’intermédiaire des ovaires."),
  ("Quelle hormone déclenche l’ovulation ?", "le pic de LH."),
  ("Pourquoi aucun nouveau follicule ne mûrit pendant la phase lutéinique ?", "œstrogènes et progestérone exercent un rétrocontrôle négatif : FSH et LH restent basses.")])

B("Chapitre I : La fécondation",
 "Sur 300 millions de spermatozoïdes déposés, quelques centaines seulement atteignent l’ovocyte et un seul le féconde. Quelles sont les étapes de la fécondation ?",
 [("I. Conditions", [
   "Lieu : tiers supérieur de la trompe.",
   "Période fécondante : 3 à 4 jours avant l’ovulation (survie des spermatozoïdes) et 24 h après (survie de l’ovocyte).",
   "La glaire cervicale filtre les spermatozoïdes (1 à 2 % passent) ; ils subissent la capacitation dans les voies génitales femelles."]),
  ("II. Étapes", [
   "Traversée de la corona radiata.",
   "Reconnaissance entre protéines du spermatozoïde et récepteurs de la zone pellucide (ZP3) → réaction acrosomique (enzymes).",
   "Fusion des membranes ; un seul spermatozoïde pénètre.",
   "Réaction corticale : exocytose des granules corticaux → durcissement de la zone pellucide : blocage de la polyspermie.",
   "Activation de l’ovocyte II : fin de la méiose (2e globule polaire).",
   "Formation des pronucléi mâle et femelle, réplication, puis caryogamie : zygote 2n."])],
 ["Fécondation : dans la trompe.",
  "Réaction acrosomique puis réaction corticale (anti-polyspermie).",
  "Pronucléi → zygote 2n."],
 [("Un rapport a lieu 6 jours avant l’ovulation. Peut-il être fécondant ? Pourquoi ?", "non, en général : les spermatozoïdes ne survivent que 3 à 4 jours."),
  ("Quel est le rôle de la réaction corticale ?", "empêcher l’entrée d’autres spermatozoïdes (polyspermie)."),
  ("Quand l’ovocyte achève-t-il sa méiose ?", "après la pénétration du spermatozoïde (expulsion du 2e globule polaire).")])

B("Chapitre I : Gestation, parturition et lactation",
 "Un test de grossesse détecte une hormone dans l’urine dès les premiers jours. Quelle est cette hormone et comment la grossesse est-elle maintenue ?",
 [("I. Début du développement et nidation", [
   "Segmentation du zygote dans la trompe ; morula vers J4 ; blastocyste (trophoblaste, bouton embryonnaire).",
   "Nidation : implantation dans l’endomètre vers J7."]),
  ("II. Maintien de la gestation", [
   "Le trophoblaste sécrète l’HCG (action proche de la LH) : maintient le corps jaune, qui continue à produire œstrogènes et progestérone.",
   "Le placenta prend le relais vers la 11e semaine.",
   "Ces hormones bloquent les cycles (rétrocontrôle négatif).",
   "Placenta : échanges entre sang maternel et fœtal (O₂, nutriments, déchets) sans mélange ; barrière partielle (laisse passer alcool, drogues, certains virus)."]),
  ("III. Parturition et lactation", [
   "Accouchement : chute de la progestérone, contractions de l’utérus stimulées par l’ocytocine (réflexe neuro-hormonal) ; dilatation, expulsion, délivrance.",
   "Lactation : prolactine (production du lait) et ocytocine (éjection) stimulées par la tétée."])],
 ["HCG → maintien du corps jaune ; test de grossesse.",
  "Placenta : échanges et hormones.",
  "Ocytocine : contractions et éjection du lait ; prolactine : sécrétion du lait."],
 [("Pourquoi les règles ne surviennent-elles pas pendant la grossesse ?", "l’HCG maintient le corps jaune puis le placenta sécrète progestérone et œstrogènes : l’endomètre est conservé."),
  ("Pourquoi une femme enceinte doit-elle éviter l’alcool ?", "il traverse le placenta et peut nuire au développement du fœtus."),
  ("Quel est le rôle de la tétée dans la lactation ?", "elle stimule par voie nerveuse la sécrétion de prolactine et d’ocytocine.")])

B("Chapitre I : Maîtrise de la procréation",
 "Comment un couple peut-il choisir le moment d’avoir un enfant, ou être aidé s’il n’y parvient pas ?",
 [("I. Contraception (empêcher la conception)", [
   "Méthodes naturelles (températures) : peu sûres.",
   "Préservatif masculin : contraceptif et protection contre les IST (SIDA).",
   "Diaphragme + spermicide.",
   "Pilule combinée (œstrogène + progestatif) : rétrocontrôle négatif permanent → FSH et LH basses, pas de pic de LH, pas d’ovulation ; glaire épaisse, endomètre peu favorable.",
   "Dispositif intra-utérin (stérilet) : empêche la nidation."]),
  ("II. Contragestion (empêcher la gestation)", [
   "Pilule du lendemain (forte dose de progestatif).",
   "Antiprogestérone (RU 486)."]),
  ("III. Aide à la procréation", [
   "Causes d’infertilité : trompes bouchées, absence d’ovulation, spermatozoïdes peu nombreux ou peu mobiles.",
   "Stimulation ovarienne, insémination artificielle, fécondation in vitro avec transfert d’embryon (FIVETE), ICSI."])],
 ["Pilule : rétrocontrôle négatif → pas d’ovulation.",
  "Préservatif : seul moyen qui protège aussi des IST.",
  "FIVETE : fécondation hors du corps puis transfert."],
 [("Expliquer pourquoi la pilule combinée empêche l’ovulation.", "les hormones de synthèse exercent un rétrocontrôle négatif : pas de pic de LH, donc pas d’ovulation."),
  ("Quelle méthode utiliser pour éviter à la fois la grossesse et les IST ?", "le préservatif."),
  ("Pour une femme dont les trompes sont bouchées, quelle technique proposer ?", "la fécondation in vitro avec transfert d’embryon.")])

B("Chapitre II : La fleur et la formation des gamètes chez les Spermaphytes",
 "Le palmier dattier mâle ne donne pas de dattes, mais il est indispensable à la récolte. Quel est le rôle de la fleur dans la reproduction ?",
 [("I. Organisation de la fleur", [
   "Fleurs bisexuées (hermaphrodites) ou monosexuées (palmier dattier : pieds mâles et pieds femelles).",
   "Sur le réceptacle, de l’extérieur vers l’intérieur : calice (sépales), corolle (pétales) = périanthe ; androcée (étamines = filet + anthère) ; gynécée ou pistil (carpelles : stigmate, style, ovaire avec ovules).",
   "Formule florale et diagramme floral résument l’organisation."]),
  ("II. Formation des grains de pollen", [
   "Anthère : 4 sacs polliniques ; cellules-mères (2n) → méiose → tétrades de microspores (n).",
   "Chaque microspore → grain de pollen à 2 cellules : cellule végétative et cellule reproductrice (qui donnera 2 gamètes mâles).",
   "Paroi : exine (externe) et intine (interne)."]),
  ("III. Formation du sac embryonnaire", [
   "Ovule : téguments, micropyle, nucelle.",
   "Cellule-mère (2n) → méiose → 4 cellules dont 1 seule survit (macrospore n).",
   "3 mitoses → sac embryonnaire à 7 cellules et 8 noyaux : oosphère (gamète femelle) + 2 synergides, 2 noyaux polaires (cellule centrale), 3 antipodes."])],
 ["Étamine → pollen (gamètes mâles) ; pistil → ovule (sac embryonnaire, oosphère).",
  "Méiose dans l’anthère et dans l’ovule.",
  "Sac embryonnaire : 8 noyaux."],
 [("Pourquoi plante-t-on quelques palmiers mâles dans une palmeraie ?", "le palmier est dioïque : le pollen des pieds mâles est nécessaire pour féconder les fleurs femelles."),
  ("Combien de noyaux contient le sac embryonnaire et combien de mitoses le forment ?", "8 noyaux, issus de 3 mitoses successives de la macrospore."),
  ("Une cellule-mère du pollen a 2n = 14. Combien de chromosomes dans un grain de pollen ?", "n = 7.")])

B("Chapitre II : Pollinisation, double fécondation et formation de la graine",
 "Une fleur de haricot devient une gousse remplie de graines. Que s’est-il passé entre la fleur et le fruit ?",
 [("I. La pollinisation", [
   "Transport du pollen de l’anthère au stigmate.",
   "Directe (autogamie) : même fleur ; croisée (allogamie) : autre fleur, obligatoire chez les plantes à fleurs unisexuées.",
   "Agents : vent (anémogamie), insectes (entomogamie), homme (pollinisation artificielle du palmier)."]),
  ("II. La double fécondation", [
   "Sur le stigmate, le grain de pollen germe : tube pollinique qui descend dans le style jusqu’au micropyle.",
   "Il libère deux gamètes mâles (n) dans le sac embryonnaire.",
   "1er gamète + oosphère (n) → zygote principal (2n) → embryon.",
   "2e gamète + 2 noyaux polaires → zygote accessoire (3n) → albumen (réserves).",
   "Double fécondation : caractéristique des Angiospermes."]),
  ("III. Formation de la graine et du fruit", [
   "Ovule → graine (téguments + embryon + réserves : albumen ou cotylédons).",
   "Ovaire → fruit (paroi du fruit = péricarpe).",
   "La graine se déshydrate et entre en vie ralentie."])],
 ["Pollinisation : pollen → stigmate.",
  "Double fécondation : embryon (2n) + albumen (3n).",
  "Ovule → graine ; ovaire → fruit."],
 [("Pour 2n = 20, combien de chromosomes dans l’embryon et dans l’albumen ?", "embryon 20 (2n) ; albumen 30 (3n)."),
  ("Une gousse contient 6 graines. Combien de grains de pollen au minimum ont été nécessaires ?", "6 (un tube pollinique par ovule)."),
  ("Distinguer autogamie et allogamie.", "autogamie : pollen de la même fleur ; allogamie : pollen d’une autre fleur.")])

B("Chapitre II : Germination de la graine et cycle de développement",
 "Des graines conservées des années dans un sac ne germent pas ; semées dans un sol humide, elles germent en quelques jours. Quelles conditions sont nécessaires ?",
 [("I. Conditions de la germination", [
   "Externes : eau, oxygène, température convenable (≈ 20 °C) ; la lumière n’est pas nécessaire en général.",
   "Internes : graine mûre, vivante, sortie de dormance (parfois levée par le froid)."]),
  ("II. Les étapes", [
   "Imbibition : absorption rapide et réversible d’eau, la graine gonfle.",
   "Reprise de l’activité : respiration intense, hydrolyse des réserves (amidon → glucose par l’amylase).",
   "Sortie de la radicule puis de la tigelle ; croissance irréversible.",
   "Germination épigée (haricot : cotylédons sortis du sol) ou hypogée (pois, maïs : cotylédons dans le sol)."]),
  ("III. Cycle de développement d’une plante à fleurs", [
   "Plante 2n (sporophyte) → fleur → méiose → pollen et sac embryonnaire (gamétophytes n réduits) → double fécondation → graine → germination → nouvelle plante.",
   "Cycle haplo-diplophasique à haplophase très réduite."])],
 ["Germination : eau, O₂, température, graine vivante non dormante.",
  "Imbibition puis croissance.",
  "Cycle : diplophase dominante, haplophase réduite."],
 [("Des graines arrosées placées à 4 °C ne germent pas, à 20 °C elles germent. Conclusion ?", "une température convenable est nécessaire à la germination."),
  ("Pourquoi la masse sèche d’une graine diminue-t-elle au début de la germination ?", "les réserves sont consommées par la respiration avant que la plantule ne fasse la photosynthèse."),
  ("Des graines placées dans l’eau bouillie (sans O₂) ne germent pas. Pourquoi ?", "la germination nécessite de l’oxygène pour la respiration.")])

B("Chapitre III : Notions de base et monohybridisme avec dominance",
 "Deux souris grises ont des petits gris et des petits blancs. Comment des parents peuvent-ils avoir un enfant différent d’eux ?",
 [("I. Vocabulaire", [
   "Gène : fragment d’ADN qui détermine un caractère ; locus : sa place sur le chromosome.",
   "Allèles : versions d’un gène ; dominant (s’exprime toujours), récessif (seulement à l’état homozygote).",
   "Homozygote (deux allèles identiques), hétérozygote (deux allèles différents).",
   "Génotype : allèles possédés (ex. G//b) ; phénotype : caractère observé [G].",
   "Lignée pure : homozygote pour le caractère étudié."]),
  ("II. Les lois de Mendel", [
   "Croisement de deux lignées pures : F1 uniforme (1re loi : uniformité des hybrides).",
   "F1 × F1 → F2 : 3/4 dominant, 1/4 récessif (2e loi : pureté des gamètes, chaque gamète reçoit un seul allèle).",
   "Échiquier de croisement pour prévoir les résultats."]),
  ("III. Le test-cross", [
   "Croisement d’un individu de phénotype dominant avec un homozygote récessif.",
   "100 % dominant → l’individu est homozygote ; 50 % / 50 % → il est hétérozygote."])],
 ["F1 uniforme ; F2 : 3/4 – 1/4.",
  "Test-cross : 1/2 – 1/2 si hétérozygote.",
  "Récessif : visible seulement si homozygote."],
 [("Souris grise (G) × blanche (b) de lignées pures. Donner F1 et F2.", "F1 : 100 % G//b grises ; F2 : 1/4 G//G, 1/2 G//b (3/4 grises), 1/4 b//b blanches."),
  ("Une souris grise croisée avec une blanche donne 52 grises et 48 blanches. Génotype de la grise ?", "hétérozygote G//b (test-cross 1/2 – 1/2)."),
  ("Deux souris grises ont un petit blanc. Génotypes des parents ?", "tous deux hétérozygotes G//b.")])

B("Chapitre III : Monohybridisme — codominance, gène létal, polyallélie et cas particuliers",
 "Chez le muflier, rouge × blanc donne des fleurs roses. Et chez la souris jaune, on n’obtient jamais de lignée pure. Pourquoi ces résultats différents de Mendel ?",
 [("I. Codominance", [
   "Muflier : rouge × blanc → F1 100 % rose (phénotype intermédiaire).",
   "F2 : 1/4 rouge, 1/2 rose, 1/4 blanc : chaque génotype a son propre phénotype.",
   "Les deux allèles s’expriment (R = B)."]),
  ("II. Gène létal", [
   "Souris jaune × jaune → 2/3 jaunes, 1/3 noires (au lieu de 3/4 – 1/4).",
   "L’allèle J est dominant pour la couleur mais létal à l’état homozygote (J//J meurt avant la naissance).",
   "Toutes les souris jaunes sont hétérozygotes J//n."]),
  ("III. Polyallélie", [
   "Un gène possède plus de deux allèles dans la population (chaque individu n’en porte que deux).",
   "Lapin : C (sauvage) > ch (chinchilla) > h (himalayen) > c (albinos).",
   "Groupes sanguins ABO : A = B > O : 6 génotypes, 4 phénotypes."])],
 ["Codominance : F2 1/4 – 1/2 – 1/4.",
  "Gène létal : 2/3 – 1/3.",
  "Polyallélie : plus de deux allèles (ABO)."],
 [("Muflier rose × rose : proportions des descendants ?", "1/4 rouge, 1/2 rose, 1/4 blanc."),
  ("Souris jaune × noire : proportions ?", "J//n × n//n → 1/2 jaunes, 1/2 noires."),
  ("Un père de groupe A et une mère de groupe B ont un enfant de groupe O. Génotypes des parents ?", "père A//O et mère B//O.")])

B("Chapitre III : Hérédité liée au sexe (gènes portés par X ou par Z)",
 "Chez la drosophile, le croisement femelle aux yeux rouges × mâle aux yeux blancs ne donne pas le même résultat que le croisement inverse. Pourquoi ?",
 [("I. Chromosomes sexuels", [
   "Mammifères et drosophile : femelle XX (homogamétique), mâle XY (hétérogamétique).",
   "Oiseaux et papillons : mâle ZZ, femelle ZW (hétérogamétique)."]),
  ("II. Gène porté par X", [
   "Femelle rouge X^R X^R × mâle blanc X^b Y → F1 : 100 % yeux rouges.",
   "Croisement réciproque : femelle blanche X^b X^b × mâle rouge X^R Y → femelles rouges (X^R X^b), mâles blancs (X^b Y).",
   "Résultats différents des croisements réciproques ⇒ gène lié au sexe, porté par le segment propre de X.",
   "Le mâle n’a qu’un allèle : il exprime toujours celui de son X, reçu de sa mère."]),
  ("III. Gène porté par Z", [
   "Chez les oiseaux, c’est la femelle ZW qui n’a qu’un allèle et exprime toujours celui de son Z (reçu du père)."])],
 ["Croisements réciproques différents ⇒ hérédité liée au sexe.",
  "Mâle XY : un seul allèle, hérité de la mère.",
  "Oiseaux : femelle ZW."],
 [("Femelle hétérozygote X^R X^b × mâle X^b Y : proportions ?", "femelles : 1/2 rouges, 1/2 blanches ; mâles : 1/2 rouges, 1/2 blancs."),
  ("Pourquoi un fils daltonien a-t-il reçu cet allèle de sa mère ?", "le fils reçoit son X de sa mère et son Y de son père."),
  ("Chez une poule, l’allèle B (barré) est dominant et porté par Z. Coq non barré Z^b Z^b × poule barrée Z^B W : descendants ?", "mâles Z^B Z^b barrés ; femelles Z^b W non barrées.")])

B("Chapitre III : Dihybridisme — gènes indépendants",
 "Mendel croise des pois lisses et jaunes avec des pois ridés et verts. Les deux caractères se transmettent-ils ensemble ?",
 [("I. Expérience de Mendel", [
   "Parents (lignées pures) : lisse-jaune × ridé-vert.",
   "F1 : 100 % lisse-jaune (L et J dominants).",
   "F2 : 9/16 lisse-jaune, 3/16 lisse-vert, 3/16 ridé-jaune, 1/16 ridé-vert.",
   "Pour chaque caractère seul : 3/4 – 1/4."]),
  ("II. Interprétation", [
   "Les deux gènes sont portés par deux paires de chromosomes différentes : ils sont indépendants.",
   "En anaphase I, les chromosomes se répartissent au hasard : l’hybride F1 donne 4 types de gamètes équiprobables (1/4 chacun) : LJ, Lv, rJ, rv.",
   "Apparition de phénotypes recombinés (lisse-vert, ridé-jaune) : brassage interchromosomique."]),
  ("III. Test-cross", [
   "F1 × double récessif → 4 phénotypes en proportions égales (1/4 chacun) ⇒ gènes indépendants."])],
 ["Gènes indépendants : F2 9/3/3/1 ; test-cross 1/4 × 4.",
  "Brassage interchromosomique.",
  "Hybride : 4 gamètes équiprobables."],
 [("Sur 556 graines de F2, combien de ridées-vertes attend-on ?", "556/16 ≈ 35."),
  ("Test-cross d’un hybride L//r J//v : phénotypes et proportions ?", "1/4 lisse-jaune, 1/4 lisse-vert, 1/4 ridé-jaune, 1/4 ridé-vert."),
  ("Pourquoi parle-t-on de gènes indépendants ?", "ils sont sur des chromosomes différents et se répartissent indépendamment lors de la méiose.")])

B("Chapitre III : Gènes liés, crossing-over et carte factorielle",
 "Chez la drosophile, un test-cross donne quatre phénotypes mais pas en proportions égales. Que signifie ce résultat ?",
 [("I. Liaison absolue", [
   "Gris-longues × noir-vestigiales (lignées pures) → F1 gris-longues.",
   "Test-cross mâle F1 × femelle double récessive : seulement 2 phénotypes parentaux (50 % / 50 %).",
   "Les gènes sont sur le même chromosome ; chez le mâle drosophile il n’y a pas de crossing-over."]),
  ("II. Liaison partielle", [
   "Test-cross femelle F1 × mâle double récessif : 41,5 % + 41,5 % parentaux ; 8,5 % + 8,5 % recombinés.",
   "Phénotypes parentaux majoritaires ⇒ gènes liés ; recombinés dus au crossing-over en prophase I (brassage intrachromosomique)."]),
  ("III. Carte factorielle", [
   "Fréquence de recombinaison = recombinés / total × 100.",
   "Distance entre deux gènes : 1 % de recombinés = 1 centimorgan (cM).",
   "Plus les gènes sont éloignés, plus le crossing-over est fréquent.",
   "Avec trois gènes, on les place sur une ligne (les distances s’additionnent)."])],
 ["Parentaux > recombinés ⇒ gènes liés.",
  "Distance (cM) = % de recombinés.",
  "Crossing-over : prophase I."],
 [("Calculer la distance entre les gènes dans l’exemple de la liaison partielle.", "8,5 + 8,5 = 17 % ⇒ 17 cM."),
  ("Distances : a–b = 12 cM, b–c = 7 cM, a–c = 19 cM. Ordre des gènes ?", "a – b – c (12 + 7 = 19)."),
  ("Un test-cross donne 1/4 de chaque phénotype. Gènes liés ou indépendants ?", "indépendants.")])

B("Chapitre III : Génétique humaine",
 "On ne peut pas faire de croisements chez l’Homme. Comment étudier la transmission d’une maladie héréditaire ?",
 [("I. Méthodes", [
   "Difficultés : 2n = 46, pas de croisements dirigés, génération longue, peu de descendants.",
   "Outils : arbre généalogique (pedigree), statistiques familiales, caryotype, électrophorèse, analyse de l’ADN."]),
  ("II. Analyse d’un arbre généalogique", [
   "Maladie récessive : deux parents sains ont un enfant atteint (saut de génération) ; parents hétérozygotes.",
   "Maladie dominante : tout enfant atteint a au moins un parent atteint ; pas de saut de génération.",
   "Autosomique ou liée à X : si une fille atteinte (récessif) a un père sain, le gène n’est pas lié à X ; un gène récessif lié à X touche surtout les garçons (fils atteint d’une mère conductrice).",
   "Gène porté par Y : transmis de père en fils uniquement."]),
  ("III. Exemples", [
   "Autosomiques récessives : albinisme, mucoviscidose (chromosome 7), drépanocytose, phénylcétonurie.",
   "Liées à X récessives : hémophilie, daltonisme, myopathie de Duchenne.",
   "Autosomique dominante : polydactylie, chorée de Huntington.",
   "Conseil génétique et diagnostic prénatal."])],
 ["Parents sains, enfant atteint ⇒ récessif.",
  "Fille atteinte, père sain ⇒ pas lié à X (récessif).",
  "Récessif lié à X : surtout des garçons."],
 [("Deux parents sains ont un enfant albinos. Probabilité qu’un 2e enfant soit albinos ?", "parents a//A × A//a ⇒ 1/4."),
  ("Une femme conductrice de l’hémophilie et un homme sain : risque pour leurs fils ?", "X^H X^h × X^H Y ⇒ 1/2 des fils hémophiles ; aucune fille malade."),
  ("Dans une famille, une fille malade a des parents sains. Mode de transmission ?", "autosomique récessif.")])

B("Chapitre III : Anomalies chromosomiques",
 "Un enfant atteint de trisomie 21 a 47 chromosomes. D’où vient le chromosome en trop ?",
 [("I. Anomalies de nombre", [
   "Trisomie : 3 chromosomes au lieu de 2 (47) ; monosomie : 1 seul (45).",
   "Trisomie 21 (syndrome de Down) : retard mental, traits caractéristiques ; risque croissant avec l’âge de la mère.",
   "Trisomies 13 et 18 : mort rapide de l’enfant.",
   "Syndrome de Turner (45, X0) : femme de petite taille, stérile.",
   "Syndrome de Klinefelter (47, XXY) : homme stérile, grand."]),
  ("II. Origine : la non-disjonction", [
   "Lors de la méiose (anaphase I ou II), deux chromosomes homologues ou deux chromatides ne se séparent pas.",
   "Gamète à n + 1 (24) et gamète à n − 1 (22).",
   "Gamète n + 1 + gamète normal n → zygote 2n + 1 (trisomie)."]),
  ("III. Anomalies de structure et dépistage", [
   "Délétion, duplication, inversion, translocation d’un fragment de chromosome.",
   "Dépistage : caryotype fœtal (amniocentèse, biopsie du trophoblaste)."])],
 ["Trisomie 21 : 47 chromosomes.",
  "Non-disjonction à la méiose → gamète n + 1.",
  "Turner : 45, X ; Klinefelter : 47, XXY."],
 [("Expliquer la formation d’un enfant trisomique 21.", "non-disjonction des chromosomes 21 chez un parent → gamète à 24 chromosomes ; fécondé par un gamète normal (23) → 47 chromosomes."),
  ("Quel est le caryotype d’une femme atteinte du syndrome de Turner ?", "44 autosomes + X (45, X)."),
  ("Pourquoi propose-t-on une amniocentèse aux femmes enceintes de plus de 38 ans ?", "le risque de non-disjonction (trisomie 21) augmente avec l’âge de la mère.")])

B("Chapitre IV : Organisation du système nerveux, nerf et neurone",
 "On retire la main d’un objet brûlant avant même de sentir la douleur. Quels organes interviennent ?",
 [("I. Organisation", [
   "Système nerveux somatique (cérébro-spinal) : vie de relation, volontaire.",
   "Système autonome (végétatif) : sympathique et parasympathique, involontaire (cœur, digestion…).",
   "Système nerveux central : encéphale (cerveau, cervelet, tronc cérébral) et moelle épinière, protégés par os, méninges (dure-mère, arachnoïde, pie-mère) et liquide céphalo-rachidien.",
   "Système nerveux périphérique : nerfs crâniens et rachidiens, ganglions."]),
  ("II. La moelle épinière", [
   "Substance grise centrale en papillon (cornes dorsales sensitives, ventrales motrices) ; substance blanche périphérique (fibres).",
   "31 paires de nerfs rachidiens, chacun formé d’une racine dorsale (avec ganglion spinal) et d’une racine ventrale."]),
  ("III. Le neurone et le nerf", [
   "Neurone : corps cellulaire (noyau), dendrites (reçoivent), axone (conduit) terminé par des arborisations ; gaine de myéline (cellules de Schwann, nœuds de Ranvier).",
   "Le neurone ne se divise pas.",
   "Nerf : faisceaux de fibres nerveuses (axones) entourés de tissu conjonctif ; nerf mixte (fibres sensitives et motrices)."])],
 ["SNC : encéphale + moelle ; SNP : nerfs.",
  "Neurone : dendrites, corps cellulaire, axone.",
  "Substance grise : corps cellulaires ; blanche : fibres."],
 [("Pourquoi une lésion de la moelle épinière peut-elle paralyser les jambes ?", "les messages du cerveau ne parviennent plus aux muscles situés sous la lésion."),
  ("Quelle partie du neurone conduit le message vers d’autres cellules ?", "l’axone."),
  ("Pourquoi les neurones détruits ne sont-ils pas remplacés ?", "les neurones ne se divisent pas.")])

B("Chapitre IV : Propriétés du tissu nerveux — excitabilité et conductibilité",
 "Sur une préparation nerf-muscle de grenouille, une petite décharge électrique sur le nerf fait contracter le muscle. Quelles propriétés du nerf cela révèle-t-il ?",
 [("I. Excitabilité", [
   "Le nerf réagit à un excitant (électrique, mécanique, chimique, thermique) en produisant un influx nerveux.",
   "Excitant efficace : intensité supérieure au seuil, durée suffisante, établissement brusque.",
   "Rhéobase : intensité minimale efficace pour un temps long.",
   "Chronaxie : temps utile correspondant à une intensité égale à 2 fois la rhéobase ; mesure l’excitabilité (plus elle est courte, plus le tissu est excitable)."]),
  ("II. Conductibilité", [
   "L’influx se propage le long du nerf.",
   "Vitesse = distance entre deux points d’excitation / différence des temps de latence.",
   "Plus rapide dans les fibres myélinisées (conduction saltatoire de nœud en nœud) et de gros diamètre."])],
 ["Excitant efficace : intensité ≥ seuil, durée suffisante.",
  "Chronaxie : temps utile pour 2 × rhéobase.",
  "v = d / Δt."],
 [("Le muscle se contracte 4 ms après une excitation à 6 cm du muscle, et 3 ms à 2 cm. Vitesse de l’influx ?", "v = 0,04 m / 0,001 s = 40 m/s."),
  ("Rhéobase = 2 V. Quelle intensité utilise-t-on pour mesurer la chronaxie ?", "4 V."),
  ("Pourquoi l’influx est-il plus rapide dans une fibre myélinisée ?", "il saute de nœud de Ranvier en nœud (conduction saltatoire).")])

B("Chapitre IV : Le message nerveux — potentiel de repos et potentiel d’action",
 "Le message nerveux est électrique. Comment une fibre au repos est-elle polarisée et comment naît un signal ?",
 [("I. Potentiel de repos", [
   "Une microélectrode dans l’axone mesure une différence de potentiel constante d’environ −70 mV : intérieur négatif.",
   "Inégalité des ions : K⁺ plus concentré à l’intérieur, Na⁺ à l’extérieur.",
   "Dû aux canaux de fuite (très perméables au K⁺) et à la pompe Na⁺/K⁺ (3 Na⁺ sortent, 2 K⁺ entrent, consomme de l’ATP)."]),
  ("II. Potentiel d’action", [
   "Naît si la stimulation atteint le seuil ; réponse en « tout ou rien », d’amplitude constante (≈ +30 mV au sommet).",
   "Dépolarisation : ouverture des canaux Na⁺ voltage-dépendants, entrée de Na⁺.",
   "Repolarisation : fermeture des canaux Na⁺, ouverture des canaux K⁺, sortie de K⁺.",
   "Hyperpolarisation brève, puis retour au repos.",
   "Période réfractaire : la fibre est momentanément inexcitable."]),
  ("III. Codage et propagation", [
   "Le message nerveux est codé en fréquence de potentiels d’action (plus la stimulation est forte, plus la fréquence est élevée).",
   "Un nerf (plusieurs fibres) répond de façon graduée (recrutement des fibres).",
   "Le PA se propage de proche en proche par des courants locaux."])],
 ["Repos : −70 mV ; pompe Na⁺/K⁺.",
  "PA : entrée de Na⁺ puis sortie de K⁺ ; tout ou rien.",
  "Codage : fréquence des PA."],
 [("Pourquoi le potentiel de repos disparaît-il si on bloque la production d’ATP ?", "la pompe Na⁺/K⁺ s’arrête ; les concentrations s’égalisent."),
  ("On augmente l’intensité de stimulation d’une fibre isolée au-dessus du seuil : que devient l’amplitude du PA ? Sa fréquence ?", "amplitude constante (tout ou rien) ; la fréquence augmente."),
  ("Quel ion entre lors de la dépolarisation ?", "le Na⁺.")])

B("Chapitre IV : Les synapses et l’intégration",
 "Comment le message passe-t-il d’un neurone à un autre alors qu’ils ne se touchent pas ?",
 [("I. Structure de la synapse chimique", [
   "Élément présynaptique (bouton terminal avec vésicules de neurotransmetteur), fente synaptique (≈ 20 nm), élément postsynaptique (récepteurs).",
   "Synapse asymétrique : transmission dans un seul sens, avec un retard synaptique (≈ 0,5 ms)."]),
  ("II. Fonctionnement", [
   "Les PA ouvrent des canaux Ca²⁺ ; le Ca²⁺ entre et provoque l’exocytose du neurotransmetteur.",
   "Le neurotransmetteur se fixe sur des récepteurs-canaux de la membrane postsynaptique.",
   "Synapse excitatrice (acétylcholine) : entrée de Na⁺ → PPSE (dépolarisation).",
   "Synapse inhibitrice (GABA) : entrée de Cl⁻ → PPSI (hyperpolarisation).",
   "Le neurotransmetteur est ensuite dégradé (acétylcholinestérase) ou recapté.",
   "Message codé en concentration de neurotransmetteur."]),
  ("III. Intégration", [
   "Le neurone postsynaptique additionne les PPSE et PPSI : sommation spatiale (plusieurs synapses en même temps) et temporelle (stimulations rapprochées d’une même synapse).",
   "Si le seuil est atteint au cône axonique, un PA naît."])],
 ["Ca²⁺ → exocytose → récepteurs postsynaptiques.",
  "PPSE (excitateur) / PPSI (inhibiteur).",
  "Sommation spatiale et temporelle."],
 [("Pourquoi le message ne traverse-t-il la synapse que dans un sens ?", "seul l’élément présynaptique libère le neurotransmetteur et seul l’élément postsynaptique a des récepteurs."),
  ("Un PPSE de +6 mV et un PPSI de −4 mV arrivent ensemble ; seuil +15 mV au-dessus du repos. Un PA naît-il ?", "+6 − 4 = +2 mV < 15 mV : non."),
  ("Effet d’un produit qui bloque l’acétylcholinestérase ?", "l’acétylcholine reste dans la fente : stimulation prolongée du neurone ou du muscle (contractions, paralysie).")])

B("Chapitre IV : Le réflexe inné",
 "Quand le médecin frappe sous le genou, la jambe se lève toute seule. Quel circuit nerveux produit ce mouvement ?",
 [("I. Caractères du réflexe", [
   "Réponse involontaire, rapide, prévisible, identique chez tous les individus d’une espèce (inné).",
   "Grenouille spinale : pincement de la patte → flexion de la patte."]),
  ("II. L’arc réflexe", [
   "Récepteur (peau, fuseau neuromusculaire) → conducteur sensitif (fibre afférente) → centre nerveux (moelle épinière) → conducteur moteur (fibre efférente) → effecteur (muscle).",
   "Le réflexe disparaît si l’on supprime l’un de ces éléments."]),
  ("III. Les racines des nerfs rachidiens (Magendie)", [
   "Racine dorsale (postérieure) : sensitive ; corps cellulaires dans le ganglion spinal.",
   "Racine ventrale (antérieure) : motrice ; corps cellulaires dans la corne ventrale de la moelle.",
   "Méthode de dégénérescence wallérienne : la partie séparée du corps cellulaire dégénère."]),
  ("IV. Réflexe myotatique", [
   "Étirement du muscle → fuseau neuromusculaire → neurone sensitif → motoneurone (synapse unique : monosynaptique) → contraction du muscle étiré.",
   "Inhibition simultanée du muscle antagoniste par un interneurone inhibiteur (innervation réciproque)."])],
 ["Arc réflexe : récepteur, voie sensitive, centre, voie motrice, effecteur.",
  "Racine dorsale sensitive ; ventrale motrice.",
  "Myotatique : monosynaptique + inhibition de l’antagoniste."],
 [("On sectionne la racine dorsale d’un nerf rachidien. Conséquences ?", "perte de la sensibilité et disparition du réflexe ; la motricité volontaire est conservée."),
  ("Pourquoi le réflexe myotatique est-il si rapide ?", "il ne comporte qu’une seule synapse entre neurone sensitif et motoneurone."),
  ("Pendant le réflexe rotulien, que devient le muscle fléchisseur de la jambe ?", "il est relâché (inhibé par un interneurone).")])

B("Chapitre IV : Danger des psychotropes sur le système nerveux",
 "Pourquoi certaines substances procurent-elles un plaisir intense au début puis rendent dépendant ?",
 [("I. Mode d’action", [
   "Les drogues agissent sur les synapses : elles imitent un neurotransmetteur, augmentent sa libération ou bloquent sa recapture.",
   "Cocaïne : bloque la recapture de la dopamine (et noradrénaline, sérotonine) : le neurotransmetteur reste actif plus longtemps, le système de récompense est suractivé (euphorie).",
   "Héroïne, morphine : imitent les endorphines.",
   "Cannabis (THC), alcool, tabac (nicotine imite l’acétylcholine)."]),
  ("II. Effets", [
   "Drogue : substance qui modifie la conscience et le fonctionnement du cerveau.",
   "Tolérance : il faut des doses de plus en plus fortes.",
   "Dépendance psychique et physique ; syndrome de manque à l’arrêt.",
   "Conséquences : troubles de la mémoire, de l’attention, accidents, maladies (SIDA par seringues), problèmes sociaux et scolaires."]),
  ("III. Prévention", [
   "Information, refus de la première prise, aide médicale et psychologique aux personnes dépendantes."])],
 ["Les drogues perturbent la transmission synaptique.",
  "Tolérance, dépendance, manque.",
  "Prévention : ne pas commencer."],
 [("Expliquer comment la cocaïne prolonge l’action de la dopamine.", "elle bloque les transporteurs de recapture : la dopamine reste dans la fente et stimule plus longtemps les récepteurs."),
  ("Qu’est-ce que la tolérance ?", "la diminution de l’effet d’une même dose, qui pousse à augmenter les doses."),
  ("Pourquoi la nicotine agit-elle sur le système nerveux ?", "sa forme ressemble à celle de l’acétylcholine : elle se fixe sur ses récepteurs.")])

B("Chapitre V : L’activité cardiaque et son automatisme",
 "Un cœur de grenouille isolé, placé dans un liquide physiologique, continue de battre. D’où vient ce rythme ?",
 [("I. Organisation du cœur", [
   "Cœur humain : 2 oreillettes, 2 ventricules ; le ventricule gauche a la paroi la plus épaisse ; valvules ; vaisseaux coronaires.",
   "Cœur de grenouille : 2 oreillettes, 1 ventricule, sinus veineux, bulbe artériel.",
   "Myocarde : cellules musculaires striées à un noyau central, reliées par des disques intercalaires."]),
  ("II. Le cycle cardiaque", [
   "Systole auriculaire → systole ventriculaire → diastole générale.",
   "Cardiogramme : enregistrement des contractions (ressaut, montée, plateau, descente).",
   "Électrocardiogramme (ECG) : ondes P (oreillettes), QRS (ventricules), T (repolarisation)."]),
  ("III. L’automatisme cardiaque", [
   "Le cœur isolé bat seul : il est automatique (myogène).",
   "Tissu nodal : nœud sinusal (pacemaker, rythme principal), nœud auriculo-ventriculaire, faisceau de His, réseau de Purkinje.",
   "Ligatures de Stannius (grenouille) : le sinus veineux impose le rythme ; les autres régions ont un rythme propre plus lent.",
   "Période réfractaire longue : pas de tétanos cardiaque."])],
 ["Cœur automatique : tissu nodal.",
  "Nœud sinusal = pacemaker.",
  "Systole auriculaire → systole ventriculaire → diastole."],
 [("Pourquoi le cœur continue-t-il de battre après section de tous ses nerfs ?", "il est automatique : le tissu nodal génère lui-même les contractions."),
  ("Un ECG montre 75 complexes QRS par minute. Durée d’un cycle cardiaque ?", "60/75 = 0,8 s."),
  ("Pourquoi le ventricule gauche a-t-il la paroi la plus épaisse ?", "il propulse le sang dans toute la grande circulation (pression plus élevée).")])

B("Chapitre V : Adaptation de l’activité cardiaque (innervation et hormones)",
 "Pendant une course ou une frayeur, le cœur s’accélère. Qui modifie son rythme ?",
 [("I. Double innervation", [
   "Parasympathique : centre cardiomodérateur bulbaire, nerfs pneumogastriques (X) ; stimulation → ralentissement (bradycardie) ; section → accélération (tonus modérateur permanent).",
   "Sympathique : centre cardioaccélérateur médullaire, nerfs sympathiques ; stimulation → accélération (tachycardie) et contractions plus fortes.",
   "Neurotransmetteurs : acétylcholine (X), noradrénaline (sympathique)."]),
  ("II. Contrôle réflexe", [
   "Barorécepteurs de la crosse aortique et des sinus carotidiens, sensibles à l’étirement de la paroi.",
   "Nerfs de Cyon-Ludwig et de Hering → centres bulbaires.",
   "Pression élevée → stimulation du parasympathique → ralentissement du cœur."]),
  ("III. Contrôle hormonal", [
   "Adrénaline (médullosurrénales) : accélère et renforce le cœur (stress, effort)."])],
 ["Parasympathique (X) : ralentit ; sympathique : accélère.",
  "Barorécepteurs → centres bulbaires.",
  "Adrénaline : accélère."],
 [("On sectionne les deux nerfs X d’un chien. Effet sur le cœur ? Conclusion ?", "le cœur s’accélère : les nerfs X exercent un freinage permanent."),
  ("Pourquoi le cœur s’accélère-t-il lors d’une frayeur ?", "stimulation du sympathique et libération d’adrénaline."),
  ("Où sont situés les barorécepteurs ?", "dans la paroi de la crosse aortique et des sinus carotidiens.")])

B("Chapitre V : La pression artérielle et sa régulation nerveuse",
 "Le médecin annonce « 12/8 ». Que signifient ces chiffres et comment la pression reste-t-elle stable ?",
 [("I. La pression artérielle", [
   "Force exercée par le sang sur la paroi des artères.",
   "Pression systolique (maximale, contraction du ventricule gauche) / diastolique (minimale) ; 12/8 en cm Hg.",
   "PA = débit cardiaque × résistance des vaisseaux ; dépend aussi de la volémie.",
   "Mesure : sphygmomanomètre et stéthoscope sur l’artère brachiale."]),
  ("II. Régulation nerveuse (réflexe barorécepteur)", [
   "Hausse de PA → barorécepteurs stimulés → centres bulbaires → parasympathique activé et sympathique inhibé → ralentissement du cœur et vasodilatation → baisse de PA.",
   "Baisse de PA → effet inverse : accélération du cœur, vasoconstriction → hausse de PA.",
   "Centre vasomoteur : contrôle le diamètre des artérioles par le sympathique."]),
  ("III. Hypertension", [
   "PA trop élevée de façon durable : risques d’AVC, d’infarctus, d’atteinte rénale.",
   "Facteurs : sel, obésité, stress, tabac, sédentarité."])],
 ["PA = DC × R.",
  "Barorécepteurs → bulbe → cœur et vaisseaux.",
  "Système à rétroaction négative."],
 [("Après une hémorragie, la PA baisse. Réaction de l’organisme ?", "les barorécepteurs sont moins stimulés : le sympathique accélère le cœur et contracte les vaisseaux."),
  ("On comprime les carotides au-dessus des sinus : que se passe-t-il ?", "la pression dans les sinus baisse : réflexe d’accélération du cœur et hausse de PA."),
  ("Citer deux conseils pour prévenir l’hypertension.", "réduire le sel et pratiquer une activité physique régulière.")])

B("Chapitre V : Régulation hormonale de la pression artérielle",
 "Un rein mal irrigué peut provoquer une hypertension. Comment un rein agit-il sur la pression ?",
 [("I. Le système rénine-angiotensine-aldostérone", [
   "Baisse de pression dans l’artère rénale → le rein sécrète la rénine.",
   "Rénine : angiotensinogène (foie) → angiotensine.",
   "Angiotensine : vasoconstriction, stimulation des centres cardioaccélérateur et vasoconstricteur, sécrétion d’aldostérone.",
   "Aldostérone (corticosurrénales) : réabsorption du Na⁺ par le rein → rétention d’eau → hausse de volémie et de PA."]),
  ("II. Autres hormones", [
   "ADH (hormone antidiurétique, posthypophyse) : réabsorption d’eau → hausse de volémie.",
   "Adrénaline : accélère le cœur et contracte les vaisseaux.",
   "Facteur natriurétique auriculaire (oreillettes) : élimination de Na⁺ et d’eau → baisse de PA."])],
 ["Rénine → angiotensine → aldostérone → Na⁺ et eau retenus → PA ↑.",
  "ADH : rétention d’eau.",
  "FNA : baisse de PA."],
 [("Un malade a l’artère rénale gauche obstruée et une hypertension. Expliquer.", "le rein mal irrigué sécrète beaucoup de rénine → angiotensine (vasoconstriction) et aldostérone (rétention de Na⁺) → hausse de PA."),
  ("Pourquoi certains médicaments contre l’hypertension bloquent-ils la formation d’angiotensine ?", "pour supprimer la vasoconstriction et la sécrétion d’aldostérone."),
  ("Pourquoi une tumeur des corticosurrénales provoque-t-elle une hypertension ?", "excès d’aldostérone : rétention de Na⁺ et d’eau.")])

B("Chapitre VI : La réponse immunitaire spécifique — antigènes et anticorps",
 "Une personne vaccinée contre le tétanos ne tombe pas malade. Quelles défenses le vaccin a-t-il préparées ?",
 [("I. Deux types de réponses", [
   "Souris vaccinée par l’anatoxine tétanique : survit ; son sérum protège une souris neuve : réponse à médiation humorale (RIMH), transférable par le sérum (anticorps).",
   "Cobaye immunisé contre le bacille de Koch (BCG) : immunité transférable par les lymphocytes et non par le sérum : réponse à médiation cellulaire (RIMC).",
   "Immunité spécifique : dirigée contre un antigène, acquise, transférable, avec mémoire."]),
  ("II. RIMH", [
   "Contre les antigènes extracellulaires (bactéries, toxines, virus libres).",
   "Effecteurs : anticorps sécrétés par les plasmocytes (issus des LB).",
   "Complexe immun antigène-anticorps : neutralisation puis phagocytose (rôle du complément)."]),
  ("III. RIMC", [
   "Contre les cellules infectées par un virus, les cellules cancéreuses, les greffons.",
   "Effecteurs : lymphocytes T cytotoxiques (LTc, issus des LT8) qui reconnaissent l’antigène présenté par le CMH I et détruisent la cellule (perforine)."])],
 ["RIMH : anticorps (LB → plasmocytes), transfert par le sérum.",
  "RIMC : LT cytotoxiques, transfert par les cellules.",
  "Spécificité et mémoire."],
 [("Le sérum d’une souris immunisée contre le tétanos protège une souris neuve. Type de réponse ?", "réponse à médiation humorale (anticorps)."),
  ("Pourquoi le sérum d’un cobaye immunisé contre le BK ne protège-t-il pas un autre cobaye ?", "cette immunité est cellulaire : elle est portée par les lymphocytes T, pas par des anticorps."),
  ("Une souris protégée contre le tétanos l’est-elle contre la diphtérie ?", "non, l’immunité est spécifique.")])

B("Chapitre VI : Déroulement de la réponse immunitaire et mémoire",
 "Pourquoi n’attrape-t-on la rougeole qu’une seule fois ?",
 [("I. Phase d’induction", [
   "Cellules présentatrices (macrophages, cellules dendritiques) captent l’antigène et le présentent dans les ganglions.",
   "LB : reconnaissent directement l’antigène (anticorps membranaires).",
   "LT4 : reconnaissent l’antigène associé au CMH II ; LT8 : associé au CMH I (double reconnaissance).",
   "Sélection clonale : seuls les lymphocytes spécifiques sont activés."]),
  ("II. Amplification et différenciation", [
   "Les LT4 activés sécrètent des interleukines (IL2) qui stimulent la multiplication des LB et des LT8 (coopération cellulaire).",
   "LB → plasmocytes (anticorps) + LB mémoire.",
   "LT8 → LT cytotoxiques + LT mémoire."]),
  ("III. Phase effectrice et mémoire", [
   "Anticorps : complexes immuns éliminés par phagocytose ; LTc : lyse des cellules infectées.",
   "Réponse primaire (1er contact) : lente, faible.",
   "Réponse secondaire (2e contact) : plus rapide, plus forte, plus durable grâce aux cellules mémoires (base de la vaccination)."])],
 ["Induction → amplification → effection.",
  "LT4 : chef d’orchestre (interleukines).",
  "Cellules mémoires : réponse secondaire rapide et forte."],
 [("Pourquoi le SIDA, qui détruit les LT4, affaiblit-il les deux types de réponses ?", "sans LT4 (et IL2), ni les LB ni les LT8 ne se multiplient et ne se différencient."),
  ("Comparer réponses primaire et secondaire.", "la secondaire est plus rapide, plus intense et plus durable (cellules mémoires)."),
  ("Qu’est-ce que la double reconnaissance ?", "le LT reconnaît à la fois l’antigène et la molécule du CMH qui le présente.")])

B("Chapitre VI : Dysfonctionnements du système immunitaire",
 "Pourquoi certaines personnes éternuent-elles au contact du pollen, alors que le pollen est inoffensif ?",
 [("I. L’allergie", [
   "Réaction excessive à un allergène (pollen, acariens, poussières, aliments, médicaments, venins).",
   "1er contact (sensibilisation) : production d’IgE qui se fixent sur les mastocytes.",
   "Contact suivant : l’allergène relie les IgE → les mastocytes libèrent l’histamine → urticaire, asthme, rhinite, œdème, parfois choc anaphylactique.",
   "Traitement : antihistaminiques, éviction de l’allergène, désensibilisation."]),
  ("II. Les maladies auto-immunes", [
   "Le système immunitaire ne tolère plus le soi et détruit ses propres cellules.",
   "Ex : diabète de type 1 (cellules β), sclérose en plaques (myéline), polyarthrite rhumatoïde."]),
  ("III. Les déficits immunitaires : le SIDA", [
   "VIH : rétrovirus qui infecte les LT4 (et macrophages).",
   "Phases : primo-infection, phase asymptomatique (séropositivité), SIDA déclaré (chute des LT4, maladies opportunistes).",
   "Transmission : sexuelle, sanguine, mère-enfant ; prévention : préservatif, matériel stérile, dépistage ; traitement : antirétroviraux."])],
 ["Allergie : IgE + mastocytes → histamine.",
  "Auto-immunité : attaque du soi.",
  "VIH : destruction des LT4 → SIDA."],
 [("Pourquoi l’allergie ne se manifeste-t-elle pas au premier contact ?", "le premier contact sert à la sensibilisation (production d’IgE fixées sur les mastocytes)."),
  ("Pourquoi un malade du SIDA meurt-il d’infections banales ?", "la destruction des LT4 effondre ses défenses immunitaires (maladies opportunistes)."),
  ("Citer deux moyens de prévention du VIH.", "préservatif ; seringues et matériel stériles (et dépistage).")])

B("Chapitre VI : Aides au système immunitaire",
 "Après une morsure de serpent, on injecte un sérum ; pour un enfant, on fait des vaccins. Quelle différence ?",
 [("I. La vaccination (immunité active)", [
   "Injection d’un antigène rendu inoffensif (anatoxine, microbe atténué ou tué).",
   "Déclenche une réponse primaire et la formation de cellules mémoires.",
   "Lente à s’installer mais durable ; rappels nécessaires ; préventive."]),
  ("II. La sérothérapie (immunité passive)", [
   "Injection d’anticorps tout faits (sérum animal ou humain).",
   "Action immédiate mais de courte durée (pas de mémoire) ; curative (tétanos, rage, venins) ou préventive (anti-Rh).",
   "Sérovaccination : sérum + vaccin (tétanos après blessure)."]),
  ("III. Autres aides", [
   "Greffe de moelle osseuse (déficits immunitaires) ; compatibilité HLA ; immunosuppresseurs contre le rejet.",
   "Antibiotiques (bactéries) et antiviraux."])],
 ["Vaccin : actif, lent, durable, mémoire.",
  "Sérum : passif, immédiat, court.",
  "Sérovaccination : les deux."],
 [("Un blessé non vacciné risque le tétanos. Que lui injecter ? Pourquoi ?", "sérum (protection immédiate) + vaccin (protection durable) : sérovaccination."),
  ("Pourquoi faut-il des rappels de vaccin ?", "pour entretenir et renforcer la mémoire immunitaire (réponse secondaire)."),
  ("Pourquoi la protection par un sérum est-elle de courte durée ?", "les anticorps injectés sont dégradés et l’organisme n’a pas fabriqué de cellules mémoires.")])


# ---------------------------------------------------------------- رسوم الكتاب في أقسامها
def _F(t, h, page, rect, caption):
    """يضع رسم الكتاب في القسم الذي يشرحه (القسم الذي يبدأ عنوانه بـ h)؛ رسم ثانٍ للقسم نفسه يوضع في قسم «Document» بعده."""
    ks = [k for k in BOARDS if t in k]
    assert len(ks) == 1, t
    secs = BOARDS[ks[0]]
    i = [j for j, s in enumerate(secs) if s["h"].startswith(h)][0]
    f = {"page": page, "rect": list(rect), "caption": caption}
    if not secs[i].get("fig"):
        secs[i]["fig"] = f
        return
    j = i + 1
    while j < len(secs) and secs[j]["h"].startswith(("Document", "وثيقة")):
        j += 1
    ar = any("؀" <= c <= "ۿ" for c in ks[0])
    secs.insert(j, {"h": ("وثيقة : " if ar else "Document : ") + caption, "lines": [], "fig": f})


_T = "Appareil génital mâle"
_F(_T, "I.", 11, (0.16, 0.21, 0.42, 0.41), "Appareil génital de l’homme (coupe sagittale)")
_F(_T, "II.", 12, (0.20, 0.24, 0.44, 0.47), "Coupe longitudinale du testicule")
_F(_T, "II.", 12, (0.54, 0.24, 0.84, 0.47), "Coupe transversale de tubes séminifères")
_F(_T, "III.", 13, (0.12, 0.1, 0.66, 0.42), "Paroi d’un tube séminifère : de la spermatogonie au spermatozoïde")
_F(_T, "III.", 14, (0.17, 0.47, 0.84, 0.70), "Étapes et durée de la spermatogenèse (74 jours)")
_F(_T, "III.", 16, (0.46, 0.09, 0.89, 0.42), "Ultrastructure d’un spermatozoïde")
_F("Fonction endocrine du testicule", "III.", 18, (0.33, 0.63, 0.69, 0.95), "Schéma fonctionnel de la régulation du testicule")
_T = "Appareil génital femelle"
_F(_T, "I.", 19, (0.16, 0.21, 0.61, 0.42), "Appareil génital de la femme (vue de face)")
_F(_T, "II.", 20, (0.22, 0.22, 0.76, 0.45), "Coupe d’ovaire : follicules et corps jaunes")
_F(_T, "II.", 21, (0.51, 0.22, 0.87, 0.83), "La folliculogenèse chez la femme")
_F(_T, "II.", 23, (0.48, 0.06, 0.89, 0.43), "Diamètres de l’ovocyte et du follicule, nombre de cellules folliculaires")
_F(_T, "III.", 21, (0.10, 0.24, 0.51, 0.69), "Variation du nombre d’ovogonies et d’ovocytes dans les deux ovaires")
_F(_T, "III.", 22, (0.14, 0.07, 0.79, 0.45), "Les étapes de l’ovogenèse")
_F(_T, "III.", 24, (0.13, 0.49, 0.86, 0.65), "Ovocyte II émis à l’ovulation")
_T = "Les cycles sexuels"
_F(_T, "I.", 27, (0.16, 0.15, 0.83, 0.33), "Évolution des follicules au cours du cycle ovarien")
_F(_T, "I.", 28, (0.12, 0.58, 0.88, 0.90), "Follicule mûr, ovulation et jeune corps jaune")
_F(_T, "II.", 29, (0.23, 0.15, 0.77, 0.28), "Variation des taux d’œstrogènes et de progestérone au cours du cycle")
_F(_T, "III.", 29, (0.14, 0.70, 0.88, 0.92), "Évolution de la muqueuse utérine au cours du cycle")
_F(_T, "III.", 31, (0.27, 0.10, 0.74, 0.41), "Variations de la glaire cervicale")
_F(_T, "III.", 33, (0.09, 0.41, 0.9, 0.53), "Courbe de température au cours du cycle")
_T = "Régulation hormonale du cycle"
_F(_T, "I.", 34, (0.18, 0.32, 0.82, 0.65), "Relations hypothalamus–hypophyse (système porte)")
_F(_T, "I.", 37, (0.24, 0.14, 0.77, 0.38), "Neurones à GnRH et cellules gonadotropes de l’antéhypophyse")
_F(_T, "II.", 36, (0.34, 0.53, 0.9, 0.72), "Variation des taux de FSH et de LH au cours du cycle")
_F(_T, "III.", 39, (0.07, 0.04, 0.94, 0.91), "Schéma bilan de la régulation du cycle sexuel")
_T = "Chapitre I : La fécondation"
_F(_T, "II.", 40, (0.09, 0.38, 0.90, 0.82), "Les étapes de la fécondation")
_F(_T, "II.", 42, (0.09, 0.04, 0.91, 0.40), "Réaction acrosomique et réaction corticale")
_T = "Gestation, parturition"
_F(_T, "I.", 45, (0.48, 0.29, 0.9, 0.51), "Du lieu de la fécondation à la nidation")
_F(_T, "I.", 46, (0.59, 0.1, 0.87, 0.23), "Le blastocyste")
_F(_T, "II.", 45, (0.36, 0.56, 0.96, 0.93), "Le placenta : échanges entre la mère et le fœtus")
_F(_T, "II.", 47, (0.52, 0.23, 0.91, 0.49), "Hormones du corps jaune et du placenta pendant la grossesse")
_F(_T, "II.", 50, (0.6, 0.18, 0.9, 0.44), "Rôle de l’HCG et de la progestérone dans le maintien de la grossesse")
_F(_T, "III.", 50, (0.11, 0.52, 0.89, 0.78), "Déclenchement de la parturition")
_F(_T, "III.", 52, (0.15, 0.69, 0.86, 0.94), "Anatomie du sein")
_F(_T, "III.", 54, (0.46, 0.48, 0.91, 0.82), "Contrôle neuro-hormonal de la lactation")
_T = "Maîtrise de la procréation"
_F(_T, "I.", 55, (0.52, 0.17, 0.92, 0.71), "Mode d’action des pilules contraceptives")
_F(_T, "III.", 58, (0.13, 0.37, 0.87, 0.77), "Causes de la stérilité masculine et féminine")
_F(_T, "III.", 57, (0.15, 0.50, 0.85, 0.79), "Fécondation in vitro et transfert d’embryons (FIVETE)")
_F(_T, "III.", 58, (0.20, 0.04, 0.81, 0.35), "Insémination artificielle")
_T = "La fleur et la formation"
_F(_T, "I.", 89, (0.25, 0.62, 0.88, 0.87), "Coupe schématique d’une fleur")
_F(_T, "I.", 90, (0.41, 0.45, 0.92, 0.67), "Diagramme floral")
_F(_T, "II.", 91, (0.16, 0.09, 0.84, 0.47), "Coupes transversales d’une anthère jeune et d’une anthère mûre")
_F(_T, "II.", 93, (0.44, 0.59, 0.91, 0.82), "Formation des grains de pollen : méiose puis mitose")
_F(_T, "II.", 93, (0.16, 0.04, 0.85, 0.28), "Structure d’un grain de pollen bicellulaire")
_F(_T, "III.", 95, (0.23, 0.23, 0.77, 0.80), "Coupe longitudinale d’ovaire et types d’ovules")
_F(_T, "III.", 96, (0.21, 0.56, 0.80, 0.83), "Formation du sac embryonnaire")
_F(_T, "III.", 97, (0.27, 0.18, 0.67, 0.41), "Schéma du sac embryonnaire")
_T = "Pollinisation, double fécondation"
_F(_T, "I.", 98, (0.09, 0.18, 0.92, 0.37), "Autopollinisation et pollinisation croisée")
_F(_T, "II.", 99, (0.31, 0.28, 0.70, 0.47), "Germination du grain de pollen")
_F(_T, "II.", 100, (0.20, 0.24, 0.80, 0.60), "Croissance du tube pollinique et double fécondation")
_F(_T, "III.", 101, (0.16, 0.56, 0.85, 0.79), "Formation de la graine")
_T = "Germination de la graine"
_F(_T, "I.", 103, (0.20, 0.51, 0.82, 0.78), "Conditions de germination des graines")
_F(_T, "II.", 105, (0.21, 0.04, 0.80, 0.50), "Étapes de la germination d’une graine de haricot")
_F(_T, "II.", 106, (0.21, 0.23, 0.81, 0.42), "Germination épigée et germination hypogée")
_F(_T, "III.", 106, (0.22, 0.54, 0.79, 0.86), "Cycle de développement d’une angiosperme")
_F(_T, "III.", 107, (0.48, 0.07, 0.89, 0.39), "Cycle chromosomique d’une plante à fleurs")
_T = "Notions de base et monohybridisme"
_F(_T, "II.", 125, (0.1, 0.28, 0.36, 0.565), "Croisement de pois jaunes et verts : F1 et F2")
_F(_T, "II.", 128, (0.56, 0.05, 0.93, 0.40), "Croisement de souris grises et blanches : F1 et F2")
_F("Monohybridisme — codominance", "I.", 131, (0.36, 0.075, 0.65, 0.195), "Muflier : fleurs rouges × fleurs blanches → fleurs roses")
_T = "Hérédité liée au sexe"
_F(_T, "I.", 137, (0.42, 0.27, 0.91, 0.39), "Chromosomes de la drosophile femelle et mâle")
_F(_T, "I.", 138, (0.38, 0.16, 0.9, 0.46), "Segments homologues et spécifiques des chromosomes X et Y")
_F(_T, "II.", 137, (0.42, 0.44, 0.905, 0.61), "Croisement de Morgan : mâle aux yeux blancs × femelle aux yeux rouges")
_F(_T, "II.", 137, (0.33, 0.61, 0.905, 0.79), "Croisement réciproque : mâle aux yeux rouges × femelle aux yeux blancs")
_F(_T, "III.", 158, (0.33, 0.04, 0.69, 0.23), "Gène porté par Z : génotypes, gamètes et échiquier")
_T = "Dihybridisme"
_F(_T, "II.", 143, (0.35, 0.74, 0.67, 0.89), "Parents, gamètes et F1 du dihybridisme")
_F(_T, "II.", 144, (0.21, 0.06, 0.81, 0.39), "Échiquier de F2 : 9/16, 3/16, 3/16, 1/16")
_F(_T, "III.", 144, (0.19, 0.62, 0.83, 0.745), "Échiquier du test-cross : 4 phénotypes à 1/4")
_T = "Gènes liés"
_F(_T, "I.", 147, (0.09, 0.77, 0.41, 0.91), "Liaison absolue : la F1 ne produit que 2 types de gamètes")
_F(_T, "II.", 150, (0.65, 0.08, 0.92, 0.40), "Schéma d’un crossing-over")
_F(_T, "II.", 152, (0.23, 0.48, 0.78, 0.71), "Gamètes de types parentaux et de types recombinés")
_F(_T, "III.", 153, (0.26, 0.37, 0.75, 0.46), "Distance entre deux gènes sur le chromosome (15 cM)")
_T = "Génétique humaine"
_F(_T, "I.", 159, (0.19, 0.54, 0.83, 0.75), "Symboles utilisés dans les arbres généalogiques")
_F(_T, "I.", 160, (0.23, 0.58, 0.78, 0.94), "Analyse de l’ADN : électrophorèse et sonde")
_F(_T, "II.", 162, (0.47, 0.28, 0.92, 0.42), "Arbre généalogique d’une famille avec albinisme")
_F(_T, "II.", 163, (0.36, 0.315, 0.91, 0.445), "Arbre généalogique : héméralopie (allèle dominant)")
_T = "Anomalies chromosomiques"
_F(_T, "I.", 168, (0.20, 0.65, 0.81, 0.91), "Caryotypes : syndrome de Turner et syndrome de Klinefelter")
_F(_T, "II.", 168, (0.17, 0.23, 0.84, 0.50), "Non-disjonction et trisomie 21")
_F(_T, "II.", 169, (0.21, 0.08, 0.80, 0.44), "Non-disjonction des chromosomes sexuels")
_T = "Organisation du système nerveux"
_F(_T, "I.", 193, (0.16, 0.29, 0.85, 0.63), "Organisation du système nerveux cérébro-spinal et végétatif")
_F(_T, "II.", 194, (0.16, 0.41, 0.82, 0.68), "Structure de la moelle épinière (coupe transversale)")
_F(_T, "III.", 198, (0.38, 0.62, 0.90, 0.83), "Corps cellulaire d’un neurone")
_F(_T, "III.", 199, (0.34, 0.08, 0.91, 0.33), "Différents types de neurones")
_F(_T, "III.", 196, (0.21, 0.17, 0.80, 0.36), "Coupe transversale d’un nerf rachidien ; fibres amyéliniques et myélinisées")
_T = "Propriétés du tissu nerveux"
_F(_T, "I.", 200, (0.34, 0.29, 0.91, 0.55), "Expérience de Helmholtz : excitabilité et conductibilité du nerf")
_F(_T, "I.", 201, (0.27, 0.28, 0.75, 0.61), "Courbe intensité-durée : rhéobase et chronaxie")
_F(_T, "II.", 205, (0.14, 0.33, 0.88, 0.57), "Mesure de la vitesse de propagation de l’influx")
_T = "Le message nerveux"
_F(_T, "I.", 207, (0.18, 0.44, 0.83, 0.75), "Enregistrement du potentiel de repos à l’oscilloscope")
_F(_T, "I.", 208, (0.42, 0.57, 0.92, 0.75), "Canaux de fuite et pompe Na⁺/K⁺ de la membrane")
_F(_T, "II.", 210, (0.63, 0.17, 0.91, 0.29), "Phases du potentiel d’action monophasique")
_F(_T, "II.", 210, (0.24, 0.45, 0.78, 0.83), "Mouvements d’ions au cours du potentiel d’action")
_F(_T, "III.", 212, (0.08, 0.55, 0.89, 0.81), "Propagation du potentiel d’action : fibre sans myéline et fibre myélinisée")
_F(_T, "III.", 213, (0.40, 0.54, 0.90, 0.80), "Potentiel d’action composé d’un nerf")
_T = "Les synapses et l’intégration"
_F(_T, "I.", 216, (0.39, 0.32, 0.90, 0.62), "Structure d’une synapse chimique")
_F(_T, "I.", 217, (0.53, 0.17, 0.91, 0.41), "Types de synapses : axo-dendritique, axo-somatique, axo-axonique")
_F(_T, "II.", 218, (0.24, 0.09, 0.77, 0.53), "Fonctionnement d’une synapse chimique")
_F(_T, "II.", 220, (0.31, 0.68, 0.70, 0.90), "Transmission neuromusculaire (acétylcholine)")
_F(_T, "III.", 219, (0.25, 0.17, 0.77, 0.37), "Synapse excitatrice (PPSE) et synapse inhibitrice (PPSI)")
_F(_T, "III.", 219, (0.23, 0.77, 0.79, 0.89), "Sommation des PPS sur le neurone postsynaptique")
_T = "Le réflexe inné"
_F(_T, "II.", 230, (0.20, 0.16, 0.88, 0.48), "Éléments anatomiques d’un arc réflexe")
_F(_T, "III.", 224, (0.09, 0.455, 0.74, 0.925), "Sections des racines et du nerf rachidien : dégénérescence")
_F(_T, "IV.", 228, (0.49, 0.36, 0.91, 0.72), "Le fuseau neuromusculaire")
_F(_T, "IV.", 227, (0.20, 0.04, 0.81, 0.39), "Circuit nerveux du réflexe myotatique")
_F(_T, "IV.", 231, (0.17, 0.16, 0.85, 0.47), "Innervation réciproque des muscles antagonistes")
_F("Danger des psychotropes", "I.", 232, (0.21, 0.24, 0.79, 0.44), "Action de la cocaïne sur la synapse")
_T = "L’activité cardiaque et son automatisme"
_F(_T, "I.", 252, (0.1, 0.27, 0.46, 0.51), "Coupe longitudinale du cœur")
_F(_T, "I.", 253, (0.19, 0.20, 0.78, 0.49), "Structure du muscle cardiaque (fibres myocardiques)")
_F(_T, "II.", 256, (0.13, 0.72, 0.88, 0.91), "Les phases du cycle cardiaque")
_F(_T, "II.", 255, (0.31, 0.74, 0.70, 0.95), "Cardiogramme et électrocardiogramme superposés")
_F(_T, "III.", 262, (0.08, 0.04, 0.49, 0.24), "Le tissu nodal du cœur")
_F(_T, "III.", 258, (0.40, 0.13, 0.88, 0.51), "Cœur isolé et perfusé : il continue à battre")
_F("Adaptation de l’activité cardiaque", "I.", 262, (0.17, 0.46, 0.84, 0.83), "Innervation extrinsèque du cœur (nerfs X et sympathiques)")
_T = "La pression artérielle et sa régulation"
_F(_T, "I.", 266, (0.09, 0.57, 0.62, 0.74), "Mesure directe de la pression artérielle chez le chien")
_F(_T, "I.", 267, (0.13, 0.21, 0.88, 0.46), "Variations de la pression artérielle")
_F(_T, "II.", 272, (0.10, 0.29, 0.91, 0.75), "Réflexe correcteur de l’hypertension")
_F(_T, "II.", 274, (0.10, 0.40, 0.91, 0.85), "Réflexe correcteur de l’hypotension")
_T = "Régulation hormonale de la pression"
_F(_T, "I.", 277, (0.28, 0.08, 0.73, 0.30), "Régulation hormonale de la pression artérielle (rénine-angiotensine)")
_F(_T, "I.", 278, (0.19, 0.56, 0.79, 0.89), "Intervention des hormones dans la régulation de la pression artérielle")
_F(_T, "II.", 276, (0.17, 0.66, 0.85, 0.91), "Hormones, origine et effets sur la pression artérielle")
_T = "La réponse immunitaire spécifique"
_F(_T, "I.", 294, (0.31, 0.29, 0.66, 0.60), "Injections d’anatoxine tétanique et transferts chez des souris")
_F(_T, "II.", 297, (0.32, 0.04, 0.69, 0.37), "Structure d’un anticorps (IgG)")
_F(_T, "II.", 298, (0.14, 0.09, 0.45, 0.35), "Antigène et déterminants antigéniques")
_F(_T, "II.", 296, (0.45, 0.49, 0.91, 0.75), "Électrophorèse des protéines du sérum : les gammaglobulines")
_T = "Déroulement de la réponse immunitaire"
_F(_T, "I.", 301, (0.14, 0.15, 0.84, 0.70), "Bilan de la réponse immunitaire spécifique")
_F(_T, "I.", 302, (0.14, 0.14, 0.86, 0.41), "Reconnaissance et présentation de l’antigène")
_F(_T, "II.", 303, (0.08, 0.29, 0.91, 0.53), "Amplification et différenciation des lymphocytes")
_F(_T, "II.", 302, (0.41, 0.74, 0.86, 0.955), "Plasmocyte : cellule sécrétrice d’anticorps")
_F(_T, "III.", 303, (0.47, 0.59, 0.91, 0.92), "Agglutination des antigènes par les anticorps (complexes immuns)")
_F(_T, "III.", 304, (0.35, 0.26, 0.92, 0.5), "Destruction d’une cellule infectée par un lymphocyte T cytotoxique")
_F(_T, "III.", 305, (0.08, 0.18, 0.90, 0.42), "Réponse primaire et réponse secondaire")
_T = "Dysfonctionnements du système immunitaire"
_F(_T, "I.", 307, (0.10, 0.22, 0.89, 0.44), "Mécanisme de l’hypersensibilité immédiate (allergie)")
_F(_T, "III.", 310, (0.13, 0.22, 0.90, 0.60), "Structure du VIH")
_F(_T, "III.", 311, (0.21, 0.04, 0.81, 0.62), "Cycle de multiplication du VIH")
_F(_T, "III.", 311, (0.30, 0.77, 0.71, 0.95), "Évolution de l’infection par le VIH")
