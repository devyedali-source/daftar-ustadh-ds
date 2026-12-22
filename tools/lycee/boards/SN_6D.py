# سبورة كاملة لكل درس من كتاب علوم الطبيعة 6D
BOARDS = {}

BOARDS["Chapitre I : Localisation de l’information génétique"] = [
 {"h": "Situation de départ", "lines": ["Un enfant ressemble à ses parents. Dans quelle partie de la cellule se trouve l’information qui détermine les caractères héréditaires ?"]},
 {"h": "I. Expériences de mérotomie (amibe)", "lines": [
  "On coupe une amibe en deux : le fragment nucléé régénère la partie manquante, se nourrit et se divise ; le fragment anucléé survit quelques jours puis meurt.",
  "Greffe d’un noyau de la même espèce dans une amibe énucléée : survie et division ; noyau d’une autre espèce : survie courte, pas de division.",
  "Conclusion : le noyau est indispensable à la vie et à la reproduction de la cellule."]},
 {"h": "II. Expériences sur l’acétabulaire", "lines": [
  "Algue unicellulaire géante : rhizoïde (avec le noyau), pied, chapeau.",
  "Seul le fragment contenant le rhizoïde (noyau) survit et régénère l’algue entière.",
  "Greffe croisée : un noyau d’A. mediterranea (chapeau lisse) placé dans A. crenulata (chapeau crénelé) donne, après régénération, un chapeau lisse.",
  "La forme du chapeau dépend de l’espèce qui a fourni le noyau."]},
 {"h": "III. Transfert de noyau (Gurdon)", "lines": [
  "Un noyau de cellule intestinale de têtard (grenouille albinos) est transplanté dans un ovule énucléé (grenouille sauvage) : on obtient une grenouille albinos, identique au donneur du noyau.",
  "Le noyau d’une cellule différenciée contient toute l’information génétique de l’individu (principe du clonage)."]},
 {"h": "À retenir", "lines": [
  "L’information génétique est localisée dans le noyau.",
  "Le noyau commande la vie, la division et les caractères de la cellule."]},
 {"h": "Application 1", "lines": [
  "Un fragment d’amibe sans noyau meurt après quelques jours. Pourquoi ne meurt-il pas immédiatement ?",
  "Solution : son cytoplasme contient encore des réserves et des molécules (ARN, enzymes) fabriquées sous le contrôle du noyau, qui s’épuisent."]},
 {"h": "Application 2", "lines": [
  "On greffe un noyau d’A. crenulata dans un rhizoïde énucléé d’A. mediterranea. Quel chapeau se forme ? Que montre l’expérience ?",
  "Solution : un chapeau crénelé ; la forme du chapeau est commandée par le noyau."]},
 {"h": "Application 3", "lines": [
  "Dans l’expérience de Gurdon, pourquoi utiliser deux grenouilles de couleurs différentes ?",
  "Solution : la couleur sert de marqueur : elle prouve que la grenouille obtenue a les caractères du donneur du noyau et non de la donneuse de l’ovule."]},
]

BOARDS["Chapitre I : Chromosomes, caryotype et ADN"] = [
 {"h": "Situation de départ", "lines": ["Le noyau contient l’information génétique. Quelle molécule la porte et comment est-elle organisée ?"]},
 {"h": "I. Chromosomes et caryotype", "lines": [
  "Pendant la division, la chromatine se condense en chromosomes visibles (deux chromatides réunies par un centromère).",
  "Caryotype : photographie ou dessin des chromosomes d’une cellule classés par paires selon la taille et la position du centromère.",
  "Homme : 46 chromosomes = 22 paires d’autosomes + 1 paire de chromosomes sexuels (XX femme, XY homme).",
  "Cellule diploïde : 2n chromosomes (paires d’homologues) ; gamète haploïde : n chromosomes."]},
 {"h": "II. L’ADN, support de l’information", "lines": [
  "Le vert de méthyle colore l’ADN : il est localisé dans le noyau.",
  "Transformation bactérienne (Griffith, Avery) : des pneumocoques R (non virulents) vivants + S tués deviennent S virulents ; seul l’ADN des S (pas les protéines, pas l’ARN) transmet ce caractère.",
  "L’ADN est le support de l’information génétique."]},
 {"h": "III. Structure de l’ADN", "lines": [
  "Polymère de nucléotides : phosphate + désoxyribose + base azotée (A, T, G, C).",
  "Double hélice (Watson et Crick, 1953) : deux brins antiparallèles complémentaires reliés par leurs bases : A–T (2 liaisons H), G–C (3 liaisons H).",
  "Chargaff : A = T et G = C ; (A + G)/(T + C) = 1.",
  "La séquence des bases constitue le message génétique ; un gène est un segment d’ADN."]},
 {"h": "IV. Réplication de l’ADN", "lines": [
  "En phase S de l’interphase, l’ADN se duplique : les deux brins se séparent et chacun sert de modèle (ADN polymérase).",
  "Réplication semi-conservative (Meselson et Stahl) : chaque molécule fille contient un brin ancien et un brin nouveau."]},
 {"h": "À retenir", "lines": [
  "Homme : 2n = 46 (44 autosomes + XX ou XY).",
  "ADN : double hélice, A–T et G–C.",
  "Réplication semi-conservative en phase S."]},
 {"h": "Application 1", "lines": [
  "Un brin d’ADN a la séquence ATGCCGTA. Écrire le brin complémentaire.",
  "Solution : TACGGCAT."]},
 {"h": "Application 2", "lines": [
  "Un ADN contient 30 % d’adénine. Calculer les pourcentages de T, G et C.",
  "Solution : T = 30 % ; G + C = 40 % ⇒ G = C = 20 %."]},
 {"h": "Application 3", "lines": [
  "Des bactéries R reçoivent l’extrait de S tuées traité par une ADNase : elles restent R. Conclusion ?",
  "Solution : l’ADN détruit ne transforme plus : c’est l’ADN qui porte l’information du caractère « capsule »."]},
]

BOARDS["Chapitre I : Expression de l’information génétique — ARN et code génétique"] = [
 {"h": "Situation de départ", "lines": ["L’ADN reste dans le noyau, mais les protéines sont fabriquées dans le cytoplasme. Comment l’information passe-t-elle de l’un à l’autre ?"]},
 {"h": "I. Gène, protéine et phénotype", "lines": [
  "Le phénotype dépend des protéines (enzymes, hormones, protéines de structure).",
  "Une protéine est une chaîne d’acides aminés dont l’ordre est codé par un gène.",
  "Ex : drépanocytose : un acide aminé changé dans l’hémoglobine → globules rouges en faucille."]},
 {"h": "II. Les ARN", "lines": [
  "Nucléotides à ribose ; base U (uracile) à la place de T ; un seul brin ; plus courts ; surtout dans le cytoplasme.",
  "ARN messager (ARNm) : copie d’un gène, porte l’information vers les ribosomes.",
  "ARN de transfert (ARNt) : porte un acide aminé et un anticodon.",
  "ARN ribosomique (ARNr) : constituant des ribosomes."]},
 {"h": "III. Le code génétique", "lines": [
  "Correspondance entre un codon (triplet de nucléotides de l’ARNm) et un acide aminé.",
  "4³ = 64 codons pour 20 acides aminés : le code est redondant (plusieurs codons pour un même acide aminé).",
  "AUG : codon initiateur (méthionine) ; UAA, UAG, UGA : codons stop (non-sens).",
  "Le code est universel (le même chez presque tous les êtres vivants) et non chevauchant."]},
 {"h": "À retenir", "lines": [
  "Gène (ADN) → ARNm → protéine → phénotype.",
  "Codon = 3 nucléotides = 1 acide aminé.",
  "Code redondant, universel ; AUG début, UAA/UAG/UGA stop."]},
 {"h": "Application 1", "lines": [
  "Comparer ADN et ARN (sucre, bases, nombre de brins, localisation).",
  "Solution : ADN : désoxyribose, A T G C, deux brins, noyau ; ARN : ribose, A U G C, un brin, noyau et cytoplasme."]},
 {"h": "Application 2", "lines": [
  "Un ARNm compte 300 nucléotides entre AUG et le codon stop (exclu). Combien d’acides aminés dans la protéine ?",
  "Solution : 300/3 = 100 codons ⇒ 100 acides aminés (dont la méthionine initiale)."]},
 {"h": "Application 3", "lines": [
  "Pourquoi un gène humain peut-il être exprimé par une bactérie ?",
  "Solution : le code génétique est universel : la bactérie lit les codons de la même façon."]},
]

