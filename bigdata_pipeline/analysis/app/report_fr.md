# Résumé
Ce travail décrit un pipeline de traitement de données massives sous PySpark destiné à analyser la diffusion de l'information dans les canaux publics de Telegram, à partir du jeu de données TeleScope \[1\]. À partir de 208,6 M de messages (25 lots, 569,8 Go de données lues), le pipeline construit des tables typées de messages, des chaînes de transferts jusqu'au message d'origine, le graphe mensuel des transferts entre canaux et les statistiques des canaux. Sur ces tables, cinq tâches d'analyse sont résolues : détection de communautés de canaux, analyse de la structure linguistique, traçabilité des flux jusqu'à la source, recherche de pics d'activité synchrones par ville et détection de tendances de diffusion atypiques (suspectes). La solution se lance en une seule commande sur toute machine disposant de Docker et reproduit les résultats à partir des données nettoyées.

**Mots-clés :** données massives, PySpark, Telegram, transferts de messages, détection de communautés, traçabilité, anomalies, reproductibilité.

# 1. Introduction
## 1.1. Domaine et pertinence
Telegram est l'une des plus grandes plateformes où les canaux publics fonctionnent comme des médias de masse : l'administrateur publie des messages, les abonnés les lisent et les transfèrent. Le transfert est le principal mécanisme de diffusion de l'information entre canaux. L'en-tête d'un message transféré conserve l'auteur d'origine et la date de la publication initiale ; les transferts permettent donc de reconstituer d'où et à quelle vitesse l'information est arrivée dans un canal.

L'analyse des transferts a un intérêt pratique : pour les chercheurs, elle permet de décrire la structure de l'espace informationnel (quels groupes de canaux sont étroitement liés, comment la langue et la géographie influencent les liens) ; pour les analystes, de retrouver la source d'un message et sa vitesse de diffusion ; pour les administrateurs de plateformes, de repérer des comportements atypiques de canaux qui méritent une vérification. L'intérêt théorique tient aux méthodes d'analyse de réseaux et de données massives : le volume de messages (des centaines de millions d'enregistrements) ne permet pas un traitement par des moyens simples sur un seul ordinateur, d'où le recours à des pipelines distribués.

État de l'art. Les données publiques de Telegram sont étudiées : on connaît des jeux de messages de canaux et de groupes \[2\], des méthodes de détection de communautés \[3–5\] et des méthodes de recherche de comportements coordonnés fondées sur des actions rapprochées dans le temps \[7, 8\]. Le jeu TeleScope \[1\] fournit les métadonnées d'environ 500 000 canaux et les messages de 71 000 canaux publics. À la connaissance de l'auteur, aucun pipeline reproductible qui construit à partir des messages des chaînes de transferts et résout sur cette base les tâches énumérées n'est décrit dans les sources ouvertes ; c'est ce qui définit la contribution de ce travail.

## 1.2. Objectif et structure du travail
**Objectif** — développer un pipeline reproductible de traitement des messages Telegram sous PySpark et, grâce à lui, résoudre cinq tâches d'analyse de la diffusion de l'information. Le rapport est structuré ainsi : le chapitre 2 formule les tâches et les cas d'utilisation, le chapitre 3 présente un aperçu des travaux comparables, les chapitres 4–5 décrivent les données et leurs limites, le chapitre 6 les méthodes, les chapitres 7–11 la réalisation, le passage à l'échelle, les temps d'exécution, l'infrastructure et la distribution, le chapitre 12 les résultats, puis la conclusion.

# 2. Domaine et formulation des tâches
## 2.1. Tâches d'analyse
Le travail résout cinq tâches qui forment une séquence : de la structure du réseau (tâches 1–2) aux flux d'information (3), puis à leurs particularités dans le temps, l'espace et le comportement des canaux (4–5). Pour chacune, un indicateur mesurable permet de juger du succès (tableau 1).

*Tableau 1 — Tâches d'analyse et indicateurs mesurables*

| **№** | **Tâche d'analyse**                                     | **Résultat mesurable**                                                                               |
|-------|---------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| 1     | Communautés de canaux et diffusion entre elles          | nombre de communautés, modularité de la partition, part des transferts à l'intérieur des communautés |
| 2     | Structure linguistique et son rôle dans les communautés | part des canaux de langue connue, pureté des communautés par langue, homophilie                      |
| 3     | Traçabilité des flux jusqu'à la source                  | parts des transferts par niveaux A–D, délai de transfert, concentration des sources                  |
| 4     | Pics d'activité synchrones par ville                    | nombre de villes, d'épisodes et de pics synchrones, ordre de réaction des villes par heure           |
| 5     | Tendances de diffusion atypiques (suspectes)            | nombre de canaux avec indicateurs, niveaux de suspicion, groupes de canaux coordonnés                |

La tâche 5 est comprise comme la recherche de tendances *atypiques* : un canal est jugé suspect si son comportement diffère sensiblement de celui de l'immense majorité. Cela n'implique pas de malveillance : les données ne contiennent pas le texte des messages et ne permettent pas de juger des intentions.

## 2.2. Cas d'utilisation
*Tableau 2 — Cas d'utilisation (Use Cases)*

| **Acteur**   | **Scénario**                                                                                                                      | **Résultat**                                                               |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| Chercheur    | Lance le pipeline sur les données nettoyées et compare les résultats sur deux machines                                            | Confirmation de la reproductibilité : les empreintes des tables coïncident |
| Analyste     | Ouvre l'application-rapport et choisit un thème d'analyse                                                                         | Graphiques, chiffres, formules et liste de fichiers commentés              |
| Analyste     | Consulte les résultats de traçabilité : niveaux A–D, sources, délais                                                              | Tableaux et graphiques du thème 3 dans l'application                       |
| Vérificateur | Ouvre la liste de revue (canaux signalés avec leurs indicateurs et la source principale) et contrôle à la main les canaux retenus | Fichier de revue prêt à être contrôlé                                      |
| Développeur  | Lance une étape isolée par la commande make                                                                                       | Tables et figures mises à jour pour cette étape                            |

# 3. Aperçu des travaux comparables
La comparaison s'appuie sur trois groupes de travaux : les données sur Telegram, les méthodes d'analyse de réseaux et les méthodes de recherche de comportements coordonnés (tableau 3).

*Tableau 3 — Travaux comparables*

| **Travail**                   | **Apport**                                                                                     | **Différence avec ce travail**                                                                                              |
|-------------------------------|------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| TeleScope \[1\]               | métadonnées d'environ 500 000 canaux, messages de 71 000 canaux publics, graphes de transferts | le travail construit à partir des messages des chaînes de transferts, des pics par ville et des indicateurs de comportement |
| Pushshift Telegram \[2\]      | grande collection de messages de canaux et groupes publics ; description de la structure       | accent mis sur le pipeline et la reproductibilité, et non sur la collecte des données                                       |
| Louvain \[4\], Leiden \[3\]   | algorithmes de partition d'un réseau en communautés                                            | Leiden appliqué au graphe pondéré des transferts de 267 000 canaux                                                          |
| Coordination \[7, 8\]         | recherche de canaux ou de comptes agissant de façon synchrone, par proximité temporelle        | seuil de proximité adapté aux transferts ; groupes trouvés vérifiés par la densité des liens                                |
| Spark \[9\], MapReduce \[10\] | modèles de traitement distribué de données                                                     | Spark retenu : même principe, mais en mémoire et avec l'API DataFrame                                                       |