BOARDS["Chapitre I : Biosynthèse des protéines — transcription et traduction"] = [
 {"h": "Situation de départ", "lines": ["Une cellule du pancréas fabrique de l’insuline à partir de l’information d’un gène. Quelles sont les étapes de cette fabrication ?"]},
 {"h": "I. La transcription (noyau)", "lines": [
  "L’ARN polymérase se fixe au promoteur du gène et ouvre la double hélice.",
  "Elle assemble des ribonucléotides complémentaires du brin transcrit (A→U, T→A, G→C, C→G).",
  "Le pré-ARNm subit une maturation : épissage (élimination des introns, assemblage des exons).",
  "L’ARNm mature sort du noyau par les pores nucléaires."]},
 {"h": "II. La traduction (cytoplasme)", "lines": [
  "Lieu : ribosomes (souvent groupés en polysomes) ; nécessite ARNm, ARNt chargés, acides aminés, enzymes, ATP.",
  "Initiation : le ribosome s’assemble sur l’ARNm au codon AUG ; l’ARNt-méthionine s’y fixe.",
  "Élongation : un ARNt dont l’anticodon est complémentaire du codon suivant apporte son acide aminé ; une liaison peptidique se forme ; le ribosome avance d’un codon.",
  "Terminaison : au codon stop, la chaîne est libérée et le ribosome se dissocie."]},
 {"h": "À retenir", "lines": [
  "Transcription : ADN → ARNm (noyau, ARN polymérase).",
  "Traduction : ARNm → protéine (ribosomes, ARNt).",
  "Anticodon de l’ARNt complémentaire du codon de l’ARNm."]},
 {"h": "Application 1", "lines": [
  "Brin transcrit de l’ADN : TAC CAA GGT ATT. Écrire l’ARNm.",
  "Solution : AUG GUU CCA UAA."]},
 {"h": "Application 2", "lines": [
  "Traduire cet ARNm (AUG = Met, GUU = Val, CCA = Pro, UAA = stop).",
  "Solution : Met – Val – Pro (UAA arrête la traduction)."]},
 {"h": "Application 3", "lines": [
  "Donner les anticodons des ARNt qui lisent les codons GUU et CCA.",
  "Solution : CAA et GGU."]},
]

BOARDS["Chapitre I : Les mutations"] = [
 {"h": "Situation de départ", "lines": ["Chez un drépanocytaire, un seul nucléotide est différent dans le gène de l’hémoglobine. Comment un si petit changement peut-il provoquer une maladie ?"]},
 {"h": "I. Définition", "lines": [
  "Mutation : modification accidentelle, rare et héréditaire de la séquence des nucléotides de l’ADN.",
  "Elle crée un nouvel allèle et peut modifier la protéine (structure, forme, fonction).",
  "Agents mutagènes : rayons UV, X, radioactivité, certaines substances chimiques."]},
 {"h": "II. Types de mutations ponctuelles", "lines": [
  "Substitution : un nucléotide est remplacé par un autre.",
  "Délétion : perte d’un nucléotide ; insertion (addition) : ajout d’un nucléotide : décalage du cadre de lecture.",
  "Inversion : retournement d’une séquence."]},
 {"h": "III. Conséquences", "lines": [
  "Silencieuse : le nouveau codon code le même acide aminé (redondance du code).",
  "Faux-sens : un acide aminé différent (ex. drépanocytose : Glu → Val).",
  "Non-sens : apparition d’un codon stop : protéine raccourcie.",
  "Décalage du cadre : tous les acides aminés suivants changent.",
  "Les mutations des cellules germinales sont transmises à la descendance."]},
 {"h": "À retenir", "lines": [
  "Mutation : changement de séquence d’ADN → nouvel allèle.",
  "Substitution, délétion, insertion.",
  "Silencieuse, faux-sens, non-sens, décalage."]},
 {"h": "Application 1", "lines": [
  "ARNm normal : GAG (Glu) ; ARNm muté : GUG (Val). Type de mutation et conséquence ?",
  "Solution : substitution A → U (faux-sens) : Glu remplacé par Val : hémoglobine S (drépanocytose)."]},
 {"h": "Application 2", "lines": [
  "Le codon UAC (Tyr) devient UAA. Conséquence ?",
  "Solution : mutation non-sens : UAA est un codon stop : protéine raccourcie, souvent non fonctionnelle."]},
 {"h": "Application 3", "lines": [
  "Le codon CUU (Leu) devient CUC (Leu). Conséquence ?",
  "Solution : mutation silencieuse : même acide aminé grâce à la redondance du code."]},
]

BOARDS["Chapitre I : Transfert de gènes — le génie génétique"] = [
 {"h": "Situation de départ", "lines": ["Les diabétiques sont traités avec de l’insuline humaine fabriquée par des bactéries. Comment fait-on produire une protéine humaine à une bactérie ?"]},
 {"h": "I. Principe", "lines": [
  "Génie génétique : techniques permettant d’isoler, couper, coller, cloner et transférer des gènes.",
  "Possible car l’ADN et le code génétique sont universels.",
  "Transgénèse : introduction d’un gène étranger ; on obtient un OGM (organisme génétiquement modifié)."]},
 {"h": "II. Les outils", "lines": [
  "Enzymes de restriction : coupent l’ADN au niveau de séquences précises (EcoRI : G^AATTC) en donnant des extrémités cohésives.",
  "ADN ligase : soude les fragments d’ADN (consomme de l’ATP).",
  "Transcriptase inverse : fabrique un ADN complémentaire (ADNc) à partir d’un ARNm (gène sans introns).",
  "Vecteurs : plasmides (petits ADN circulaires bactériens) ou virus."]},
 {"h": "III. Étapes du transfert", "lines": [
  "1) Isoler le gène (enzyme de restriction ou ADNc).",
  "2) Couper le plasmide par la même enzyme et y insérer le gène avec la ligase : plasmide recombiné.",
  "3) Introduire le plasmide dans la bactérie (transformation).",
  "4) Sélectionner les bactéries transformées (gène de résistance à un antibiotique) et les cultiver : elles produisent la protéine."]},
 {"h": "IV. Applications et risques", "lines": [
  "Médicaments (insuline, hormone de croissance, vaccins), plantes résistantes (maïs Bt), thérapie génique.",
  "Risques : dissémination de gènes, effets sur la santé et l’environnement : nécessité d’une réglementation."]},
 {"h": "À retenir", "lines": [
  "Enzyme de restriction (couper), ligase (coller), plasmide (vecteur).",
  "Transgénèse → OGM."]},
 {"h": "Application 1", "lines": [
  "Pourquoi utilise-t-on la même enzyme de restriction pour couper le gène et le plasmide ?",
  "Solution : pour obtenir des extrémités cohésives complémentaires qui s’assemblent."]},
 {"h": "Application 2", "lines": [
  "Pourquoi insère-t-on dans une bactérie l’ADNc de l’insuline plutôt que le gène humain ?",
  "Solution : la bactérie ne sait pas éliminer les introns ; l’ADNc, obtenu à partir de l’ARNm mature, n’en contient pas."]},
 {"h": "Application 3", "lines": [
  "Le plasmide porte un gène de résistance à l’ampicilline. À quoi sert-il ?",
  "Solution : sur un milieu avec ampicilline, seules les bactéries ayant reçu le plasmide survivent : sélection des bactéries transformées."]},
]

BOARDS["Chapitre I : La mitose et le cycle cellulaire"] = [
 {"h": "Situation de départ", "lines": ["Nous provenons d’une seule cellule, l’œuf, et notre corps contient des milliards de cellules ayant les mêmes chromosomes. Comment ?"]},
 {"h": "I. Les phases de la mitose", "lines": [
  "Prophase : la chromatine se condense en chromosomes à deux chromatides ; l’enveloppe nucléaire et le nucléole disparaissent ; le fuseau se forme.",
  "Métaphase : chromosomes très condensés alignés sur la plaque équatoriale (moment idéal pour le caryotype).",
  "Anaphase : les centromères se clivent ; les chromatides sœurs migrent vers les pôles opposés.",
  "Télophase : décondensation, réapparition des noyaux, disparition du fuseau, division du cytoplasme (cytodiérèse).",
  "Cellule animale : étranglement ; cellule végétale : formation d’une paroi (phragmoplaste)."]},
 {"h": "II. Le cycle cellulaire", "lines": [
  "Cycle = interphase + mitose.",
  "Interphase : G1 (croissance), S (réplication de l’ADN), G2 (préparation de la division).",
  "Quantité d’ADN : q en G1 → 2q après S → q dans chaque cellule fille."]},
 {"h": "III. Rôle", "lines": [
  "Division conforme : deux cellules filles identiques entre elles et à la cellule mère (même nombre de chromosomes, même information).",
  "Assure la croissance, le renouvellement des tissus et la réparation."]},
 {"h": "À retenir", "lines": [
  "Prophase, métaphase, anaphase, télophase.",
  "Phase S : réplication ; ADN q → 2q → q.",
  "Mitose : conservation de l’information génétique."]},
 {"h": "Application 1", "lines": [
  "Une cellule à 2n = 8 entre en mitose. Nombre de chromosomes et de chromatides en métaphase et dans chaque cellule fille ?",
  "Solution : métaphase : 8 chromosomes, 16 chromatides ; cellule fille : 8 chromosomes à une chromatide."]},
 {"h": "Application 2", "lines": [
  "La quantité d’ADN d’une cellule passe de 6 pg à 12 pg puis revient à 6 pg. Expliquer.",
  "Solution : doublement en phase S (réplication), puis partage égal entre les deux cellules filles lors de la mitose."]},
 {"h": "Application 3", "lines": [
  "Dans une racine d’oignon, on observe des chromosomes alignés au centre de la cellule. Quelle phase ?",
  "Solution : la métaphase."]},
]

BOARDS["Chapitre I : La méiose et le brassage génétique"] = [
 {"h": "Situation de départ", "lines": ["Les cellules du corps ont 46 chromosomes, l’œuf aussi. Comment les gamètes n’en ont-ils que 23, et pourquoi frères et sœurs sont-ils différents ?"]},
 {"h": "I. La méiose", "lines": [
  "Deux divisions successives précédées d’une seule réplication : une cellule 2n → quatre cellules n.",
  "Division I (réductionnelle) : prophase I : appariement des homologues en bivalents (tétrades), chiasmas ; métaphase I : bivalents de part et d’autre de la plaque équatoriale ; anaphase I : séparation des homologues ; télophase I : deux cellules à n chromosomes à deux chromatides.",
  "Division II (équationnelle) : comme une mitose : séparation des chromatides : quatre cellules à n chromosomes à une chromatide."]},
 {"h": "II. Le brassage génétique", "lines": [
  "Brassage interchromosomique (anaphase I) : répartition au hasard des chromosomes homologues : 2ⁿ combinaisons (2²³ chez l’Homme).",
  "Brassage intrachromosomique (prophase I) : crossing-over au niveau des chiasmas : échange de portions de chromatides entre homologues.",
  "Résultat : gamètes génétiquement différents."]},
 {"h": "III. Comparaison mitose / méiose", "lines": [
  "Mitose : 1 division, 2 cellules 2n identiques, pas d’appariement.",
  "Méiose : 2 divisions, 4 cellules n différentes, appariement et crossing-over."]},
 {"h": "À retenir", "lines": [
  "Méiose : 2n → n ; division I réductionnelle, II équationnelle.",
  "Brassages inter- et intrachromosomique ⇒ diversité des gamètes."]},
 {"h": "Application 1", "lines": [
  "Combien de types de gamètes une cellule à 2n = 6 peut-elle produire par le seul brassage interchromosomique ?",
  "Solution : 2³ = 8."]},
 {"h": "Application 2", "lines": [
  "Pour 2n = 4, donner le nombre de chromosomes et de chromatides en métaphase I et en fin de méiose.",
  "Solution : métaphase I : 4 chromosomes (2 bivalents), 8 chromatides ; fin : 2 chromosomes à une chromatide par cellule."]},
 {"h": "Application 3", "lines": [
  "Quelle phase de la méiose rend la division « réductionnelle » ? Pourquoi ?",
  "Solution : l’anaphase I, car les chromosomes homologues se séparent : chaque cellule n’en reçoit qu’un de chaque paire."]},
]

BOARDS["Chapitre I : La fécondation"] = [
 {"h": "Situation de départ", "lines": ["Chez l’oursin, des millions de spermatozoïdes entourent l’ovule, mais un seul y pénètre. Comment la fécondation se déroule-t-elle ?"]},
 {"h": "I. Les étapes (oursin, fécondation externe)", "lines": [
  "Attraction : l’ovule libère des substances (fertilisines) : chimiotactisme positif.",
  "Réaction acrosomique : l’acrosome libère des enzymes qui digèrent les enveloppes de l’ovule.",
  "Pénétration d’un seul spermatozoïde (cône de fécondation).",
  "Activation de l’ovule : formation de la membrane de fécondation qui empêche la polyspermie.",
  "Caryogamie : fusion des pronucléi mâle et femelle → cellule-œuf (zygote)."]},
 {"h": "II. Conséquences", "lines": [
  "Rétablissement de la diploïdie : n + n = 2n (n chromosomes paternels, n maternels).",
  "Détermination du sexe : spermatozoïde X → XX (fille) ; spermatozoïde Y → XY (garçon).",
  "Brassage : union au hasard des gamètes ⇒ œuf unique."]},
 {"h": "À retenir", "lines": [
  "Fécondation : union d’un gamète mâle et d’un gamète femelle → zygote 2n.",
  "Membrane de fécondation : empêche la polyspermie.",
  "Le spermatozoïde détermine le sexe."]},
 {"h": "Application 1", "lines": [
  "Pourquoi la fécondation est-elle dite « externe » chez l’oursin ?",
  "Solution : les gamètes sont libérés dans l’eau de mer où se fait la rencontre."]},
 {"h": "Application 2", "lines": [
  "Quelle est la probabilité qu’un enfant soit un garçon ? Justifier.",
  "Solution : 1/2 : l’homme produit autant de spermatozoïdes X que Y ; l’ovule porte toujours X."]},
 {"h": "Application 3", "lines": [
  "Un ovule de chromosomes n = 23 est fécondé. Combien de chromosomes a le zygote ? D’où viennent-ils ?",
  "Solution : 46 : 23 du père (spermatozoïde) et 23 de la mère (ovule)."]},
]

BOARDS["Chapitre I : Cycles de développement et cycles chromosomiques"] = [
 {"h": "Situation de départ", "lines": ["Chez l’Homme, l’individu est diploïde ; chez certaines algues, il est haploïde. Comment représenter ces différences ?"]},
 {"h": "I. Alternance méiose – fécondation", "lines": [
  "La méiose fait passer de 2n à n ; la fécondation rétablit 2n : le nombre de chromosomes de l’espèce reste constant.",
  "Haplophase : phase à n chromosomes ; diplophase : phase à 2n."]},
 {"h": "II. Les trois types de cycles", "lines": [
  "Cycle diplophasique : l’individu est diploïde, seuls les gamètes sont haploïdes ; méiose juste avant la fécondation (Homme, animaux, Fucus).",
  "Cycle haplophasique : l’individu est haploïde, seul le zygote est diploïde ; méiose juste après la fécondation (Spirogyre, conjugaison).",
  "Cycle haplo-diplophasique : alternance d’un sporophyte (2n) et d’un gamétophyte (n) (fougère, mousses, plantes à fleurs)."]},
 {"h": "III. Représentation", "lines": [
  "On dessine un cycle avec deux arcs : haplophase (n) et diplophase (2n), séparés par la fécondation et la méiose."]},
 {"h": "À retenir", "lines": [
  "Méiose : 2n → n ; fécondation : n → 2n.",
  "Diplophasique (Homme), haplophasique (Spirogyre), haplo-diplophasique (fougère)."]},
 {"h": "Application 1", "lines": [
  "Chez la Spirogyre, la méiose suit immédiatement la formation du zygote. Type de cycle ?",
  "Solution : cycle haplophasique (seul le zygote est diploïde)."]},
 {"h": "Application 2", "lines": [
  "Chez la fougère, la plante feuillée est 2n et le prothalle est n. Type de cycle ?",
  "Solution : cycle haplo-diplophasique (deux générations : sporophyte 2n, gamétophyte n)."]},
 {"h": "Application 3", "lines": [
  "Représenter le cycle de l’Homme en indiquant méiose, fécondation, haplophase et diplophase.",
  "Solution : individu 2n → méiose → gamètes n (haplophase courte) → fécondation → zygote 2n → individu 2n (diplophase longue)."]},
]

BOARDS["Chapitre II : La glycémie — définitions et rôle du foie"] = [
 {"h": "Situation de départ", "lines": ["Nous mangeons quelques fois par jour, mais nos cellules consomment du glucose en permanence. Pourquoi le taux de glucose du sang reste-t-il presque constant ?"]},
 {"h": "I. La glycémie", "lines": [
  "Glycémie : taux de glucose dans le plasma ; normale ≈ 1 g/L (5,5 mmol/L).",
  "À jeun ≤ 1,1 g/L ; 2 h après un repas < 1,4 g/L ; pas de glucose dans l’urine (glycosurie nulle).",
  "Elle varie peu (0,65 à 1,2 g/L) : elle est régulée.",
  "Hyperglycémie : glycémie trop élevée ; hypoglycémie : trop basse (malaise, coma)."]},
 {"h": "II. Rôle du foie", "lines": [
  "Expérience du foie lavé (Claude Bernard) : un foie lavé ne contient plus de sucre, mais quelques heures plus tard il en contient de nouveau : il a transformé une réserve, le glycogène, en glucose.",
  "Après ablation du foie, la glycémie d’un chien à jeun chute (coma puis mort) ; une perfusion de glucose le maintient en vie.",
  "Le sang de la veine sus-hépatique est plus riche en glucose que celui de la veine porte pendant le jeûne : le foie libère du glucose.",
  "Glycogénogenèse : glucose → glycogène (après un repas) ; glycogénolyse : glycogène → glucose (jeûne) ; néoglucogenèse : fabrication de glucose à partir d’acides aminés, glycérol, lactate."]},
 {"h": "À retenir", "lines": [
  "Glycémie normale ≈ 1 g/L.",
  "Le foie stocke le glucose (glycogène) et le libère à la demande."]},
 {"h": "Application 1", "lines": [
  "Convertir 0,9 g/L de glucose en mmol/L (M = 180 g/mol).",
  "Solution : 0,9/180 = 0,005 mol/L = 5 mmol/L."]},
 {"h": "Application 2", "lines": [
  "Pourquoi le foie lavé contient-il de nouveau du sucre quelques heures plus tard ?",
  "Solution : le glycogène qu’il contenait a été hydrolysé en glucose (glycogénolyse)."]},
 {"h": "Application 3", "lines": [
  "Chez un chien à jeun, comparer la glycémie de la veine porte et celle de la veine sus-hépatique. Conclusion ?",
  "Solution : plus élevée dans la veine sus-hépatique : le foie libère du glucose dans le sang."]},
]