Cet aperçu conduit aux choix techniques suivants : pour les communautés, la méthode de Leiden, qui garantit la connexité des communautés \[3\] et améliore la méthode de Louvain \[4\] sur laquelle reposent la plupart des travaux antérieurs ; pour la coordination, le critère de proximité temporelle des transferts d'un même message d'origine, par analogie avec les travaux sur le partage coordonné de liens \[7, 8\].

# 4. Données et modèle de données
## 4.1. Caractéristiques du jeu de données
La source est le jeu TeleScope \[1\], licence CC BY-NC-SA 4.0 (usage scientifique, DOI 10.7802/2825). Il contient les métadonnées des canaux et un fichier de messages par canal. Le travail utilise 25 lots de messages (569,8 Go lus au total, environ 23 Go par lot).

*Tableau 4 — Caractéristiques quantitatives des données*

| **Indicateur**                                                       | **Valeur**                       |
|----------------------------------------------------------------------|----------------------------------|
| Messages lus                                                         | 208 571 890                      |
| Lignes JSON invalides                                                | 0                                |
| Copies de messages supprimées                                        | 22 602 242 (10,8 %)              |
| Messages uniques                                                     | 185 969 648                      |
| Canaux dans la table de statistiques                                 | 70 965                           |
| Transferts depuis des canaux publics (avant suppression des copies)  | 35 277 829 (16,9 % des messages) |
| Arêtes du graphe (canal source, canal destinataire, mois)            | 6 880 522                        |
| Transferts après suppression des copies (niveaux A–D)                | 33 010 845 (17,8 % des messages) |
| Chaînes : transferts jusqu'au message d'origine / messages d'origine | 31 705 915 / 20 560 928          |
| Lignes de métadonnées de canaux                                      | 534 136                          |
| Période (séries par ville)                                           | 22.09.2015 – 28.09.2024          |

![Volume des données avant et après suppression des copies](report_assets/72fab1dd20d244f290c8b8d621ff28cccf3610f3.png)

*Figure 1 — Volume des données avant et après suppression des copies*

Les métadonnées ne concernent pas que des canaux : 81 % des lignes sont des profils d'utilisateurs, sans nom, sans heures d'activité ni transferts (figure 2). Ces lignes n'entrent pas dans l'analyse des pics ni du comportement.

![Composition des métadonnées de canaux](report_assets/79d5bac245cd7fc1d87e812a174ab9a916f93d13.png)

*Figure 2 — Composition des métadonnées de canaux*

## 4.2. Modèle de données
Les données sont organisées en tables Parquet produites par les jobs PySpark (figure 3). Les messages bruts deviennent une table typée de neuf colonnes (clean), dont les copies sont supprimées (clean_dedup). Toutes les autres tables en sont déduites : les jobs 2 à 4 construisent les chaînes de transferts, les arêtes mensuelles et les statistiques par canal ; le job 5 agrège l'activité par ville, par jour et par heure (à l'aide de la ville de chaque canal, issue du thème 4) ; le job 6 calcule les indicateurs de comportement des canaux utilisés par le thème 5. Le modèle est relationnel et événementiel : le message est un événement, le transfert est un lien entre le canal d'origine et le canal destinataire.

*Tableau 5 — Tables Parquet du pipeline*

| **Table**             | **Job** | **Contenu**                                                                         | **Lignes**  |
|-----------------------|---------|-------------------------------------------------------------------------------------|-------------|
| clean                 | 1       | un message par ligne (canal, numéro, date, vues, transferts, type, origine)         | 208 571 890 |
| clean_dedup           | 1b      | mêmes colonnes, copies supprimées                                                   | 185 969 648 |
| chains                | 2       | un transfert par ligne, avec son rang et son délai par rapport au message d'origine | 31 705 915  |
| edges_monthly         | 3       | nombre de transferts par paire de canaux et par mois                                | 6 880 522   |
| channel_stats         | 4       | totaux par canal : messages, transferts reçus, vues                                 | 70 965      |
| city_daily            | 5       | messages par ville et par jour                                                      | 123 077     |
| city_hourly           | 5       | messages par ville et par heure UTC                                                 | 1 776 492   |
| channel_behavior      | 6       | indicateurs de comportement par canal                                               | 69 909      |
| channel_hours         | 6       | messages par canal et par heure                                                     | 1 361 450   |
| coordinated_pairs     | 6       | paires de canaux retransmettant le même message à quelques secondes d'écart         | 62 989      |
| cascades              | 6       | une ligne par message d'origine très retransmis                                     | 157 483     |
| forward_speed_monthly | 6       | vitesse des transferts par mois                                                     | 110         |

![Modèle de données : les tables Parquet produites par les jobs PySpark](report_assets/3b7a88db81245a40ef297e4425fff82d45b1aa85.png)

*Figure 3 — Modèle de données : les tables Parquet produites par les jobs PySpark*

Le choix de Parquet se justifie par le volume : les données nettoyées occupent 2,4 Go pour 569,8 Go lus (0,42 %) — le format est en colonnes et compressé, et Spark ne lit que les colonnes nécessaires.

# 5. Limites de la source de données
- Le jeu ne contient pas le texte des messages : on mesure donc le comportement et le temps, et non le contenu.

- Telegram ne conserve dans un transfert que l'auteur d'origine : les maillons intermédiaires de la chaîne ne sont pas observés, l'ordre et les délais sont déduits des dates.

- Les transferts depuis un utilisateur ou un auteur masqué restent dans les données mais ne forment ni arête ni chaîne ; un transfert depuis un canal sans numéro de message d'origine forme une arête mais n'entre pas dans une chaîne (0,34 % des transferts depuis des canaux).

- 81 % des métadonnées sont des profils d'utilisateurs ; il n'y a pas de coordonnées (le champ de géolocalisation est renseigné pour 9 lignes sur 534 136), la ville est donc déterminée indirectement.

- Les messages ne sont collectés que pour les canaux publics ; un transfert depuis un canal hors du jeu perd le message d'origine.

- Une archive (canal 1882152214) était corrompue et a été restaurée par un script : les données de ce canal peuvent être incomplètes.

- 10,8 % des messages étaient des copies (doublons de collecte), qu'il a fallu supprimer lors d'une étape dédiée.

Ces limites ont été prises en compte dans l'interprétation : les résultats décrivent le comportement observable des canaux et ne prouvent ni intentions ni causes.

# 6. Algorithmes et méthodes utilisés
## 6.1. Communautés de canaux (tâche 1)
Le réseau est un graphe orienté pondéré : les sommets sont les canaux, le poids d'une arête est le nombre de transferts du canal A vers le canal B sur toute la période. La qualité d'une partition en communautés se mesure par la modularité \[5\] :

Q = (1 / 2m) · Σ_ij \[ A_ij − k_i·k_j / 2m \] · δ(c_i, c_j) (1)

où A_ij est le poids de l'arête entre i et j, k_i le degré pondéré du sommet i, m la somme des poids des arêtes, c_i la communauté du sommet i et δ le symbole de Kronecker. Q est d'autant plus élevée qu'il y a, à l'intérieur des communautés, plus de transferts que dans un graphe aléatoire de mêmes degrés. La partition est recherchée par la méthode de Leiden \[3\], avec un paramètre de résolution de 1,0 et une graine fixe du générateur (42). Pour évaluer la cohérence de deux partitions (communautés et langues, ou années voisines), on utilise l'information mutuelle normalisée \[6\] :

NMI(U, V) = I(U; V) / √( H(U) · H(V) ) (2)

où I est l'information mutuelle et H l'entropie des partitions U et V. La valeur 1 signifie que les partitions coïncident. La sensibilité du résultat à l'échelle est vérifiée par la courbe « nombre de communautés — paramètre de résolution » (valeurs 0,5–2,0).