BOARDS["Chapitre II : Le pancréas, les hormones et le rein"] = [
 {"h": "Situation de départ", "lines": ["En 1889, on retire le pancréas d’un chien pour étudier la digestion ; on découvre par hasard qu’il devient diabétique. Pourquoi ?"]},
 {"h": "I. Double fonction du pancréas", "lines": [
  "Ablation totale : troubles digestifs + hyperglycémie et glycosurie (diabète).",
  "Ligature du canal pancréatique : seulement troubles digestifs (les acini dégénèrent, les îlots restent) : pas de diabète.",
  "Greffe de pancréas sous la peau du cou d’un chien sans pancréas : glycémie normale : le pancréas agit par voie sanguine.",
  "Fonction exocrine : acini → suc pancréatique (digestion) ; fonction endocrine : îlots de Langerhans → hormones dans le sang."]},
 {"h": "II. Les hormones pancréatiques", "lines": [
  "Cellules β → insuline : hormone hypoglycémiante (stockage du glucose en glycogène, entrée du glucose dans les cellules, lipogenèse).",
  "Cellules α → glucagon : hormone hyperglycémiante (glycogénolyse hépatique, néoglucogenèse).",
  "Autres hormones hyperglycémiantes : adrénaline, cortisol."]},
 {"h": "III. Rôle du rein", "lines": [
  "Le glucose filtré est réabsorbé en totalité tant que la glycémie est inférieure au seuil rénal (≈ 1,8 g/L).",
  "Au-delà, le glucose passe dans l’urine (glycosurie), avec une grande quantité d’eau (polyurie)."]},
 {"h": "À retenir", "lines": [
  "Pancréas exocrine (acini) et endocrine (îlots de Langerhans).",
  "Insuline (β) hypoglycémiante ; glucagon (α) hyperglycémiant.",
  "Seuil rénal du glucose ≈ 1,8 g/L."]},
 {"h": "Application 1", "lines": [
  "Pourquoi la ligature du canal pancréatique ne provoque-t-elle pas de diabète ?",
  "Solution : les îlots de Langerhans restent intacts et déversent toujours l’insuline dans le sang."]},
 {"h": "Application 2", "lines": [
  "Une personne a une glycémie de 2,5 g/L. Y aura-t-il du glucose dans ses urines ?",
  "Solution : oui, la glycémie dépasse le seuil rénal (≈ 1,8 g/L)."]},
 {"h": "Application 3", "lines": [
  "Que montre l’expérience de la greffe de pancréas au cou ?",
  "Solution : le pancréas agit par une substance transportée par le sang (hormone), sans connexion nerveuse ni canal."]},
]

BOARDS["Chapitre II : Régulation de la glycémie et diabète"] = [
 {"h": "Situation de départ", "lines": ["Après un repas sucré, la glycémie monte puis revient à 1 g/L en moins de 3 heures. Quel système assure ce retour ?"]},
 {"h": "I. Système de régulation", "lines": [
  "Valeur de consigne : ≈ 1 g/L.",
  "Capteurs : cellules α et β des îlots de Langerhans qui détectent les variations de la glycémie.",
  "Messagers : insuline et glucagon (hormones).",
  "Effecteurs : foie, muscles, tissu adipeux."]},
 {"h": "II. Correction d’une hyperglycémie (après repas)", "lines": [
  "Sécrétion d’insuline ↑, glucagon ↓.",
  "Foie et muscles : glucose → glycogène ; tissu adipeux : glucose → triglycérides (lipogenèse) ; utilisation accrue du glucose par les cellules.",
  "La glycémie revient à 1 g/L."]},
 {"h": "III. Correction d’une hypoglycémie (jeûne, effort)", "lines": [
  "Sécrétion de glucagon ↑, insuline ↓.",
  "Glycogénolyse hépatique, lipolyse, néoglucogenèse.",
  "La glycémie remonte à 1 g/L."]},
 {"h": "IV. Le diabète sucré", "lines": [
  "Hyperglycémie chronique : glycémie à jeun ≥ 1,26 g/L à deux reprises.",
  "Type 1 (insulino-dépendant) : destruction des cellules β (maladie auto-immune), jeune âge ; soif, polyurie, glycosurie, amaigrissement ; traitement : injections d’insuline.",
  "Type 2 (non insulino-dépendant) : cellules cibles peu sensibles à l’insuline, adulte souvent en surpoids ; traitement : régime, activité physique, médicaments.",
  "Complications : reins, yeux, nerfs, cœur et vaisseaux."]},
 {"h": "À retenir", "lines": [
  "Hyperglycémie → insuline → stockage ; hypoglycémie → glucagon → libération.",
  "Diabète type 1 : manque d’insuline ; type 2 : résistance à l’insuline."]},
 {"h": "Application 1", "lines": [
  "Après un repas, l’insulinémie augmente. Expliquer son effet sur le foie.",
  "Solution : l’insuline stimule la glycogénogenèse : le foie stocke le glucose en glycogène, la glycémie baisse."]},
 {"h": "Application 2", "lines": [
  "Un sportif en effort prolongé : comment sa glycémie est-elle maintenue ?",
  "Solution : le glucagon (et l’adrénaline) augmente : glycogénolyse hépatique, puis lipolyse et néoglucogenèse."]},
 {"h": "Application 3", "lines": [
  "Un patient a une glycémie à jeun de 1,8 g/L et une insulinémie très basse. Type de diabète et traitement ?",
  "Solution : diabète de type 1 (manque d’insuline) ; traitement par injections d’insuline."]},
]

BOARDS["Chapitre III : Immunologie — soi, non-soi et anticorps"] = [
 {"h": "Situation de départ", "lines": ["Une greffe de peau entre deux personnes non apparentées est rejetée, mais pas entre vrais jumeaux. Comment l’organisme reconnaît-il ce qui lui appartient ?"]},
 {"h": "I. Soi et non-soi", "lines": [
  "Soi : ensemble des molécules propres à l’individu, en particulier les marqueurs du CMH (HLA chez l’Homme) présents sur ses cellules, et les marqueurs des groupes sanguins (A, B, Rh).",
  "Non-soi : tout ce qui est étranger : virus, bactéries, champignons, parasites, cellules greffées, cellules cancéreuses.",
  "Antigène : molécule reconnue comme non-soi, qui déclenche une réponse immunitaire."]},
 {"h": "II. Deux types d’immunité", "lines": [
  "Immunité innée (non spécifique) : barrières naturelles, inflammation, phagocytose ; immédiate.",
  "Immunité acquise (spécifique) : lymphocytes B et T ; dirigée contre un antigène précis, plus lente, avec mémoire."]},
 {"h": "III. Les anticorps", "lines": [
  "Immunoglobulines (Ig) produites par les plasmocytes (issus des lymphocytes B).",
  "Forme de Y : deux chaînes lourdes et deux chaînes légères reliées par des ponts disulfure.",
  "Région constante + régions variables (deux sites de fixation de l’antigène) : spécificité.",
  "Formation de complexes immuns antigène-anticorps, ensuite éliminés par phagocytose.",
  "Cinq classes : IgG, IgM, IgA, IgD, IgE."]},
 {"h": "À retenir", "lines": [
  "Soi : marqueurs CMH ; non-soi : antigènes.",
  "Anticorps en Y ; sites variables spécifiques de l’antigène."]},
 {"h": "Application 1", "lines": [
  "Pourquoi la greffe entre vrais jumeaux n’est-elle pas rejetée ?",
  "Solution : ils ont les mêmes gènes, donc les mêmes marqueurs du CMH : le greffon est reconnu comme soi."]},
 {"h": "Application 2", "lines": [
  "Combien de sites de fixation de l’antigène possède un anticorps de type IgG ? Où sont-ils ?",
  "Solution : deux, aux extrémités des bras du Y (régions variables des chaînes lourdes et légères)."]},
 {"h": "Application 3", "lines": [
  "Un sérum contenant des anticorps anti-A agglutine les hématies d’une personne. Que peut-on conclure ?",
  "Solution : ses hématies portent l’antigène A (groupe A ou AB)."]},
]

BOARDS["Chapitre III : Organes et cellules du système immunitaire"] = [
 {"h": "Situation de départ", "lines": ["Lors d’une angine, les ganglions du cou gonflent. Quel est le rôle de ces organes dans la défense de l’organisme ?"]},
 {"h": "I. Organes lymphoïdes", "lines": [
  "Primaires (centraux) : production et maturation des lymphocytes : moelle osseuse rouge (lymphocytes B) et thymus (lymphocytes T).",
  "Secondaires (périphériques) : rencontre avec les antigènes et activation des lymphocytes : rate, ganglions lymphatiques, amygdales, plaques de Peyer.",
  "Ces organes sont reliés par le sang et la lymphe."]},
 {"h": "II. Cellules immunitaires", "lines": [
  "Toutes dérivent d’une cellule souche de la moelle osseuse.",
  "Lignée myéloïde : granulocytes (polynucléaires) neutrophiles, éosinophiles, basophiles ; monocytes → macrophages ; mastocytes ; cellules dendritiques : immunité non spécifique et présentation de l’antigène.",
  "Lignée lymphoïde : lymphocytes B (→ plasmocytes sécréteurs d’anticorps), lymphocytes T4 (auxiliaires), T8 (cytotoxiques), cellules NK."]},
 {"h": "À retenir", "lines": [
  "Moelle osseuse (B) et thymus (T) : organes primaires.",
  "Rate, ganglions, amygdales : organes secondaires.",
  "Phagocytes (non spécifiques) ; lymphocytes (spécifiques)."]},
 {"h": "Application 1", "lines": [
  "Pourquoi les ganglions gonflent-ils lors d’une infection ?",
  "Solution : les lymphocytes y rencontrent l’antigène, s’activent et se multiplient."]},
 {"h": "Application 2", "lines": [
  "Une souris sans thymus dès la naissance : quelles cellules lui manquent ? Conséquence ?",
  "Solution : les lymphocytes T ; elle ne peut pas rejeter une greffe et se défend mal contre les virus."]},
 {"h": "Application 3", "lines": [
  "Classer : thymus, rate, moelle osseuse, ganglion, amygdale.",
  "Solution : primaires : thymus, moelle osseuse ; secondaires : rate, ganglion, amygdale."]},
]

BOARDS["Chapitre III : Réponses immunitaires non spécifiques"] = [
 {"h": "Situation de départ", "lines": ["Une épine plantée dans le doigt : quelques heures après, la zone devient rouge, chaude, gonflée et douloureuse. Que se passe-t-il ?"]},
 {"h": "I. Les barrières naturelles", "lines": [
  "Peau : couche cornée kératinisée, sébum et sueur antibactériens.",
  "Muqueuses : mucus, cils vibratiles des voies respiratoires.",
  "Sécrétions : larmes et salive (lysozyme), acidité gastrique.",
  "Flore normale (bactéries non pathogènes) qui gêne les microbes."]},
 {"h": "II. La réaction inflammatoire", "lines": [
  "Signes : rougeur, chaleur, gonflement (œdème), douleur.",
  "Phase vasculaire : vasodilatation et augmentation de la perméabilité des capillaires (histamine des mastocytes).",
  "Phase cellulaire : les leucocytes traversent la paroi des capillaires (diapédèse) et gagnent le foyer infectieux (chimiotactisme).",
  "Pus : leucocytes morts, débris, microbes."]},
 {"h": "III. La phagocytose", "lines": [
  "Réalisée par les granulocytes neutrophiles et les macrophages (Metchnikoff).",
  "Étapes : adhésion, ingestion (pseudopodes → phagosome), digestion (enzymes des lysosomes), rejet des déchets (exocytose).",
  "Le macrophage présente ensuite des fragments de l’antigène aux lymphocytes : lien avec l’immunité spécifique."]},
 {"h": "À retenir", "lines": [
  "Barrières : peau, muqueuses, sécrétions.",
  "Inflammation : rougeur, chaleur, gonflement, douleur ; diapédèse.",
  "Phagocytose : adhésion, ingestion, digestion, rejet."]},
 {"h": "Application 1", "lines": [
  "Expliquer la rougeur et le gonflement au niveau d’une blessure.",
  "Solution : vasodilatation (rougeur, chaleur) et sortie de plasma par les capillaires plus perméables (œdème)."]},
 {"h": "Application 2", "lines": [
  "Ordonner les étapes de la phagocytose : digestion, adhésion, rejet, ingestion.",
  "Solution : adhésion → ingestion → digestion → rejet."]},
 {"h": "Application 3", "lines": [
  "Pourquoi les grands brûlés sont-ils exposés aux infections ?",
  "Solution : la peau, première barrière contre les microbes, est détruite."]},
]

BOARDS["Chapitre IV : Éléments chimiques, eau et sels minéraux de la matière vivante"] = [
 {"h": "Situation de départ", "lines": ["Un morceau de viande oublié sur le feu noircit puis devient cendre. Que nous apprend cette combustion sur la composition de la matière vivante ?"]},
 {"h": "I. Les éléments chimiques", "lines": [
  "Chauffé à sec, un organe noircit : présence de carbone (C) ; brûlé, il donne du CO₂ qui trouble l’eau de chaux.",
  "Desséché puis chauffé avec l’oxyde de cuivre : gouttelettes d’eau : présence d’hydrogène (H).",
  "Chauffé avec la chaux sodée : ammoniac (bleuit le tournesol, fumées blanches avec HCl) : présence d’azote (N).",
  "La matière vivante est surtout formée de C, H, O, N (+ S, P…)."]},
 {"h": "II. L’eau", "lines": [
  "Constituant le plus abondant : 65 à 70 % de la masse du corps.",
  "Rôles : solvant, milieu des réactions et réactif (hydrolyses), transport, régulation thermique (sueur), protection.",
  "Eau libre (évaporable) et eau liée aux molécules."]},
 {"h": "III. Les sels minéraux", "lines": [
  "Mis en évidence dans les cendres (moins de 5 % du poids frais).",
  "Rôles : constructeur (Ca, P dans les os), fonctionnel (Fe de l’hémoglobine, I de la thyroïde, Na⁺ et K⁺ pour l’influx nerveux), équilibre osmotique."]},
 {"h": "À retenir", "lines": [
  "Matière vivante : C, H, O, N.",
  "Eau : 65 à 70 % ; solvant et régulateur.",
  "Sels minéraux : constructeurs et fonctionnels."]},
 {"h": "Application 1", "lines": [
  "Comment montrer que la matière vivante contient du carbone ?",
  "Solution : on la brûle : le CO₂ dégagé trouble l’eau de chaux (ou elle noircit par chauffage)."]},
 {"h": "Application 2", "lines": [
  "Un fragment frais de 50 g pèse 15 g après dessiccation. Pourcentage d’eau ?",
  "Solution : (50 − 15)/50 × 100 = 70 %."]},
 {"h": "Application 3", "lines": [
  "Citer deux sels minéraux et leur rôle.",
  "Solution : calcium (solidité des os) ; fer (fixation de l’O₂ par l’hémoglobine)."]},
]

BOARDS["Chapitre IV : Les glucides"] = [
 {"h": "Situation de départ", "lines": ["Le sucre de table, l’amidon du riz et le glucose du sang sont tous des glucides. Qu’ont-ils en commun et en quoi diffèrent-ils ?"]},
 {"h": "I. Les oses (sucres simples)", "lines": [
  "Corps ternaires (C, H, O) ; formule Cₙ(H₂O)ₙ.",
  "Pentoses (C₅) : ribose, désoxyribose ; hexoses (C₆) : glucose, fructose, galactose.",
  "Glucose C₆H₁₂O₆ : réduit la liqueur de Fehling à chaud (précipité rouge brique) : sucre réducteur ; fermentescible."]},
 {"h": "II. Les diholosides", "lines": [
  "Formés de deux oses unis par une liaison osidique (perte d’une molécule d’eau).",
  "Maltose = glucose + glucose ; lactose = glucose + galactose : réducteurs.",
  "Saccharose = glucose + fructose : non réducteur ; après hydrolyse acide à chaud, il réduit la liqueur de Fehling.",
  "C₁₂H₂₂O₁₁ + H₂O → 2 C₆H₁₂O₆."]},
 {"h": "III. Les polyholosides", "lines": [
  "Polymères de glucose (C₆H₁₀O₅)ₙ.",
  "Amidon : réserve des végétaux, bleu avec l’eau iodée.",
  "Glycogène : réserve des animaux (foie, muscles), brun-acajou avec l’eau iodée.",
  "Cellulose : paroi des cellules végétales.",
  "Hydrolyse : amidon → dextrines → maltose → glucose."]},
 {"h": "À retenir", "lines": [
  "Oses (glucose), diholosides (maltose, saccharose), polyholosides (amidon, glycogène).",
  "Fehling à chaud : sucres réducteurs ; eau iodée : amidon."]},
 {"h": "Application 1", "lines": [
  "Une solution ne réduit pas la liqueur de Fehling, mais la réduit après hydrolyse acide. De quel sucre peut-il s’agir ?",
  "Solution : saccharose (non réducteur, hydrolysé en glucose et fructose réducteurs)."]},
 {"h": "Application 2", "lines": [
  "Écrire l’équation de l’hydrolyse du maltose.",
  "Solution : C₁₂H₂₂O₁₁ + H₂O → 2 C₆H₁₂O₆ (deux glucoses)."]},
 {"h": "Application 3", "lines": [
  "Comment distinguer de l’empois d’amidon d’une solution de glucose ?",
  "Solution : eau iodée : bleu pour l’amidon ; Fehling à chaud : rouge brique pour le glucose."]},
]

BOARDS["Chapitre IV : Les lipides"] = [
 {"h": "Situation de départ", "lines": ["Pourquoi l’huile ne se mélange-t-elle pas à l’eau, et comment le savon enlève-t-il les taches de graisse ?"]},
 {"h": "I. Propriétés", "lines": [
  "Corps ternaires (C, H, O), riches en C et H.",
  "Tache translucide indélébile sur le papier ; coloration rouge orangé par le Soudan III.",
  "Insolubles dans l’eau (émulsion instable), solubles dans les solvants organiques.",
  "Un émulsifiant (savon, bile, jaune d’œuf) stabilise l’émulsion."]},
 {"h": "II. Structure", "lines": [
  "Glycérides : esters du glycérol (CH₂OH–CHOH–CH₂OH) et d’acides gras ; triglycéride = glycérol + 3 acides gras (+ 3 H₂O libérées).",
  "Acides gras saturés (palmitique, stéarique : graisses solides) ou insaturés (oléique, linoléique : huiles).",
  "Saponification : lipide + soude → savon + glycérol.",
  "Phospholipides : constituants des membranes ; stérols (cholestérol)."]},
 {"h": "III. Rôles", "lines": [
  "Réserve d’énergie (38 kJ/g ; tissu adipeux).",
  "Isolant thermique, protection contre les chocs.",
  "Constituants des membranes ; précurseurs d’hormones."]},
 {"h": "À retenir", "lines": [
  "Tache translucide ; Soudan III.",
  "Triglycéride = glycérol + 3 acides gras.",
  "Saponification : savon + glycérol."]},
 {"h": "Application 1", "lines": [
  "Comment montrer la présence de lipides dans une graine d’arachide ?",
  "Solution : on l’écrase sur du papier : tache translucide qui ne disparaît pas en séchant (ou coloration au Soudan III)."]},
 {"h": "Application 2", "lines": [
  "Écrire le bilan de la formation d’un triglycéride.",
  "Solution : glycérol + 3 acides gras → triglycéride + 3 H₂O."]},
 {"h": "Application 3", "lines": [
  "Pourquoi l’huile et l’eau agitées se séparent-elles, mais pas si on ajoute du savon ?",
  "Solution : les lipides sont insolubles dans l’eau ; le savon est un émulsifiant qui stabilise les gouttelettes."]},
]