## 6.2. Langues (tâche 2)
La langue d'un canal est prise dans le fichier de détection des langues ; pour les canaux sans langue, elle est déduite par vote des voisins de transfert — la langue de la majorité des canaux avec lesquels le canal échange des messages. La structure des liens par langue est mesurée par l'homophilie — la part des transferts au sein d'une même langue comparée à celle attendue avec un mélange aléatoire — et par la pureté d'une communauté — la part de sa langue la plus fréquente.

Règle de vote : un canal reçoit la langue qui totalise au moins 80 % des voix pondérées des voisins (les deux sens de transfert sont pris en compte ; une langue est retenue si au moins 50 canaux la possèdent). La précision est vérifiée en masquant 10 % des canaux de langue connue et en comparant le résultat de l'inférence à l'étiquette d'origine ; le niveau de base est la part de la langue la plus fréquente. La concordance de la partition en communautés avec les langues est mesurée par la NMI (2), l'ARI, l'homogénéité et la complétude.

## 6.3. Traçabilité (tâche 3)
Chaque transfert relève d'un des quatre niveaux : **A** — depuis un canal, message d'origine connu (traçable jusqu'au message) ; **B** — depuis un canal, numéro du message d'origine absent (jusqu'au canal) ; **C** — depuis un utilisateur ; **D** — auteur masqué par les paramètres de confidentialité. Pour le niveau A, on vérifie si le canal et le message d'origine figurent dans le jeu et si la date de l'en-tête coïncide avec celle du message trouvé. Tous les transferts d'un même message d'origine sont ordonnés dans le temps (rang r), et le délai se calcule comme

d = t_relay − t_origin (3)

et la part des transferts rapides d'un mois comme N(d \< 10 s) / N, où N est le nombre de transferts du mois.

## 6.4. Pics d'activité par ville (tâche 4)
La ville d'un canal est déterminée à partir du texte du nom, des canaux voisins (la ville la plus fréquente parmi les canaux avec lesquels il y a échange ; un vote d'au moins 60 % est retenu) et vérifiée par le fuseau horaire estimé d'après les heures d'activité. Pour chaque ville, on construit une série « messages par jour ». Un jour est jugé anormal si le nombre de messages est nettement supérieur au niveau habituel de la ville sur les 56 jours précédents, compte tenu du jour de la semaine, et au moins égal à 20. Les jours anormaux consécutifs forment un épisode. Un pic synchrone est une période où au moins trois villes sont simultanément en anomalie ; l'ordre de réaction des villes est déterminé à partir des données horaires.

Le score d'anomalie du jour t pour une ville est un z-score robuste :

z_t = ( ln(1 + n_t) − w_d(t) − med_56 ) / max( 1,4826 · MAD_56 , 0,15 ) (4)

où n_t est le nombre de messages de la ville dans la journée, w_d(t) la correction du jour de la semaine (médiane de la série ce jour-là moins la médiane globale), med_56 la médiane des 56 jours précédents (au moins 28 observations), MAD_56 la déviation absolue médiane sur ces mêmes 56 jours ; la borne inférieure de dispersion 0,15 protège contre une variance nulle. Un jour est anormal si z_t ≥ 4 et n_t ≥ 20 ; seules sont retenues les villes ayant au moins 90 jours avec messages et au moins 500 messages. L'ordre de réaction dans un pic synchrone est déterminé par les heures : la première heure où la ville dépasse son niveau habituel (médiane du même jour de la semaine et de la même heure sur les 4 semaines précédentes) d'au moins un facteur trois pendant deux heures consécutives.

## 6.5. Tendances atypiques (tâche 5)
Pour chacun des 69 909 canaux évalués, on calcule 12 indicateurs : 11 caractérisent le comportement du canal lui-même (vitesse de transfert, dépendance à une source unique, publication jour et nuit, seconde de publication fixe, pics quotidiens, écart de vues, transfert pur, transfert rapide depuis de nombreuses sources, délai constant, fort débit, croissance brusque du volume) et un — l'appartenance à un groupe dense de canaux coordonnés. Pour les mesures continues, le seuil est défini par

θ_k = max( q_0,99(x_k), f_k ) (5)

où q_0,99 est le 99e centile de la mesure sur l'ensemble des canaux et f_k une borne inférieure ; les autres seuils sont fixes. Le niveau de suspicion est le nombre d'indicateurs déclenchés :

s = Σ_k 1\[ x_k \> θ_k \] (6)

niveaux : faible (s = 1), moyen (s = 2), élevé (s ≥ 3). C'est un moyen de tri, non vérifié indépendamment : les indicateurs se recoupent et un niveau élevé ne prouve rien quant aux intentions. Deux canaux forment une paire s'ils transfèrent le même message d'origine à au plus 60 s d'écart et partagent au moins 5 messages. Les paires sont réunies en groupes par composantes connexes ; un groupe est dense lorsque sa densité

ρ = 2e / ( n · (n − 1) ) (7)

est d'au moins 0,5 avec un nombre de canaux n ≥ 5 (e est le nombre de paires à l'intérieur du groupe). Les groupes de discussion Telegram liés (le chat d'un canal qui copie chaque publication en quelques secondes) ressemblent par leur fonctionnement à un transfert instantané et sont distingués à part.

# 7. Réalisation logicielle
## 7.1. Architecture
La solution comprend quatre couches (figure 4) : entrée des données brutes, traitement Spark (jobs 1–6), analyse sous pandas et igraph (thèmes 1–5) et application-rapport sous Streamlit. Chaque étape lit les tables de la précédente et écrit les siennes ; les étapes peuvent donc être lancées une à une et interrompues à tout moment.

![Architecture du pipeline : des données brutes à l'application-rapport](report_assets/24973debd559c03627fb09b5856f7fd8058e529c.png)

*Figure 4 — Architecture du pipeline : des données brutes à l'application-rapport*

Les cinq thèmes d'analyse lisent les tables Parquet produites par Spark et quelques fichiers sources ; chacun écrit ses propres tables, que l'application-rapport affiche (figure 5). Le thème 2 réutilise les communautés du thème 1.

![Entrées et résultats des cinq thèmes d'analyse](report_assets/e95467448d7083fbd615f748a3ce19407a895cda.png)

*Figure 5 — Entrées et résultats des cinq thèmes d'analyse*

*Tableau 6 — Jobs Spark*

| **Job**           | **Ce qu'il calcule**                                                                              | **Résultat**                          |
|-------------------|---------------------------------------------------------------------------------------------------|---------------------------------------|
| 1 nettoyage       | une ligne typée par message (9 colonnes) ; les messages de service sont ignorés ; Parquet par lot | 208,6 M de messages                   |
| 1b déduplication  | supprime les messages en double, écrit un rapport de suppression                                  | 185,97 M uniques                      |
| 2 chaînes         | tous les transferts d'un même message d'origine, ordonnés dans le temps ; délais                  | 31,7 M de transferts dans les chaînes |
| 3 arêtes          | graphe des transferts par mois                                                                    | 6,9 M d'arêtes                        |
| 4 statistiques    | activité de chaque canal : messages, transferts, vues, première et dernière dates                 | 70 965 canaux                         |
| 5 villes par jour | nombre de messages par ville et par jour (et par heure)                                           | séries pour 75 villes                 |
| 6 indicateurs     | mesures de comportement des canaux et paires de canaux coordonnés                                 | 69 909 canaux                         |

Les nombres des lignes des jobs 1–4 se rapportent aux données avant suppression des copies ; les tables après suppression des copies figurent au chapitre 4.

## 7.2. Technologies et justification des choix
- **PySpark en mode local.** Même principe « traiter en parallèle puis fusionner » que MapReduce \[10\], mais en mémoire et avec l'API DataFrame commode en Python \[9\] ; plus simple à tester. Une seule JVM sur 3 cœurs : la machine est unique.

- **Parquet plutôt que HDFS.** Les données ne tiennent pas sur le disque interne avec réplication ; la lecture directe des archives résout le problème, et le format en colonnes réduit les données nettoyées à 0,44 % de la taille d'origine.

- **Lecture des ZIP sans décompression.** Spark n'a pas de lecteur de ZIP : le job 1 lui transmet la liste des fichiers et les analyse en Python (module zipfile) ; Spark construit le DataFrame typé et écrit le Parquet.

- **pandas et igraph pour l'analyse.** Après Spark, il reste des tables de plusieurs millions de lignes (6,9 M d'arêtes, 71 000 canaux) qui tiennent en mémoire.

- **Streamlit** pour le rapport : tous les chiffres et graphiques sont lus dans des fichiers ; l'application montre donc le résultat du dernier lancement et ne contient aucune valeur codée en dur.

## 7.3. Fiabilité et qualité
- Le job 1 est reprenable : un lot terminé est ignoré, et en cas d'arrêt le calcul reprend là où il s'était interrompu.

- Contrôle d'intégrité des archives : un ZIP corrompu est détecté et restauré par un script (une archive a été restaurée).

- Aucune ligne JSON invalide ; les erreurs d'analyse et les messages de service sont consignés dans le journal de nettoyage.

- 16 tests unitaires du nettoyage (sans Spark) et une vérification de bout en bout des jobs 1–4 sur un seul canal ; chaque script d'analyse comporte une auto-vérification sur données synthétiques.

- Recoupements : le nombre de messages et de transferts coïncide entre le journal, les statistiques et les arêtes.

## 7.4. Particularités et possibilités du système
- Une commande par étape (make) : jobs, thèmes, application, tests.

- Lancement à partir des données nettoyées, sans les 570 Go de données brutes.

- Application-rapport : pages par thème, formules, commentaires sur chaque fichier CSV et Parquet, description de l'origine de chaque table.

- Vérification de la reproductibilité : empreinte de chaque table finale et comparaison de deux exécutions.

- Liste de canaux pour vérification manuelle avec colonnes vides pour les étiquettes.

# 8. Passage à l'échelle horizontal
Spark répartit le travail en tâches (partitions) : les données sont découpées en 48 parties de redistribution (shuffle), chacune traitée indépendamment, puis les résultats sont fusionnés. En mode local, les tâches s'exécutent sur trois cœurs d'une seule machine — c'est un passage à l'échelle vertical au sein d'une machine, et non entre nœuds. Le code des jobs ne dépend pas du mode de lancement : pour un cluster, seule l'adresse du maître Spark change dans la configuration de la session, tandis que le nombre de parties et la mémoire sont fixés par des variables d'environnement (TELESCOPE_CORES, TELESCOPE_SPARK_MEMORY, TELESCOPE_SHUFFLE_PARTITIONS).

Justification du mode local : le volume des données nettoyées est faible (2,4 Go pour 569,8 Go en entrée), et le goulot d'étranglement est la lecture des fichiers sources depuis un disque externe (16–47 Mo/s), que l'ajout de nœuds n'accélère pas si le disque reste unique. Le coût réseau et de redistribution sur un cluster peut, pour des tables de cette taille, dépasser le gain.

**\[ATTENTION\] Aucune expérience avec plusieurs nœuds ou avec un nombre de cœurs différent n'a été menée ; si une comparaison des temps selon les ressources est exigée, des mesures sont nécessaires (indiquez-les si elles existent).**

# 9. Caractéristiques temporelles
Les mesures ont été effectuées sur la machine décrite au chapitre 10 avec les réglages suivants : 3 cœurs, 4 Go de mémoire JVM, 48 parties de redistribution, données brutes sur un disque externe (NTFS).

*Tableau 7 — Temps d'exécution des étapes*

| **Étape**                    | **Conditions**                                                       | **Temps**                                                                                        |
|------------------------------|----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| Job 1, un lot                | environ 23 Go, 6,9–10,6 M de messages                                | 6,5–23 minutes (16–47 Mo/s)                                                                      |
| Job 1, les 25 lots           | 569,8 Go, 208,6 M de messages                                        | 24 428 s (6 h 47 min), 23 Mo/s en moyenne                                                        |
| Job 1b                       | suppression des copies (208,6 M vers 186,0 M de messages)            | 3 862 s (1 h 04 min)                                                                             |
| Job 2                        | chaînes de transferts                                                | 226 s (3 min 46 s)                                                                               |
| Job 3                        | arêtes mensuelles                                                    | 102 s (1 min 42 s)                                                                               |
| Job 4                        | statistiques par canal                                               | 73 s (1 min 13 s)                                                                                |
| Job 5                        | messages par ville, par jour et par heure                            | 258 s (4 min 18 s)                                                                               |
| Job 6                        | indicateurs de comportement des canaux                               | 2 008 s (33 min 28 s)                                                                            |
| Jobs 1b à 6, total           | à partir des données nettoyées                                       | 6 529 s (1 h 48 min 49 s)                                                                        |
| Thème 1, communautés         | Leiden 102 s ; script complet avec courbe de résolution et par année | 1 066 s (17,8 min) lors de la première exécution ; 268 s (4 min 28 s) lors de la mesure suivante |
| Thème 2, langues             | inférence de la langue, homophilie, flux                             | 41 s                                                                                             |
| Thème 3, traçabilité         | niveaux A à D, vérification des sources, délais                      | 177 s (2 min 57 s)                                                                               |
| Thème 4, villes et pics      | cible theme4 : th4-1 à th4-5, y compris le job 5                     | 468 s (7 min 48 s)                                                                               |
| Thème 5, tendances atypiques | cible theme5 : job 6, puis th5-1 à th5-5                             | 27 308 s (7 h 35 min 08 s)                                                                       |

Mesures du 30 novembre 2026 sur la machine hôte, à partir des données nettoyées, étape par étape. Le total des jobs 1b à 6 est la somme des durées mesurées. Les cibles des thèmes 4 et 5 relancent le job 5 et le job 6, dont la durée est donc comprise dans celles des thèmes.

**\[ATTENTION\] Les durées des étapes th5-1 à th5-5 n'ont pas été mesurées séparément : le thème 5 dure 7 h 35 min, soit bien plus que les autres étapes, et l'étape responsable n'est pas identifiée. Mesurez-les une à une (make timed STEP=th5-1, etc.).**

**\[ATTENTION\] L'écart entre les 1 066 s du thème 1 (journal de la première exécution) et les 268 s de la mesure suivante n'est pas expliqué : indiquez si la courbe de résolution, déjà calculée, a été réutilisée.**

# 10. Infrastructure de développement
*Tableau 8 — Infrastructure*

| **Composant**          | **Configuration et rôle**                                                                                         |
|------------------------|-------------------------------------------------------------------------------------------------------------------|
| Système d'exploitation | Debian 13 (noyau Linux 6.12) ; l'image Docker est compatible avec Ubuntu                                          |
| Ressources de calcul   | Intel Core i7-6600U (4 threads, 3 utilisés par Spark), 7,6 Go de RAM, 4 Go de mémoire JVM                         |
| Stockage               | disque interne (environ 350 Go) pour les tables ; disque externe NTFS en lecture seule — données brutes           |
| Traitement des données | PySpark 4.3.0 (mode local), Python 3.13, Java 17 dans l'image (OpenJDK 21 sur l'hôte), pandas, pyarrow, igraph    |
| Conteneurisation       | Docker 26.1.5 et docker compose : image avec Python, Java et versions de bibliothèques figées (requirements.lock) |
| Gestion du lancement   | Makefile : une commande par étape ; tmux pour les longs calculs                                                   |
| Orchestration          | graphe de tâches Airflow préparé (les étapes suivent l'ordre des numéros), mais non utilisé dans les calculs      |
| Gestion de versions    | Git, branche dédiée au pipeline                                                                                   |
| Rapport                | Streamlit, lancé par la commande make app (port 8501)                                                             |

La configuration est adaptée aux contraintes de la machine : 7,6 Go de RAM ne permettent pas de lancer deux jobs Spark en même temps ; les étapes sont donc exécutées strictement l'une après l'autre, et les fichiers temporaires de Spark sont placés sur le disque interne. L'image ne contient ni code ni données : ils sont montés comme dossiers, et les résultats sont écrits au nom de l'utilisateur.

# 11. Distribution et reproductibilité
La distribution est un dépôt contenant Dockerfile, docker-compose.yml, Makefile, requirements.lock et une notice de lancement pour Ubuntu, Debian, Fedora, Arch, macOS et Windows (via WSL2).

**\[ATTENTION\] Indiquez le lien vers le dépôt ouvert du projet (il ne figure pas dans les documents transmis).**

## 11.1. Scénario de lancement
1.  Installer Docker et ajouter l'utilisateur au groupe docker.

2.  Cloner le dépôt, créer le fichier .env à partir du modèle .env.example et indiquer les dossiers des données et des fichiers temporaires de Spark.

3.  Construire l'image avec la commande make build (environ 10 minutes ; les versions des bibliothèques proviennent de requirements.lock).

4.  Vérifier l'environnement : make test et make selftest (16 tests et auto-vérifications des scripts).

5.  Lancer les étapes : make from-clean (jobs 1b–4 à partir des données nettoyées), puis les thèmes avec les commandes make theme1 … theme5.

6.  Ouvrir le rapport : make app, adresse http://localhost:8501.

## 11.2. Vérification de la reproductibilité
L'image fige la version de Python et des bibliothèques, le fuseau horaire UTC, le nombre de cœurs et de parties de redistribution, et les scripts d'analyse fixent les graines du générateur aléatoire. La vérification fonctionne ainsi : sur chaque machine, on calcule l'empreinte des données nettoyées en entrée et l'empreinte de chaque table finale (contenu indépendant de l'ordre des lignes et des noms de fichiers Spark), puis les empreintes sont comparées par la commande make compare. Toute différence dans une table, jusqu'au dernier chiffre, sera signalée.

**\[ATTENTION\] La comparaison des empreintes entre deux machines n'a pas encore été réalisée : insérez le résultat (nombre de tables identiques et différentes) après le lancement sur la seconde machine.**

Causes possibles de différences, à expliquer dans le rapport si elles apparaissent : ordre de sommation des nombres décimaux dans Spark, choix arbitraire entre enregistrements égaux lors de la suppression des copies, architecture de processeur différente.

# 12. Résultats de l'étude
## 12.1. Communautés de canaux (tâche 1)
Le graphe des transferts contient 267 518 canaux, 2 733 450 arêtes orientées et 31,5 M de transferts. La méthode de Leiden (paramètre de résolution 1,0, graine du générateur 42) a identifié **822 communautés** avec une modularité de **0,69** : **78,1 %** des transferts ont lieu à l'intérieur des communautés. Les communautés sont inégales : la plus grande regroupe 55 655 canaux (20,8 %), les dix plus grandes — 66,4 % des canaux (figure 6). La plupart des grandes communautés sont russophones (part de la langue principale de 94 à 100 %), mais parmi les dix plus grandes figurent aussi une communauté anglophone (68 %), une ukrainophone (83 %) et une germanophone (91 %). Le résultat est stable vis-à-vis du paramètre de résolution : pour des valeurs de 0,5 à 2,0, on obtient 732 à 822 communautés et une modularité de 0,67 à 0,69. Le calcul de Leiden a duré 102 secondes.

![Les dix plus grandes communautés et leur langue principale](report_assets/ddc1520c5bd5d1fe0a5d1bba4687821563618ff8.png)

*Figure 6 — Les dix plus grandes communautés et leur langue principale*

Au fil des ans, le réseau grandit et se fragmente : le nombre de communautés passe de 91 (2017) à 1 664 (2024), la modularité de 0,60 à 0,80 (figure 7). La composition des communautés se renouvelle nettement : l'information mutuelle normalisée entre années voisines vaut 0,48–0,54, tandis qu'un second calcul avec une autre graine donne 0,85–0,999.

![Nombre de communautés et modularité par année](report_assets/654fedf2f2ab4c33d5cca6f60df49fe2507600e5.png)

*Figure 7 — Nombre de communautés et modularité par année*

## 12.2. Structure linguistique (tâche 2)
La langue est connue pour 69 213 des 267 518 canaux du graphe (25,9 %) ; on compte 47 langues au total, le russe représentant 85 % des canaux dont la langue est connue. Les communautés sont linguistiquement homogènes : pureté pondérée de 0,952, médiane de 1,0, et pour 92,8 % des communautés (sur 152 comptant au moins trois canaux de langue connue) la langue principale en représente au moins 80 %. Toutefois, une même langue est répartie sur de nombreuses communautés (le russe sur 582), si bien que la concordance des partitions est faible : NMI = 0,249, ARI = 0,036, homogénéité 0,694, complétude 0,152. Le découpage par langue n'est pas le même que le découpage par thème.

Les transferts sont fermés par langue : entre canaux de langue connue, 98,1 % des transferts restent à l'intérieur de la langue, contre 85,6 % attendus (rapport 1,15, assortativité 0,865). Pour les petites langues, le rapport à l'attendu aléatoire est bien plus élevé (ukrainien 33, anglais 37, persan 131) (figure 8). Les flux interlinguistiques les plus marqués sont ukrainien → russe (17,6 % des transferts des canaux ukrainiens) et anglais → russe (11,0 %). Selon les années, la part des transferts intralinguistiques se maintient à 96–99 %, alors que la part attendue passe de 95 % (2018) à 79 % (2024) : le réseau se diversifie, mais la fermeture persiste (figure 9).

![Part des transferts au sein de la langue : observée et attendue](report_assets/689851771573f976d12f5156ee705c62bf43ab80.png)

*Figure 8 — Part des transferts au sein de la langue : observée et attendue*

![Fermeture linguistique des transferts par année](report_assets/0c083e3e14d35b31a1fa9ff98ec36e45313485a4.png)

*Figure 9 — Fermeture linguistique des transferts par année*

Pour les canaux sans langue, celle-ci est déduite par vote des voisins : la règle d'acceptation est une part de voix d'au moins 0,8. La table des langues inférées contient 191 621 canaux. La précision a été vérifiée en masquant 10 % des langues connues : **98,1 %** pour un niveau de base de 85,0 % (toujours choisir la langue la plus fréquente) ; pour une part de voix de 0,9–1,0, la précision atteint 98,3 % (figure 10).

![Précision de l'inférence de langue selon la part des voix des voisins](report_assets/d36c73ff0b631910d039b06e245ce88ac322ff28.png)

*Figure 10 — Précision de l'inférence de langue selon la part des voix des voisins*

## 12.3. Traçabilité (tâche 3)
Sur 33 010 845 transferts après suppression des doublons, **96,05 %** relèvent du niveau A (depuis un canal, message d'origine connu), 0,32 % du niveau B (depuis un canal sans numéro de message), 1,66 % du niveau C (depuis un utilisateur) et 1,98 % du niveau D (auteur masqué par les paramètres de confidentialité) (figure 11). Les chaînes couvrent 31,7 M de transferts, 20,6 M de messages d'origine issus de 260 256 canaux sources ; ils sont retransmis par 60 769 canaux. En moyenne, on compte 1,54 transfert par message (médiane 1, maximum 4 809), et 77,1 % des messages ne sont transférés qu'une seule fois.

![Niveaux de traçabilité des transferts](report_assets/0b3ad0062e915355d64dffb7be129f910a3ca21e.png)

*Figure 11 — Niveaux de traçabilité des transferts*

Le délai médian du premier transfert est de 1 676 secondes (environ 28 minutes), et 54,0 % des transferts ont lieu dans la première heure ; il n'y a aucun transfert antérieur au message d'origine (figure 12). La vitesse a évolué : le délai médian est passé de 102 minutes (2015) à 25 minutes (2018), puis est remonté à 59 minutes en 2024, et la part des transferts dans la première heure de 63 % (2018) à 50 % (2024). Les sources sont très concentrées : 0,1 % des canaux les plus cités (260) produisent 27,1 % des transferts, 1 % — 58,5 %, 10 % — 90,2 % (figure 13).

![Distribution des délais de transfert](report_assets/96f711721763492b26c5bc9af090ae302330b8cd.png)

*Figure 12 — Distribution des délais de transfert*

![Part des transferts attribuable aux canaux sources les plus cités](report_assets/72834d615065be683b67a5fe2b62222cf827b6cf.png)

*Figure 13 — Part des transferts attribuable aux canaux sources les plus cités*

La vérification de la source montre les limites du jeu de données : le canal d'origine figure dans les données pour 85,0 % des transferts, le message d'origine lui-même est retrouvé pour 47,1 %, et pour 38,0 % le canal existe mais pas le message (supprimé ou hors de la période de collecte). Pour les messages retrouvés, la date de l'en-tête du transfert coïncide avec celle de l'original : seuls 132 transferts présentent un écart.

## 12.4. Pics d'activité par ville (tâche 4)
Les métadonnées avec coordonnées sont quasi inexistantes (9 lignes sur 534 136) ; la ville est donc déterminée indirectement. Une ville est trouvée pour 36 656 lignes (6,9 %) : par le texte pour 5 676 (15,5 % des lignes trouvées), par les canaux voisins pour 30 995 (84,6 %) ; parmi les vrais canaux, une ville existe pour 27 604 sur 101 278 (27,3 %). La précision de la méthode des voisins sur des canaux dont la ville est masquée est de 93,2 % (369 canaux ; niveau de base « ville la plus fréquente » — 15,7 %) ; cette estimation est optimiste, car les canaux masqués sont en majorité locaux. Les heures du fichier d'activité sont confirmées comme étant en UTC (dispersion des pics de 0,45 h en UTC contre 2,03 h en heure locale).

L'analyse porte sur 75 villes entre le 22.09.2015 et le 28.09.2024 (3 295 jours). On relève 1 070 jours-villes anormaux (0,43 % sur 247 125), qui forment **604 épisodes** : 538 (89,1 %) durent 1 à 2 jours, 45 (7,5 %) de 3 à 7 jours et 21 (3,5 %) plus de 7 jours (figure 14). Les pics sont pour la plupart de brefs sursauts.

![Épisodes d'activité anormale selon leur durée](report_assets/642bd8eaca7216704b9147bdc939472bc171d526.png)

*Figure 14 — Épisodes d'activité anormale selon leur durée*

On a trouvé **44 pics synchronisés** (au moins 3 villes simultanément) ; aucun pic ne présente d'anomalie dans plus de la moitié des villes (signe d'une défaillance de la collecte). Le plus grand pic implique 33 villes sur 75 (44 %) (figure 15 ; liste complète en annexe A). L'ordre de réaction est établi à partir des données horaires : l'écart entre la première et la deuxième ville va de 1 à 15 heures (médiane d'environ 6), l'écart entre la première et la dernière de 8 à 93 heures (médiane d'environ 37). À l'échelle journalière, la première ville n'était seule que dans 2 pics sur 10, alors qu'à l'échelle horaire la première ville est différente dans 8 pics sur 10 : la précision journalière ne suffit donc pas pour établir l'ordre de réaction.

![10 plus grands pics synchronisés par nombre de villes](report_assets/2d6d81ca3402db7e17f0e6edeed1f0bf68a0befd.png)

*Figure 15 — 10 plus grands pics synchronisés par nombre de villes*

## 12.5. Tendances atypiques (tâche 5)
Au total, 69 909 canaux ont été évalués. Au moins un indicateur s'est déclenché pour **4 322 canaux (6,18 %)**, au moins deux pour 419, au moins trois pour 121 (tableau 9, figure 16). Le plus souvent, c'est l'indicateur de source unique qui se déclenche (1 737 canaux) : de nombreux canaux ne retransmettent qu'un seul canal, ce qui est courant. Les plus sélectifs sont les indicateurs rares (écart de vues, débit, volume brusque).

*Tableau 9 — Indicateurs et nombre de canaux signalés (sur 69 909)*

| **Indicateur**  | **Ce qu'il détecte**                                          | **Canaux** | **Part** |
|-----------------|---------------------------------------------------------------|------------|----------|
| fast_relay      | plus de 44 % des transferts en moins de 10 s                  | 394        | 0,56 %   |
| single_source   | 90 % ou plus des transferts depuis une seule source           | 1 737      | 2,49 %   |
| round_clock     | publications à toutes les heures du jour sans pause           | 524        | 0,75 %   |
| fixed_second    | toujours la même seconde de la minute                         | 663        | 0,95 %   |
| daily_burst     | jour le plus chargé plus de 200 fois supérieur à la médiane   | 62         | 0,09 %   |
| views_gap       | vues très différentes de celles attendues                     | 13         | 0,02 %   |
| pure_relay      | 99 % ou plus des messages sont des transferts (au moins 1000) | 242        | 0,35 %   |
| broad_instant   | transfert rapide depuis au moins 100 sources                  | 44         | 0,06 %   |
| steady_delay    | délai quasi constant (amplitude d'au plus 10 s)               | 173        | 0,25 %   |
| high_throughput | au moins 1000 messages par jour actif                         | 18         | 0,03 %   |
| abrupt_volume   | au moins 10 000 messages en 30 jours actifs ou moins          | 51         | 0,07 %   |
| in_tight_group  | membre d'un groupe dense de canaux coordonnés                 | 959        | 1,37 %   |

![Nombre de canaux signalés par chaque indicateur](report_assets/cec0b89eff4138103aa88a6e8e7374e4700e81fc.png)

*Figure 16 — Nombre de canaux signalés par chaque indicateur*

Niveaux de suspicion : faible (1 indicateur) — 3 903 canaux (5,58 %), moyen (2) — 298 (0,43 %), élevé (3 ou plus) — 121 (0,17 %). Les deux sources de signal se recoupent peu : sur 959 canaux appartenant à des groupes denses, seuls 83 (8,7 %) présentent aussi un indicateur de comportement. Les groupes denses sont composés en majorité de canaux ordinaires pris isolément ; c'est leur action simultanée qui est remarquable.

**Hausse des transferts instantanés.** La part des transferts en moins de 10 secondes est de 1,72 % en octobre 2015, d'environ 1,56 % en 2016–2019, puis de 3,67 % en 2023 et de 5,14 % en 2024 (4,18 % hors septembre) ; le maximum est de 9,71 % en septembre 2024 (figure 17). Les transferts en moins de 60 secondes se maintiennent à 10–14 % jusqu'en août 2024 et atteignent 22,6 % en septembre.

![Part des transferts rapides par mois (ligne rouge — moins de 10 s, ligne bleue — moins de 60 s)](report_assets/83ac87c350a0ea024cc7dae810199d21eef4bd19.png)

*Figure 17 — Part des transferts rapides par mois (ligne rouge — moins de 10 s, ligne bleue — moins de 60 s)*

**Septembre 2024.** Les transferts rapides passent de 38 331 (août) à 165 885, soit une hausse de 127 554. La hausse est fortement concentrée : le premier canal fournit 25,4 % des transferts rapides du mois, les dix premiers — 42,0 % ; 20 canaux en fournissent la moitié, et 11 la moitié de la hausse elle-même (figure 18). Si l'on exclut 137 canaux qui retransmettent presque instantanément depuis une seule source (y compris les discussions liées), la part de septembre passe de 9,74 % à 7,83 % ; si l'on exclut seulement 60 discussions liées ou possibles — à 8,37 %. La hausse ne s'explique donc pas par les seules discussions liées.

![Part des transferts rapides de septembre 2024 attribuable aux k canaux les plus actifs](report_assets/933d902430bf06106ac07c47226a6ca27ede6e03.png)

*Figure 18 — Part des transferts rapides de septembre 2024 attribuable aux k canaux les plus actifs*

**Groupes de canaux coordonnés.** On a trouvé 62 989 paires, réunies en 808 groupes de 4 979 canaux ; le plus grand groupe (278 canaux) a une faible densité (0,019) : c'est une chaîne de canaux liés. Les groupes denses (au moins 5 canaux, densité d'au moins 0,5) sont au nombre de 127 et comptent 959 canaux (figure 19). La coordination signifie seulement que les canaux retransmettent les mêmes messages simultanément : la cause peut être un outil de publication commun, un réseau éditorial ou une automatisation, et les données ne permettent pas de les distinguer.

![15 plus grands groupes de canaux retransmettant les mêmes messages à quelques secondes d'écart](report_assets/e80c651b7b9785725fa4227a4fe91d56b06ace4e.png)

*Figure 19 — 15 plus grands groupes de canaux retransmettant les mêmes messages à quelques secondes d'écart*

**Canaux signalés.** Une liste de 194 canaux a été établie pour vérification manuelle : 114 avec au moins trois indicateurs de comportement et 83 appartenant à un groupe dense avec au moins un indicateur de comportement. Par type : 27 discussions liées, 15 discussions possibles, 10 transferts instantanés, 17 autres et 125 hors sélection. Le type est déduit du nom et du délai, sans vérification du contenu. Le canal comptant le plus d'indicateurs est Ukraine Reality (6 indicateurs) : il copie plus de 490 sources en 5 à 13 secondes, environ 3 000 messages par jour et 99,8 % de transferts (annexe B). La liste de canaux n'a pas été vérifiée manuellement ; les résultats doivent donc être lus comme un comportement atypique, et non comme des bots ou des campagnes avérés.

**\[ATTENTION\] La vérification manuelle d'un échantillon de canaux (par exemple les 20 premiers et 20 choisis au hasard, avec une étiquette de type) n'a pas été réalisée ; sans elle, la précision des indicateurs n'est pas évaluée.**

# Conclusion
Un pipeline PySpark reproductible a été développé : à partir de 208,6 M de messages de canaux publics Telegram, il construit les tables des chaînes de transferts, du graphe des transferts et des statistiques des canaux, et permet de résoudre cinq tâches d'analyse. Principales conclusions :

- en 6 h 47 min, le pipeline traite 570 Go sur une seule machine de 7,6 Go de RAM ; les données nettoyées occupent 0,42 % du volume lu, et l'analyse ultérieure travaille sur des tables de plusieurs millions de lignes ;

- le réseau de transferts est fortement structuré : 822 communautés, modularité de 0,69, 78 % des transferts à l'intérieur des communautés ; les transferts sont fermés par langue (98,1 % au sein de la langue contre 85,6 % attendus) ;

- 96,05 % des transferts sont traçables jusqu'au message d'origine ; le délai médian du premier transfert est d'environ 28 minutes, 0,1 % des canaux sources produisent 27 % des transferts ;

- l'activité anormale par ville est en général brève (89 % des épisodes durent 1 à 2 jours) ; on a trouvé 44 pics synchronisés, le plus grand touchant 33 villes sur 75 ;

- des tendances atypiques concernent 6,18 % des canaux ; la part des transferts instantanés est passée de 1,56 % en 2016–2019 à 9,71 % en septembre 2024, la hausse étant concentrée sur quelques dizaines de canaux ;

- la solution se lance par une commande par étape dans Docker, et la vérification des empreintes permet de confirmer la reproductibilité des résultats.

Limites : absence du texte des messages, absence des maillons intermédiaires des chaînes, ville déterminée indirectement, et indicateurs de suspicion non vérifiés manuellement. Travaux futurs : annotation manuelle d'un échantillon de canaux, mesures de passage à l'échelle sur plusieurs cœurs ou nœuds, comparaison des empreintes sur une seconde machine et intégration d'Airflow.

# Références bibliographiques
1\. Gangopadhyay S., Dessi D., Dimitrov D., Dietze S. TeleScope: A longitudinal dataset for aggregated user interactions and information dissemination on Telegram. GESIS – Leibniz Institute for the Social Sciences. DOI: 10.7802/2825.

2\. Baumgartner J., Zannettou S., Squire M., Blackburn J. The Pushshift Telegram Dataset // Proceedings of the International AAAI Conference on Web and Social Media (ICWSM). 2020. Vol. 14. P. 840–847.

3\. Traag V. A., Waltman L., van Eck N. J. From Louvain to Leiden: guaranteeing well-connected communities // Scientific Reports. 2019. Vol. 9. Art. 5233.

4\. Blondel V. D., Guillaume J.-L., Lambiotte R., Lefebvre E. Fast unfolding of communities in large networks // Journal of Statistical Mechanics: Theory and Experiment. 2008. P10008.

5\. Newman M. E. J. Modularity and community structure in networks // Proceedings of the National Academy of Sciences. 2006. Vol. 103, No. 23. P. 8577–8582.

6\. Strehl A., Ghosh J. Cluster ensembles — a knowledge reuse framework for combining multiple partitions // Journal of Machine Learning Research. 2002. Vol. 3. P. 583–617.

7\. Pacheco D., Hui P.-M., Torres-Lugo C., Truong B. T., Flammini A., Menczer F. Uncovering coordinated networks on social media: methods and case studies // Proceedings of ICWSM. 2021. Vol. 15. P. 455–466.

8\. Giglietto F., Righetti N., Rossi L., Marino G. It takes a village to manipulate the media: coordinated link sharing behavior during 2018 and 2019 Italian elections // Information, Communication & Society. 2020. Vol. 23, No. 6. P. 867–891.

9\. Zaharia M., Xin R. S., Wendell P. et al. Apache Spark: a unified engine for big data processing // Communications of the ACM. 2016. Vol. 59, No. 11. P. 56–65.

10\. Dean J., Ghemawat S. MapReduce: simplified data processing on large clusters // Proceedings of the 6th Symposium on Operating Systems Design and Implementation (OSDI). 2004. P. 137–150.

# Annexe A. Pics synchronisés
Tous les pics synchronisés par nombre décroissant de villes (à égalité — par date). « Villes » — nombre de villes simultanément en anomalie (sur 75) ; « Premier par heure » — ville où l'activité a augmenté en premier ; « Écart » — de combien d'heures elle a devancé la deuxième ville ; « Dispersion » — nombre d'heures entre la première et la dernière ville ; « — » — données horaires insuffisantes.

*Tableau 10 — Pics synchronisés*

| **№** | **Période**             | **Villes** | **Premier par heure**    | **Écart** | **Dispersion** |
|-------|-------------------------|------------|--------------------------|-----------|----------------|
| 17    | 2022-02-24 – 2022-03-25 | 33         | Donetsk (Ukraine)        | 4 h       | 93 h           |
| 25    | 2023-06-24              | 24         | Yekaterinburg (Russia)   | 2 h       | 25 h           |
| 15    | 2021-09-18 – 2021-09-19 | 18         | Donetsk (Ukraine)        | 1 h       | 64 h           |
| 41    | 2024-03-16 – 2024-03-17 | 18         | Perm (Russia)            | 7 h       | 48 h           |
| 24    | 2023-05-06 – 2023-05-09 | 11         | Nizhny Novgorod (Russia) | 9 h       | 55 h           |
| 30    | 2023-09-09 – 2023-09-10 | 11         | Rivne (Ukraine)          | 10 h      | 63 h           |
| 11    | 2021-01-31              | 10         | Rostov-on-Don (Russia)   | 1 h       | 8 h            |
| 13    | 2021-05-09              | 10         | Vladivostok (Russia)     | 5 h       | 8 h            |
| 4     | 2019-09-08              | 9          | Chelyabinsk (Russia)     | 15 h      | 25 h           |
| 10    | 2021-01-23              | 9          | Volgograd (Russia)       | 12 h      | 19 h           |
| 2     | 2018-03-18              | 8          | Volgograd (Russia)       | 7 h       | 20 h           |
| 22    | 2022-10-08 – 2022-10-10 | 7          | Sevastopol (Russia)      | 1 h       | 52 h           |
| 34    | 2023-11-04 – 2023-11-05 | 7          | Nizhny Novgorod (Russia) | 2 h       | 47 h           |
| 38    | 2023-12-31              | 7          | Perm (Russia)            | 3 h       | 3 h            |
| 3     | 2018-09-09              | 6          | Moscow (Russia)          | 1 h       | 9 h            |
| 36    | 2023-11-26              | 6          | Sydney (Australia)       | 4 h       | 12 h           |
| 7     | 2020-09-13              | 5          | Krasnodar (Russia)       | 8 h       | 10 h           |
| 16    | 2022-02-19 – 2022-02-21 | 5          | Luhansk (Ukraine)        | 12 h      | 18 h           |
| 19    | 2022-09-11              | 5          | Krasnodar (Russia)       | —         | —              |
| 20    | 2022-09-24 – 2022-09-25 | 5          | Ufa (Russia)             | 14 h      | 48 h           |
| 21    | 2022-10-01 – 2022-10-02 | 5          | Omsk (Russia)            | —         | —              |
| 31    | 2023-09-23 – 2023-09-24 | 5          | Sydney (Australia)       | —         | —              |
| 42    | 2024-03-23              | 5          | Chelyabinsk (Russia)     | 0 h       | 1 h            |
| 5     | 2020-08-09              | 4          | Minsk (Belarus)          | 2 h       | 14 h           |
| 12    | 2021-04-21              | 4          | Volgograd (Russia)       | 0 h       | 7 h            |
| 23    | 2022-11-06              | 4          | Kyiv (Ukraine)           | 22 h      | 22 h           |
| 33    | 2023-10-14 – 2023-10-15 | 4          | Ufa (Russia)             | 13 h      | 25 h           |
| 37    | 2023-12-03              | 4          | Nizhny Novgorod (Russia) | 1 h       | 16 h           |
| 1     | 2017-09-10              | 3          | Moscow (Russia)          | —         | —              |
| 6     | 2020-08-23              | 3          | Minsk (Belarus)          | 1 h       | 1 h            |
| 8     | 2020-10-25              | 3          | NaN                      | —         | —              |
| 9     | 2021-01-17              | 3          | Chelyabinsk (Russia)     | 1 h       | 2 h            |
| 14    | 2021-06-18              | 3          | Tehran (Iran)            | 1 h       | 8 h            |
| 18    | 2022-06-12              | 3          | Luhansk (Ukraine)        | 8 h       | 16 h           |
| 26    | 2023-08-12              | 3          | Vladivostok (Russia)     | 30 h      | 31 h           |
| 27    | 2023-08-19              | 3          | Sydney (Australia)       | 4 h       | 8 h            |
| 28    | 2023-08-27              | 3          | Nizhny Novgorod (Russia) | —         | —              |
| 29    | 2023-09-03              | 3          | Nizhny Novgorod (Russia) | —         | —              |
| 32    | 2023-10-07              | 3          | NaN                      | —         | —              |
| 35    | 2023-11-19              | 3          | Simferopol (Russia)      | 12 h      | 12 h           |
| 39    | 2024-02-25              | 3          | Minsk (Belarus)          | —         | —              |
| 40    | 2024-03-03              | 3          | Simferopol (Russia)      | —         | —              |
| 43    | 2024-07-28              | 3          | Moscow (Russia)          | 34 h      | 34 h           |
| 44    | 2024-08-31              | 3          | Ufa (Russia)             | —         | —              |

# Annexe B. Canaux avec le plus grand nombre d'indicateurs
Les noms proviennent des métadonnées publiques (les noms en cyrillique sont translittérés). Le type est déduit du nom et du délai, sans vérification du contenu. Les indicateurs signalent un comportement atypique, et non une malveillance avérée.

*Tableau 11 — Canaux avec le plus grand nombre d'indicateurs*

| **Canal**                               | **Type**            | **Messages** | **Indicateurs déclenchés**                                                          |
|-----------------------------------------|---------------------|--------------|-------------------------------------------------------------------------------------|
| Ukraine Reality                         | —                   | 60 849       | fast_relay, pure_relay, broad_instant, steady_delay, high_throughput, abrupt_volume |
| Tvoy Melitopol'                         | discussion liée     | 25 234       | fast_relay, single_source, broad_instant, steady_delay, in_tight_group              |
| Lagebericht                             | discussion possible | 1 100        | fast_relay, single_source, pure_relay, steady_delay                                 |
| General McInerne                        | autre               | 1 946        | fast_relay, single_source, pure_relay, steady_delay                                 |
| TAKSISTY ROSSII \| CHAT \| VESTI TAKSI  | discussion liée     | 13 225       | fast_relay, single_source, steady_delay, abrupt_volume                              |
| Chat - Informatsionnyy tsentr SK Rossii | discussion liée     | 120 878      | fast_relay, single_source, broad_instant, steady_delay                              |
| Politicheskiy Yumor Chat                | discussion liée     | 21 456       | fast_relay, single_source, steady_delay, abrupt_volume                              |

# Annexe C. Commandes de lancement
*Tableau 12 — Principales commandes*

| **Commande**                                   | **Rôle**                                                                |
|------------------------------------------------|-------------------------------------------------------------------------|
| make build                                     | construire l'image Docker                                               |
| make test / make selftest                      | tests unitaires et auto-vérifications des scripts                       |
| make from-clean                                | jobs 1b, 2, 3, 4 à partir des données nettoyées                         |
| make theme1 theme2 theme3                      | communautés, langues, traçabilité                                       |
| make theme4                                    | villes, pics, cartes (inclut le job 5)                                  |
| make theme5                                    | job 6, indicateurs, liste de vérification                               |
| make app                                       | application-rapport sur le port 8501                                    |
| make digest-clean / make digest / make compare | empreintes des données et des résultats, comparaison de deux exécutions |