BOARDS["Chapitre IV : Les protides"] = [
 {"h": "Situation de départ", "lines": ["Le blanc d’œuf devient blanc et dur à la cuisson et le lait caille avec le citron. Quelles molécules sont responsables de ces changements ?"]},
 {"h": "I. Propriétés des protéines", "lines": [
  "Corps quaternaires : C, H, O, N (souvent S, parfois P).",
  "Coagulation par la chaleur (blanc d’œuf) ou par les acides (caillage du lait).",
  "Réaction du biuret (CuSO₄ en milieu basique) : coloration violette (liaisons peptidiques).",
  "Réaction xanthoprotéique (acide nitrique) : jaune, puis orangé avec l’ammoniaque."]},
 {"h": "II. Structure", "lines": [
  "Acides aminés (environ 20) : une fonction amine (–NH₂) et une fonction acide (–COOH) ; formule générale R–CH(NH₂)–COOH.",
  "Liaison peptidique : –CO–NH– entre la fonction acide d’un acide aminé et la fonction amine du suivant (+ H₂O libérée).",
  "Dipeptide, tripeptide, polypeptide ; protéine : plus de 50 acides aminés.",
  "Holoprotéines (que des acides aminés : ovalbumine) ; hétéroprotéines (+ partie non protéique : hémoglobine)."]},
 {"h": "III. Rôles", "lines": [
  "Structure (kératine, collagène), enzymes, hormones (insuline), transport (hémoglobine), défense (anticorps), contraction (actine, myosine)."]},
 {"h": "À retenir", "lines": [
  "Protides : C, H, O, N.",
  "Biuret (violet) ; xanthoprotéique (jaune → orangé).",
  "Acides aminés unis par liaisons peptidiques."]},
 {"h": "Application 1", "lines": [
  "Combien de liaisons peptidiques et de molécules d’eau libérées pour former un pentapeptide ?",
  "Solution : 4 liaisons peptidiques, 4 molécules d’eau."]},
 {"h": "Application 2", "lines": [
  "Un aliment donne une coloration violette avec le réactif du biuret. Conclusion ?",
  "Solution : il contient des protéines (ou des peptides d’au moins 3 acides aminés)."]},
 {"h": "Application 3", "lines": [
  "Avec 3 acides aminés différents utilisés une seule fois chacun, combien de tripeptides différents peut-on former ?",
  "Solution : 3! = 6 (l’ordre des acides aminés change la molécule)."]},
]

BOARDS["Chapitre V : Ultrastructure de la cellule musculaire striée"] = [
 {"h": "Situation de départ", "lines": ["Au microscope, le muscle squelettique présente des stries transversales. À quoi correspondent ces stries et comment expliquent-elles la contraction ?"]},
 {"h": "I. La fibre musculaire", "lines": [
  "Cellule géante (plusieurs cm), plurinucléée (syncytium), noyaux en périphérie.",
  "Membrane : sarcolemme ; cytoplasme : sarcoplasme rempli de myofibrilles parallèles.",
  "Nombreuses mitochondries ; réserves de glycogène."]},
 {"h": "II. La myofibrille et le sarcomère", "lines": [
  "Alternance de bandes sombres (A) et claires (I) ; la bande I est coupée par la strie Z ; la bande A contient une zone H plus claire.",
  "Sarcomère : unité contractile comprise entre deux stries Z.",
  "Myofilaments épais : myosine (bande A) ; myofilaments fins : actine (fixés aux stries Z).",
  "Bande I : actine seule ; zone H : myosine seule ; reste de la bande A : actine + myosine."]},
 {"h": "III. Réticulum et tubules T", "lines": [
  "Le sarcolemme s’enfonce en tubules transverses (T) au contact du réticulum sarcoplasmique (riche en Ca²⁺) : triades.",
  "Fibre cardiaque : striée, un seul noyau central, cellules reliées par des disques intercalaires."]},
 {"h": "À retenir", "lines": [
  "Sarcomère : entre deux stries Z.",
  "Actine (fins) et myosine (épais).",
  "Réticulum sarcoplasmique : réserve de Ca²⁺."]},
 {"h": "Application 1", "lines": [
  "Au cours de la contraction, quelles bandes raccourcissent ? Laquelle garde sa longueur ?",
  "Solution : la bande I et la zone H raccourcissent ; la bande A garde sa longueur."]},
 {"h": "Application 2", "lines": [
  "Une myofibrille de 10 µm de long contient des sarcomères de 2,5 µm. Combien de sarcomères ?",
  "Solution : 10/2,5 = 4 sarcomères."]},
 {"h": "Application 3", "lines": [
  "Pourquoi la fibre musculaire contient-elle beaucoup de mitochondries ?",
  "Solution : la contraction demande beaucoup d’énergie (ATP) produite par la respiration dans les mitochondries."]},
]

BOARDS["Chapitre V : Glycolyse et respiration cellulaire"] = [
 {"h": "Situation de départ", "lines": ["Pour courir, le muscle a besoin d’énergie. Comment la cellule récupère-t-elle l’énergie contenue dans le glucose ?"]},
 {"h": "I. La glycolyse (hyaloplasme)", "lines": [
  "Glucose (C₆) → 2 acides pyruviques (C₃).",
  "Produit 2 ATP et 2 NADH,H⁺ ; ne nécessite pas d’O₂."]},
 {"h": "II. La respiration (mitochondrie)", "lines": [
  "En présence d’O₂, le pyruvate entre dans la matrice mitochondriale.",
  "Décarboxylation oxydative : pyruvate → acétyl-CoA (C₂) + CO₂.",
  "Cycle de Krebs (matrice) : l’acétyl-CoA est complètement oxydé : CO₂, transporteurs réduits (NADH,H⁺, FADH₂), 1 ATP par tour.",
  "Chaîne respiratoire (crêtes de la membrane interne) : les transporteurs sont réoxydés ; O₂ accepteur final → H₂O ; synthèse d’ATP (phosphorylation oxydative)."]},
 {"h": "III. Bilan", "lines": [
  "C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + énergie.",
  "Environ 36 (à 38) ATP par molécule de glucose.",
  "Rendement ≈ 40 % ; le reste est dissipé en chaleur."]},
 {"h": "À retenir", "lines": [
  "Glycolyse : cytoplasme, 2 ATP, sans O₂.",
  "Krebs : matrice ; chaîne respiratoire : crêtes, O₂ → H₂O.",
  "Respiration : ≈ 36 ATP/glucose."]},
 {"h": "Application 1", "lines": [
  "Où se déroulent la glycolyse, le cycle de Krebs et la chaîne respiratoire ?",
  "Solution : hyaloplasme ; matrice mitochondriale ; membrane interne (crêtes) de la mitochondrie."]},
 {"h": "Application 2", "lines": [
  "Des mitochondries isolées sont placées avec du glucose, puis avec du pyruvate. Dans quel cas consomment-elles de l’O₂ ? Pourquoi ?",
  "Solution : avec le pyruvate : le glucose doit d’abord être dégradé par la glycolyse dans le cytoplasme."]},
 {"h": "Application 3", "lines": [
  "Une cellule dégrade 10 molécules de glucose par respiration. Combien d’ATP et de molécules de CO₂ ?",
  "Solution : environ 360 ATP et 60 CO₂."]},
]

BOARDS["Chapitre V : Les fermentations"] = [
 {"h": "Situation de départ", "lines": ["La levure fait gonfler la pâte à pain et le lait devient aigre en yaourt. Comment ces êtres vivants obtiennent-ils de l’énergie sans oxygène ?"]},
 {"h": "I. Définition", "lines": [
  "Fermentation : dégradation incomplète du glucose en l’absence d’O₂ (anaérobiose), dans le cytoplasme.",
  "Commence par la glycolyse : glucose → 2 pyruvates + 2 ATP + 2 NADH,H⁺.",
  "Le pyruvate est ensuite réduit pour régénérer le NAD⁺."]},
 {"h": "II. Types de fermentations", "lines": [
  "Lactique (bactéries du lait, muscle en effort intense) : pyruvate → acide lactique ; C₆H₁₂O₆ → 2 CH₃–CHOH–COOH.",
  "Alcoolique (levures) : pyruvate → éthanal + CO₂ → éthanol ; C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂.",
  "Mise en évidence de l’éthanol : bichromate de potassium (orange → vert) ; CO₂ : eau de chaux troublée."]},
 {"h": "III. Comparaison avec la respiration", "lines": [
  "Fermentation : 2 ATP par glucose, déchets organiques encore riches en énergie.",
  "Respiration : environ 36 ATP, déchets minéraux (CO₂, H₂O).",
  "La levure respire en présence d’O₂ et fermente en son absence."]},
 {"h": "À retenir", "lines": [
  "Fermentation : sans O₂, cytoplasme, 2 ATP.",
  "Lactique : acide lactique ; alcoolique : éthanol + CO₂."]},
 {"h": "Application 1", "lines": [
  "Pourquoi la pâte à pain gonfle-t-elle ?",
  "Solution : les levures font une fermentation alcoolique qui dégage du CO₂."]},
 {"h": "Application 2", "lines": [
  "Des levures sont cultivées avec et sans O₂. Dans quel cas se multiplient-elles le plus ? Pourquoi ?",
  "Solution : avec O₂ : la respiration fournit environ 18 fois plus d’ATP que la fermentation."]},
 {"h": "Application 3", "lines": [
  "Après un sprint, le sang d’un athlète contient beaucoup d’acide lactique. Expliquer.",
  "Solution : l’apport d’O₂ ne suffit plus ; les muscles font une fermentation lactique."]},
]

BOARDS["Chapitre V : Utilisation de l’ATP et mécanisme de la contraction"] = [
 {"h": "Situation de départ", "lines": ["Un muscle qui travaille consomme du glucose et de l’O₂, mais sa quantité d’ATP reste constante. Quelle est la source directe d’énergie de la contraction ?"]},
 {"h": "I. L’ATP, source directe d’énergie", "lines": [
  "Muscle intact : consomme du glycogène, l’ATP reste constant.",
  "Glycolyse bloquée (acide monoiodoacétique) : la contraction continue en consommant la phosphocréatine.",
  "Si l’utilisation de la phosphocréatine est aussi bloquée : l’ATP diminue et la contraction s’arrête vite.",
  "ATP + H₂O → ADP + Pi + énergie (ATPase de la myosine)."]},
 {"h": "II. Régénération de l’ATP", "lines": [
  "Voies rapides : phosphocréatine + ADP → ATP + créatine ; 2 ADP → ATP + AMP.",
  "Voies lentes : respiration (effort modéré et prolongé), fermentation lactique (effort intense et court)."]},
 {"h": "III. Mécanisme de la contraction", "lines": [
  "Le potentiel d’action se propage le long du sarcolemme et des tubules T.",
  "Le réticulum sarcoplasmique libère des ions Ca²⁺.",
  "Le Ca²⁺ démasque les sites de fixation de l’actine ; les têtes de myosine s’y fixent (ponts d’union).",
  "L’hydrolyse de l’ATP provoque le pivotement des têtes : les filaments d’actine glissent vers le centre du sarcomère.",
  "Un nouvel ATP détache la myosine ; le cycle recommence tant que le Ca²⁺ est présent.",
  "Relâchement : le Ca²⁺ est repompé dans le réticulum (transport actif)."]},
 {"h": "À retenir", "lines": [
  "ATP : seule source directe d’énergie.",
  "Ca²⁺ → fixation actine-myosine → glissement des filaments.",
  "Phosphocréatine : régénération rapide de l’ATP."]},
 {"h": "Application 1", "lines": [
  "Pourquoi la quantité d’ATP d’un muscle reste-t-elle constante pendant l’effort ?",
  "Solution : l’ATP est régénéré au fur et à mesure qu’il est utilisé (phosphocréatine, respiration, fermentation)."]},
 {"h": "Application 2", "lines": [
  "Après la mort, les muscles deviennent raides (rigidité cadavérique). Expliquer.",
  "Solution : sans ATP, les têtes de myosine restent fixées à l’actine : le muscle ne peut plus se relâcher."]},
 {"h": "Application 3", "lines": [
  "Que se passe-t-il si on injecte du Ca²⁺ dans une fibre musculaire au repos contenant de l’ATP ?",
  "Solution : elle se contracte : le Ca²⁺ permet la fixation de la myosine sur l’actine."]},
]

BOARDS["Chapitre V : Phénomènes thermiques de la contraction musculaire"] = [
 {"h": "Situation de départ", "lines": ["Pourquoi a-t-on chaud et transpire-t-on pendant et après un exercice physique ?"]},
 {"h": "I. Deux types de chaleur", "lines": [
  "Chaleur initiale : libérée pendant la secousse (fraction de seconde), de grande amplitude ; chaleur de contraction, de maintien et de relâchement ; due à des réactions anaérobies (hydrolyse de l’ATP et de la phosphocréatine).",
  "Chaleur retardée : plus faible mais durable (plusieurs minutes) après la secousse ; due à des réactions surtout aérobies (respiration) qui régénèrent les réserves.",
  "En absence d’O₂, la chaleur retardée diminue fortement."]},
 {"h": "II. Rendement du muscle", "lines": [
  "Seulement environ 20 % de l’énergie chimique devient travail mécanique ; 80 % devient chaleur.",
  "Cette chaleur est éliminée en partie par la sueur et la circulation sanguine ; elle participe au maintien de la température du corps (frisson)."]},
 {"h": "À retenir", "lines": [
  "Chaleur initiale : anaérobie, pendant la contraction.",
  "Chaleur retardée : aérobie, après la contraction.",
  "Rendement ≈ 20 %."]},
 {"h": "Application 1", "lines": [
  "Un muscle fournit un travail de 40 J avec un rendement de 20 %. Quelle énergie chimique a-t-il dépensée ? Quelle quantité de chaleur ?",
  "Solution : 40/0,2 = 200 J dépensés ; 200 − 40 = 160 J de chaleur."]},
 {"h": "Application 2", "lines": [
  "Pourquoi la chaleur retardée diminue-t-elle dans une atmosphère d’azote ?",
  "Solution : elle provient de la respiration, qui a besoin d’O₂."]},
 {"h": "Application 3", "lines": [
  "Expliquer le frisson quand on a froid.",
  "Solution : de petites contractions musculaires involontaires produisent de la chaleur."]},
]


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


def _R(t, old, new):
    """تصحيح نص في سطور درس (بالرجوع إلى صفحة الكتاب)."""
    ks = [k for k in BOARDS if t in k]
    assert len(ks) == 1, t
    n = 0
    for s in BOARDS[ks[0]]:
        for i, l in enumerate(s.get("lines", [])):
            if old in l:
                s["lines"][i] = l.replace(old, new)
                n += 1
    assert n, (t, old)

_T = "Localisation de l’information"
_F(_T, "I.", 9, (0.537, 0.225, 0.909, 0.513), "Mérotomie et greffe de noyau chez l’amibe")
_F(_T, "II.", 9, (0.099, 0.742, 0.907, 0.933), "Section de l’acétabulaire")
_F(_T, "II.", 10, (0.582, 0.108, 0.912, 0.440), "Échange de noyaux entre deux espèces d’acétabulaires")
_F(_T, "III.", 10, (0.328, 0.729, 0.908, 0.867), "Expérience de Gurdon : transfert de noyau chez le xénope")
_T = "Chromosomes, caryotype et ADN"
_F(_T, "I.", 12, (0.550, 0.440, 0.905, 0.603), "Étapes de réalisation d’un caryotype")
_F(_T, "I.", 12, (0.092, 0.655, 0.906, 0.879), "Chromosome et caryotypes humains")
_F(_T, "I.", 13, (0.613, 0.256, 0.900, 0.418), "Schéma d’un chromosome")
_F(_T, "II.", 14, (0.630, 0.676, 0.903, 0.935), "L’ADN, support de l’information génétique : expériences sur les pneumocoques")
_F(_T, "III.", 15, (0.092, 0.064, 0.906, 0.307), "Structure de la double hélice d’ADN")
_F(_T, "III.", 15, (0.092, 0.659, 0.908, 0.828), "Composition en bases de l’ADN de différentes espèces")
_F(_T, "IV.", 16, (0.526, 0.384, 0.909, 0.643), "Les trois modèles de réplication de l’ADN")
_F(_T, "IV.", 17, (0.304, 0.063, 0.688, 0.263), "Expérience de Meselson et Stahl")
_F(_T, "IV.", 20, (0.478, 0.339, 0.908, 0.537), "Le complexe enzymatique de réplication")
_F("Expression de l’information", "III.", 24, (0.112, 0.351, 0.888, 0.669), "Le code génétique")
_T = "Biosynthèse des protéines"
_F(_T, "I.", 26, (0.106, 0.489, 0.894, 0.721), "La transcription")
_F(_T, "II.", 27, (0.534, 0.656, 0.908, 0.939), "Initiation de la traduction")
_F(_T, "II.", 28, (0.585, 0.106, 0.908, 0.495), "Élongation de la chaîne polypeptidique")
_F(_T, "II.", 28, (0.601, 0.529, 0.908, 0.748), "Terminaison de la traduction")
_F(_T, "II.", 29, (0.105, 0.369, 0.911, 0.610), "Schéma bilan de la traduction : polysome")
_T = "Transfert de gènes"
_F(_T, "II.", 33, (0.136, 0.317, 0.877, 0.538), "Coupure de l’ADN par une enzyme de restriction")
_F(_T, "II.", 33, (0.094, 0.583, 0.908, 0.734), "Extrémités cohésives")
_F(_T, "III.", 31, (0.358, 0.295, 0.912, 0.676), "Étapes du transfert et du clonage d’un gène")
_T = "La mitose et le cycle"
_F(_T, "I.", 36, (0.092, 0.224, 0.910, 0.506), "Les phases de la mitose")
_F(_T, "II.", 38, (0.102, 0.105, 0.412, 0.249), "Le cycle cellulaire")
_F(_T, "II.", 38, (0.497, 0.105, 0.843, 0.246), "Quantité d’ADN au cours du cycle cellulaire")
_T = "La méiose et le brassage"
_F(_T, "I.", 39, (0.092, 0.274, 0.908, 0.691), "Les étapes de la méiose")
_F(_T, "I.", 41, (0.516, 0.392, 0.905, 0.596), "Variation de la quantité d’ADN au cours de la méiose")
_F(_T, "II.", 41, (0.44, 0.82, 0.91, 0.93), "Brassage intrachromosomique : crossing-over")
_F(_T, "II.", 42, (0.579, 0.479, 0.906, 0.653), "Brassage interchromosomique : deux dispositions possibles")
_T = "Chapitre I : La fécondation"
_F(_T, "I.", 43, (0.091, 0.230, 0.874, 0.572), "Étapes de la fécondation chez l’oursin")
_F(_T, "I.", 46, (0.177, 0.204, 0.825, 0.394), "Fécondation chez l’espèce humaine")
_F(_T, "II.", 46, (0.318, 0.646, 0.900, 0.896), "Quantité d’ADN de l’ovocyte I au zygote")
_T = "Cycles de développement"
_F(_T, "II.", 47, (0.089, 0.661, 0.506, 0.933), "Cycle de développement du fucus")
_F(_T, "II.", 48, (0.094, 0.420, 0.575, 0.852), "Cycle de développement d’une fougère")
_F(_T, "II.", 49, (0.095, 0.339, 0.470, 0.594), "Cycle de développement de la spirogyre")
_F(_T, "III.", 50, (0.609, 0.083, 0.907, 0.239), "Cycle diplophasique")
_F(_T, "III.", 50, (0.58, 0.34, 0.89, 0.51), "Cycle haplophasique")
_F(_T, "III.", 50, (0.327, 0.757, 0.702, 0.928), "Cycle haplo-diplophasique")
_T = "La glycémie — définitions"
_F(_T, "I.", 72, (0.61, 0.57, 0.91, 0.75), "Glucomètre et accessoires")
_F(_T, "II.", 73, (0.543, 0.627, 0.886, 0.880), "Expérience du foie lavé (Claude Bernard)")
_F(_T, "II.", 74, (0.514, 0.519, 0.908, 0.931), "Vascularisation du foie")
_F(_T, "II.", 75, (0.29, 0.28, 0.71, 0.345), "Glycogénogenèse et glycogénolyse")
_T = "Le pancréas, les hormones"
_F(_T, "I.", 78, (0.608, 0.063, 0.909, 0.292), "Localisation du pancréas")
_F(_T, "I.", 76, (0.599, 0.063, 0.909, 0.263), "Structure du pancréas : acini et îlots de Langerhans")
_F(_T, "II.", 76, (0.54, 0.54, 0.91, 0.68), "Glycémie après ablation totale du pancréas")
_F(_T, "II.", 77, (0.576, 0.130, 0.904, 0.287), "Glycémie d’un chien au pancréas « branché » puis « débranché »")
_F(_T, "II.", 77, (0.537, 0.427, 0.908, 0.772), "Effets de l’injection d’insuline et de glucagon sur la glycémie")
_T = "Régulation de la glycémie et diabète"
_F(_T, "I.", 82, (0.194, 0.103, 0.806, 0.386), "Schéma de la régulation de la glycémie")
_F(_T, "II.", 84, (0.09, 0.064, 0.879, 0.31), "Régulation hormonale de la glycémie par les cellules α et β")
_F(_T, "IV.", 84, (0.413, 0.476, 0.908, 0.680), "Glycémie et insulinémie après injection de glucose chez deux sujets")
_T = "soi, non-soi"
_F(_T, "III.", 110, (0.536, 0.110, 0.895, 0.525), "Structure d’un anticorps")
_F(_T, "III.", 110, (0.606, 0.750, 0.908, 0.929), "Antigène, épitopes et anticorps")
_T = "Organes et cellules"
_F(_T, "I.", 111, (0.242, 0.260, 0.748, 0.646), "Organes lymphoïdes primaires et secondaires")
_F(_T, "II.", 113, (0.170, 0.477, 0.833, 0.856), "Origine des cellules immunitaires")
_T = "non spécifiques"
_F(_T, "II.", 120, (0.092, 0.309, 0.503, 0.506), "Réaction inflammatoire : vasodilatation et médiateurs chimiques")
_F(_T, "II.", 120, (0.546, 0.308, 0.860, 0.503), "La réaction inflammatoire")
_F(_T, "III.", 123, (0.112, 0.545, 0.875, 0.671), "Étapes de la phagocytose")
_T = "Éléments chimiques, eau"
_F(_T, "I.", 141, (0.129, 0.446, 0.877, 0.850), "Combustion, carbonisation et incinération de la matière vivante")
_F(_T, "I.", 142, (0.09, 0.069, 0.871, 0.485), "Mise en évidence du carbone : test à l’eau de chaux")
_F(_T, "II.", 144, (0.56, 0.28, 0.91, 0.46), "Mise en évidence de l’eau dans la matière vivante")
_F(_T, "III.", 146, (0.27, 0.165, 0.72, 0.40), "Mise en évidence des ions chlorure : test au nitrate d’argent")
_F(_T, "III.", 146, (0.72, 0.435, 0.905, 0.62), "Mise en évidence des sels de calcium (oxalate d’ammonium) et des sulfates (chlorure de baryum)")
_T = "Les glucides"
_F(_T, "I.", 150, (0.688, 0.113, 0.908, 0.307), "Test à la liqueur de Fehling : précipité rouge brique")
_F(_T, "I.", 151, (0.10, 0.42, 0.90, 0.54), "Formules de quelques oses")
_F(_T, "II.", 152, (0.527, 0.064, 0.908, 0.272), "Hydrolyse du saccharose")
_F(_T, "II.", 153, (0.09, 0.429, 0.902, 0.525), "Formules de quelques diholosides : saccharose, maltose, lactose")
_F(_T, "III.", 154, (0.654, 0.100, 0.909, 0.288), "Action de l’eau iodée sur l’amidon")
_T = "Les lipides"
_F(_T, "I.", 158, (0.092, 0.730, 0.477, 0.929), "Lipides et eau : émulsion")
_F(_T, "I.", 158, (0.527, 0.731, 0.908, 0.925), "Recherche des lipides : rouge Soudan")
_F(_T, "II.", 162, (0.097, 0.069, 0.903, 0.257), "Saponification d’un triglycéride")
_T = "Les protides"
_F(_T, "I.", 164, (0.587, 0.519, 0.907, 0.693), "Réaction du biuret")
_F(_T, "I.", 164, (0.53, 0.81, 0.90, 0.94), "Réaction xanthoprotéique")
_F(_T, "II.", 167, (0.09, 0.06, 0.91, 0.22), "Formation d’une liaison peptidique")
_T = "Ultrastructure"
_F(_T, "I.", 185, (0.209, 0.402, 0.791, 0.879), "Fibre musculaire squelettique et fibre cardiaque au microscope électronique")
_F(_T, "II.", 187, (0.423, 0.397, 0.908, 0.626), "Le sarcomère")
_F(_T, "II.", 186, (0.604, 0.650, 0.910, 0.936), "Coupe transversale d’une myofibrille : filaments fins et épais")
_F(_T, "III.", 187, (0.404, 0.094, 0.909, 0.286), "Myofibrilles, réticulum sarcoplasmique et tubules T")
_T = "Glycolyse et respiration"
_F(_T, "I.", 190, (0.55, 0.06, 0.91, 0.19), "Bilan de la glycolyse")
_F(_T, "II.", 195, (0.527, 0.425, 0.908, 0.640), "Structure de la mitochondrie")
_F(_T, "II.", 191, (0.489, 0.419, 0.909, 0.614), "Évolution de O₂ et CO₂ dans une suspension de mitochondries")
_F(_T, "II.", 194, (0.36, 0.59, 0.92, 0.72), "Cycle de Krebs : bilan")
_F(_T, "II.", 195, (0.49, 0.13, 0.91, 0.23), "Chaîne respiratoire : bilan")
_T = "Les fermentations"
_F(_T, "II.", 197, (0.473, 0.091, 0.904, 0.308), "Mise en évidence de la fermentation alcoolique")
_F(_T, "II.", 194, (0.117, 0.063, 0.904, 0.177), "Fermentation lactique")
_F(_T, "III.", 200, (0.535, 0.368, 0.909, 0.655), "Bilan de la fermentation")
_T = "Utilisation de l’ATP"
_F(_T, "III.", 206, (0.484, 0.309, 0.908, 0.552), "Sarcomère au repos et sarcomère contracté")
_F(_T, "III.", 206, (0.418, 0.607, 0.908, 0.861), "Cycle de fonctionnement des têtes de myosine")
_F("Phénomènes thermiques", "I.", 208, (0.092, 0.064, 0.871, 0.250), "Chaleur initiale et chaleur retardée")
