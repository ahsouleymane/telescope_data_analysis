DETAIL = {
    "community_size_distribution": {
        "fr": """**Ce que montre le graphique**

Un histogramme de la taille des communautés Leiden. En abscisse : la taille d'une communauté (nombre de canaux, échelle linéaire, de 0 à environ 55 000). En ordonnée : le nombre de communautés appartenant à chaque intervalle de taille, en échelle logarithmique (de 10⁰ à 10³). Chaque barre (en bleu, une seule couleur) regroupe les communautés dont la taille tombe dans un même intervalle ; il y a 40 intervalles de largeur égale.

**Comment le lire**

Plus une barre est haute, plus il y a de communautés de cette taille. Comme l'axe vertical est logarithmique, une barre d'une unité (10⁰ = 1) correspond à une communauté unique, et chaque graduation vers le haut multiplie le nombre par dix. Il n'y a pas de ligne de référence ni de seuil.

**Ce qu'on observe**

Presque toutes les communautés (environ 800 sur 822) se trouvent dans le tout premier intervalle, celui des petites tailles. Quelques intervalles suivants contiennent une dizaine, puis quelques unités de communautés (2 à 5 barres). Ensuite viennent des barres isolées de hauteur 1 entre 10 000 et 20 000 canaux, puis une dernière barre isolée, tout à droite, vers 55 000 canaux : la plus grande communauté (55 655 canaux, soit 20,8 % des canaux). La distribution est donc extrêmement asymétrique : une longue traîne de très grosses communautés isolées, et un grand nombre de petites.

**Précautions d'interprétation**

La largeur des intervalles est un choix de tracé : elle ne reflète pas un seuil réel. L'échelle logarithmique rend visibles des barres de hauteur 1 qui seraient invisibles en échelle linéaire, mais elle exagère visuellement leur importance. La taille compte des canaux présents dans le graphe des transferts, pas leur audience. Une communauté est un regroupement statistique de canaux qui se transfèrent mutuellement, et non une organisation. Table source : `communities_leiden.csv` (colonne `community_size`), et `community_summary.csv` pour les totaux.""",
        "en": """**What the chart shows**

A histogram of Leiden community sizes. X axis: the size of a community (number of channels, linear scale, from 0 to about 55,000). Y axis: the number of communities in each size interval, on a logarithmic scale (from 10⁰ to 10³). Each bar (blue, a single color) groups the communities whose size falls in the same interval; there are 40 equal-width intervals.

**How to read it**

The taller a bar, the more communities of that size there are. Because the vertical axis is logarithmic, a bar of one unit (10⁰ = 1) corresponds to a single community, and each tick upward multiplies the count by ten. There is no reference line or threshold.

**What is observed**

Almost all communities (about 800 out of 822) fall in the very first interval, that of small sizes. The next few intervals contain about ten, then a few units of communities (2 to 5 bars). After that come isolated bars of height 1 between 10,000 and 20,000 channels, then a last isolated bar, far right, near 55,000 channels: the largest community (55,655 channels, or 20.8% of channels). The distribution is therefore extremely skewed: a long tail of isolated very large communities, and a large number of small ones.

**Interpretation caveats**

The interval width is a plotting choice: it does not reflect a real threshold. The logarithmic scale makes bars of height 1 visible that would be invisible on a linear scale, but it visually exaggerates their importance. Size counts channels present in the forwarding graph, not their audience. A community is a statistical grouping of channels that forward to one another, not an organization. Source table: `communities_leiden.csv` (column `community_size`), and `community_summary.csv` for the totals.
""",
        "ru": """**Что показывает график**

Гистограмма размеров сообществ, найденных методом Лейдена. По горизонтали: размер сообщества (число каналов, линейная шкала, примерно от 0 до 55 000). По вертикали: число сообществ в каждом интервале размеров, логарифмическая шкала (от 10⁰ до 10³). Каждый столбец (один цвет, синий) объединяет сообщества, размер которых попадает в один интервал; всего 40 интервалов одинаковой ширины.

**Как читать**

Чем выше столбец, тем больше сообществ такого размера. Поскольку вертикальная ось логарифмическая, столбец высотой 10⁰ = 1 означает ровно одно сообщество, а каждое деление вверх увеличивает число в десять раз. Опорных линий и порогов на графике нет.

**Что видно**

Почти все сообщества (около 800 из 822) попадают в самый первый интервал, то есть имеют небольшой размер. Следующие интервалы содержат около десятка сообществ, затем по нескольку (столбцы высотой от 2 до 5). Дальше идут одиночные столбцы высотой 1 между 10 000 и 20 000 каналов, и последний одиночный столбец справа, около 55 000 каналов: это крупнейшее сообщество (55 655 каналов, 20,8 % всех каналов). Распределение сильно скошено: много мелких сообществ и несколько очень крупных, стоящих особняком.

**Меры предосторожности при интерпретации**

Ширина интервалов выбрана для построения и не отражает реального порога. Логарифмическая шкала делает заметными столбцы высотой 1, но визуально преувеличивает их вес. Размер считается в каналах графа пересылок, а не в аудитории. Сообщество — это статистическое объединение каналов, активно пересылающих друг друга, а не организация. Исходные таблицы: `communities_leiden.csv` (столбец `community_size`) и `community_summary.csv` для итоговых чисел.""",
    },
    "community_size_rank": {
        "fr": """**Ce que montre le graphique**

La taille de chaque communauté en fonction de son rang (1 = la plus grande), les deux axes étant en échelle logarithmique (log-log). Abscisse : rang de la communauté, de 1 à environ 10 000. Ordonnée : nombre de canaux de la communauté. La courbe bleue correspond à la partition Leiden retenue dans l'étude (822 communautés), un point par communauté. :red[À préciser : l'image contient aussi une courbe orange (autre méthode de détection, 7 867 communautés). Elle n'est pas commentée ici ; confirmer si elle doit rester visible ou être retirée du graphique.]

**Comment le lire**

Une courbe qui reste haute puis chute indique quelques grandes communautés suivies de nombreuses petites. Un palier horizontal correspond à plusieurs communautés de taille identique. Aucune ligne de référence n'est tracée.

**Ce qu'on observe**

Pour Leiden, la première communauté compte plus de 50 000 canaux, les deuxième et troisième environ 19 000, puis la taille décroît lentement jusqu'à environ 8 000 vers le rang 10. Entre les rangs 10 et 40, la courbe reste entre 8 000 et un millier de canaux ; vers le rang 40 à 50, elle chute nettement, de plusieurs centaines à quelques dizaines de canaux. Au-delà, la courbe décroît en escaliers (nombreuses communautés de même taille) jusqu'à un plancher de 2 canaux : aucune communauté ne compte un seul canal.

**Précautions d'interprétation**

Les paliers en fin de courbe viennent de tailles entières et très petites, non d'un phénomène réel. Le rang est lié au tri par taille : la communauté « 0 » est toujours la plus grande. Le nombre de communautés dépend du paramètre de résolution (voir la courbe de résolution). Tables sources : `communities_leiden.csv` et `community_summary.csv`.""",
        "en": """**What the chart shows**

The size of each community as a function of its rank (1 = the largest), with both axes on a logarithmic scale (log-log). X axis: community rank, from 1 to about 10,000. Y axis: number of channels in the community. The blue curve corresponds to the Leiden partition retained in the study (822 communities), one point per community. :red[To be clarified: the image also contains an orange curve (another detection method, 7,867 communities). It is not discussed here; confirm whether it should stay visible or be removed from the chart.]

**How to read it**

A curve that stays high and then drops indicates a few large communities followed by many small ones. A horizontal plateau corresponds to several communities of identical size. No reference line is drawn.

**What is observed**

For Leiden, the first community has more than 50,000 channels, the second and third about 19,000, then the size slowly decreases to about 8,000 around rank 10. Between ranks 10 and 40, the curve stays between 8,000 and a thousand channels; around rank 40 to 50, it drops sharply, from several hundred to a few dozen channels. Beyond that, the curve decreases in steps (many communities of the same size) down to a floor of 2 channels: no community has a single channel.

**Interpretation caveats**

The plateaus at the end of the curve come from very small integer sizes, not from a real phenomenon. The rank is tied to sorting by size: community "0" is always the largest. The number of communities depends on the resolution parameter (see the resolution curve). Source tables: `communities_leiden.csv` and `community_summary.csv`.
""",
        "ru": """**Что показывает график**

Размер каждого сообщества в зависимости от его ранга (1 = самое крупное); обе оси логарифмические (log-log). По горизонтали: ранг сообщества, от 1 примерно до 10 000. По вертикали: число каналов в сообществе. Синяя кривая соответствует разбиению методом Лейдена, принятому в исследовании (822 сообщества), одна точка на сообщество. :red[À préciser : на изображении есть и оранжевая кривая (другой метод выделения сообществ, 7 867 сообществ). Здесь она не комментируется; нужно решить, оставлять ли её на графике.]

**Как читать**

Кривая, которая сначала держится высоко, а затем резко падает, означает несколько крупных сообществ и множество мелких. Горизонтальная «ступенька» означает несколько сообществ одинакового размера. Опорных линий нет.

**Что видно**

Для метода Лейдена первое сообщество насчитывает более 50 000 каналов, второе и третье около 19 000, затем размер плавно убывает примерно до 8 000 к рангу 10. Между рангами 10 и 40 кривая остаётся в диапазоне от 8 000 до примерно тысячи каналов; около рангов 40–50 она заметно обрывается: с нескольких сотен до нескольких десятков каналов. Дальше кривая спускается ступенями (много сообществ одного размера) до минимума в 2 канала: сообществ из одного канала нет.

**Меры предосторожности при интерпретации**

Ступени в хвосте возникают из-за целых и очень малых размеров, это не реальное явление. Ранг определяется сортировкой по размеру: сообщество «0» всегда самое крупное. Число сообществ зависит от параметра разрешения (см. график зависимости от разрешения). Исходные таблицы: `communities_leiden.csv` и `community_summary.csv`.""",
    },
    "degree_distribution": {
        "fr": """**Ce que montre le graphique**

La distribution du degré des canaux, sous forme de fonction de répartition complémentaire (CCDF) en échelle log-log. Abscisse : le degré k d'un canal, c'est-à-dire le nombre de canaux distincts avec lesquels il échange des transferts (dans un sens ou dans l'autre, les liens A→B et B→A étant fusionnés). Ordonnée : P(degré ≥ k), la proportion de canaux dont le degré est au moins k. Une seule courbe (vert-gris), sur les canaux ayant au moins un lien.

**Comment le lire**

La courbe démarre à 1 (tous les canaux ont un degré ≥ 1) et décroît. Un point à 10⁻² signifie que 1 % des canaux ont au moins ce degré. Plus la courbe décroît lentement, plus les canaux très connectés (« hubs ») sont fréquents. Aucun seuil n'est tracé.

**Ce qu'on observe**

Environ la moitié des canaux ont un ou deux liens (la courbe passe à près de 0,5 vers k = 2), et environ 20 % ont au moins 10 liens. Un canal sur 25 environ dépasse 100 liens (valeur proche de 4×10⁻²), et un sur mille environ dépasse 1 000. La courbe n'est pas une droite : elle s'incurve, puis tombe plus vite à partir de quelques milliers de liens, jusqu'à un maximum voisin de 8 000. Le degré est donc très hétérogène : quelques canaux concentrent un nombre considérable de liens.

**Précautions d'interprétation**

Le degré mesure l'existence de liens, pas le volume de transferts ni l'influence. Les transferts répétés entre deux mêmes canaux ne comptent qu'une fois. Une forme courbe ne permet pas d'affirmer une loi de puissance. :red[À préciser : ce graphique est calculé directement à partir du graphe des transferts (table gold edges_monthly) et le script n'écrit pas de table CSV dédiée ; confirmer la table à citer.]""",
        "en": """**What the chart shows**

The distribution of channel degree, as a complementary cumulative distribution function (CCDF) on a log-log scale. X axis: the degree k of a channel, that is, the number of distinct channels with which it exchanges forwards (in either direction, the links A→B and B→A being merged). Y axis: P(degree ≥ k), the proportion of channels whose degree is at least k. A single curve (green-gray), over channels with at least one link.

**How to read it**

The curve starts at 1 (all channels have degree ≥ 1) and decreases. A point at 10⁻² means that 1% of channels have at least that degree. The more slowly the curve decreases, the more frequent highly connected channels ("hubs") are. No threshold is drawn.

**What is observed**

About half of channels have one or two links (the curve passes near 0.5 around k = 2), and about 20% have at least 10 links. About one channel in 25 exceeds 100 links (value close to 4×10⁻²), and about one in a thousand exceeds 1,000. The curve is not a straight line: it bends, then falls faster from a few thousand links onward, up to a maximum near 8,000. Degree is therefore very heterogeneous: a few channels concentrate a considerable number of links.

**Interpretation caveats**

Degree measures the existence of links, not the volume of forwards or influence. Repeated forwards between the same two channels count only once. A curved shape does not allow asserting a power law. :red[To be clarified: this chart is computed directly from the forwarding graph (gold table edges_monthly) and the script does not write a dedicated CSV table; confirm the table to cite.]
""",
        "ru": """**Что показывает график**

Распределение степеней каналов в виде дополнительной функции распределения (CCDF) в логарифмическом масштабе по обеим осям. По горизонтали: степень k канала, то есть число различных каналов, с которыми он связан пересылками (в любом направлении; связи A→B и B→A объединены). По вертикали: P(степень ≥ k), доля каналов, степень которых не меньше k. Одна кривая (серо-зелёная), по каналам, имеющим хотя бы одну связь.

**Как читать**

Кривая начинается с 1 (у всех каналов степень ≥ 1) и убывает. Точка на уровне 10⁻² означает, что у 1 % каналов степень не меньше этого значения. Чем медленнее убывает кривая, тем чаще встречаются сильно связанные каналы («хабы»). Порогов на графике нет.

**Что видно**

Примерно у половины каналов одна-две связи (кривая около 0,5 при k = 2), примерно у 20 % связей не меньше 10. Около одного канала из 25 имеет больше 100 связей (значение около 4×10⁻²), и примерно один из тысячи больше 1 000. Кривая не прямая: она изгибается и затем падает быстрее начиная с нескольких тысяч связей, до максимума около 8 000. То есть степени очень неоднородны: небольшое число каналов концентрирует очень много связей.

**Меры предосторожности при интерпретации**

Степень показывает наличие связей, а не объём пересылок и не влияние канала. Повторные пересылки между одной и той же парой каналов учитываются один раз. По изогнутой форме нельзя утверждать степенной закон. :red[À préciser : график строится напрямую по графу пересылок (таблица gold edges_monthly), отдельной CSV-таблицы скрипт для него не пишет; нужно уточнить, какую таблицу указывать.]""",
    },
    "flows_between_communities": {
        "fr": """**Ce que montre le graphique**

Une carte de chaleur (matrice) des transferts entre communautés. Chaque ligne est la communauté d'origine (celle du canal qui a écrit le message), chaque colonne la communauté de destination (celle du canal qui l'a transféré). Les communautés 0 à 14 sont les 15 plus grandes (0 = la plus grande) ; « other » regroupe toutes les autres. La couleur (du bleu très clair au bleu foncé, échelle de 0 à 1) donne la part des transferts sortants de la ligne qui arrivent dans la colonne ; chaque ligne totalise donc 100 %. Les pourcentages sont écrits dans les cases à partir de 10 %.

**Comment le lire**

La diagonale indique la part des transferts qui restent dans la communauté d'origine : plus elle est foncée, plus la communauté est fermée. Une case hors diagonale foncée signale un flux privilégié vers une autre communauté.

**Ce qu'on observe**

La diagonale domine partout : de 62 % (communauté 2) à 100 % (communauté 12), avec 98 % pour la communauté 9, 95 % pour la 3 et 92 % pour la 5. Les communautés 0 (82 %) et 8 (88 %) sont aussi très fermées. Les rares cases hors diagonale lisibles sont : 2 → 1 (13 %), 10 → 1 (15 %), 1 → other (10 %) et 4 → other (11 %). Les autres sont très pâles (moins de 10 %).

**Précautions d'interprétation**

Les parts sont normalisées par ligne : un petit nombre de transferts sortants peut donner un pourcentage élevé, et la matrice n'indique pas les volumes absolus. Les numéros n'ont pas de signification par eux-mêmes (ils ordonnent les communautés par taille). Il s'agit de comportements de transfert observés, non d'intentions. Table source : `community_flows_leiden.csv` (colonnes `origin_community`, `dest_community`, `share_of_origin_out`).""",
        "en": """**What the chart shows**

A heat map (matrix) of forwards between communities. Each row is the origin community (that of the channel that wrote the message), each column the destination community (that of the channel that forwarded it). Communities 0 to 14 are the 15 largest (0 = the largest); "other" groups all the others. The color (from very light blue to dark blue, scale from 0 to 1) gives the share of the row's outgoing forwards that arrive in the column; each row therefore totals 100%. Percentages are written in the cells from 10% upward.

**How to read it**

The diagonal indicates the share of forwards that stay within the origin community: the darker it is, the more closed the community. A dark off-diagonal cell signals a preferred flow toward another community.

**What is observed**

The diagonal dominates everywhere: from 62% (community 2) to 100% (community 12), with 98% for community 9, 95% for 3 and 92% for 5. Communities 0 (82%) and 8 (88%) are also very closed. The few legible off-diagonal cells are: 2 → 1 (13%), 10 → 1 (15%), 1 → other (10%) and 4 → other (11%). The others are very pale (under 10%).

**Interpretation caveats**

Shares are normalized by row: a small number of outgoing forwards can give a high percentage, and the matrix does not show absolute volumes. The numbers have no meaning in themselves (they order communities by size). These are observed forwarding behaviors, not intentions. Source table: `community_flows_leiden.csv` (columns `origin_community`, `dest_community`, `share_of_origin_out`).
""",
        "ru": """**Что показывает график**

Тепловая карта (матрица) пересылок между сообществами. Каждая строка — сообщество-источник (канал, написавший сообщение), каждый столбец — сообщество-получатель (канал, переславший его). Сообщества 0–14 — 15 крупнейших (0 — самое крупное); «other» объединяет все остальные. Цвет (от очень светло-синего до тёмно-синего, шкала от 0 до 1) показывает долю исходящих пересылок строки, которая приходится на столбец; сумма по каждой строке равна 100 %. Проценты подписаны в ячейках начиная с 10 %.

**Как читать**

Диагональ показывает долю пересылок, остающихся внутри сообщества-источника: чем темнее, тем более замкнуто сообщество. Тёмная ячейка вне диагонали означает выраженный поток в другое сообщество.

**Что видно**

Диагональ преобладает везде: от 62 % (сообщество 2) до 100 % (сообщество 12); у сообщества 9 — 98 %, у 3 — 95 %, у 5 — 92 %. Сообщества 0 (82 %) и 8 (88 %) тоже очень замкнуты. Заметные ячейки вне диагонали: 2 → 1 (13 %), 10 → 1 (15 %), 1 → other (10 %) и 4 → other (11 %). Остальные очень бледные (меньше 10 %).

**Меры предосторожности при интерпретации**

Доли нормированы по строкам: небольшое число исходящих пересылок может дать высокий процент, а абсолютные объёмы матрица не показывает. Номера сами по себе ничего не означают (они лишь упорядочивают сообщества по размеру). Это наблюдаемое поведение при пересылке, а не намерения. Исходная таблица: `community_flows_leiden.csv` (столбцы `origin_community`, `dest_community`, `share_of_origin_out`).""",
    },
    "resolution_curve": {
        "fr": """**Ce que montre le graphique**

Le nombre de communautés trouvées par Leiden selon la valeur du paramètre de résolution. Abscisse : résolution (0,5 ; 0,8 ; 1,0 ; 1,2 ; 1,5 ; 2,0). Ordonnée : nombre de communautés (échelle linéaire, de 730 à 820 environ). Chaque point est une exécution de Leiden sur le même graphe, reliés par une ligne orange.

**Comment le lire**

Une résolution plus élevée favorise en principe des communautés plus petites et plus nombreuses, une résolution plus basse des communautés plus grandes. Une courbe plate signifie que le découpage change peu avec le paramètre. La valeur retenue pour l'étude est 1,0.

**Ce qu'on observe**

La courbe n'est pas monotone. On passe d'environ 754 communautés à 0,5 à 809 à 0,8 et 822 à 1,0 (maximum), puis à 732 à 1,2 (minimum), puis 768 à 1,5 et environ 817 à 2,0. Le nombre varie donc dans une plage étroite, de 732 à 822, soit environ 12 %, alors que le tracé zoome sur cet intervalle et accentue les variations. D'après la table, la modularité reste elle aussi proche (environ 0,67 à 0,69) et la part des transferts internes baisse quand la résolution monte (0,84 à 0,5 ; 0,73 à 1,5).

**Précautions d'interprétation**

Chaque point correspond à une seule exécution (graine fixe 42), sans répétition : les écarts, notamment la chute à 1,2, peuvent venir du caractère heuristique de l'algorithme. :red[À préciser : l'origine de la chute à 1,2 n'est pas établie par les sources.] L'axe vertical ne part pas de zéro. Le nombre de communautés ne dit rien de leur taille. Table source : `resolution_curve.csv`.""",
        "en": """**What the chart shows**

The number of communities found by Leiden according to the value of the resolution parameter. X axis: resolution (0.5; 0.8; 1.0; 1.2; 1.5; 2.0). Y axis: number of communities (linear scale, from about 730 to 820). Each point is one Leiden run on the same graph, joined by an orange line.

**How to read it**

A higher resolution in principle favors smaller, more numerous communities, a lower resolution larger communities. A flat curve means the partition changes little with the parameter. The value retained for the study is 1.0.

**What is observed**

The curve is not monotonic. It goes from about 754 communities at 0.5 to 809 at 0.8 and 822 at 1.0 (maximum), then to 732 at 1.2 (minimum), then 768 at 1.5 and about 817 at 2.0. The number therefore varies within a narrow range, from 732 to 822, about 12%, while the plot zooms in on this interval and accentuates the variations. According to the table, modularity also stays close (about 0.67 to 0.69) and the share of internal forwards falls as resolution rises (0.84 at 0.5; 0.73 at 1.5).

**Interpretation caveats**

Each point corresponds to a single run (fixed seed 42), with no repetition: the differences, notably the drop at 1.2, may come from the heuristic nature of the algorithm. :red[To be clarified: the origin of the drop at 1.2 is not established by the sources.] The vertical axis does not start at zero. The number of communities says nothing about their size. Source table: `resolution_curve.csv`.
""",
        "ru": """**Что показывает график**

Число сообществ, найденных методом Лейдена, в зависимости от параметра разрешения. По горизонтали: разрешение (0,5; 0,8; 1,0; 1,2; 1,5; 2,0). По вертикали: число сообществ (линейная шкала, примерно от 730 до 820). Каждая точка — отдельный запуск алгоритма на том же графе; точки соединены оранжевой линией.

**Как читать**

Более высокое разрешение, как правило, даёт более мелкие и многочисленные сообщества, более низкое — более крупные. Плоская кривая означает, что разбиение слабо зависит от параметра. В исследовании используется значение 1,0.

**Что видно**

Кривая не монотонна. От примерно 754 сообществ при 0,5 она поднимается до 809 при 0,8 и 822 при 1,0 (максимум), затем падает до 732 при 1,2 (минимум), далее 768 при 1,5 и около 817 при 2,0. Число сообществ колеблется в узком диапазоне, от 732 до 822, то есть примерно на 12 %, при этом ось увеличивает этот диапазон и усиливает визуальный разброс. По таблице модулярность тоже остаётся близкой (около 0,67–0,69), а доля внутренних пересылок падает с ростом разрешения (0,84 при 0,5; 0,73 при 1,5).

**Меры предосторожности при интерпретации**

Каждая точка — один запуск (фиксированное зерно 42) без повторов, поэтому различия, особенно провал при 1,2, могут быть связаны с эвристической природой алгоритма. :red[À préciser : причина провала при 1,2 по имеющимся источникам не установлена.] Вертикальная ось начинается не с нуля. Число сообществ ничего не говорит об их размере. Исходная таблица: `resolution_curve.csv`.""",
    },
    "top_20_communities": {
        "fr": """**Ce que montre le graphique**

Un diagramme en barres des 20 plus grandes communautés Leiden. Abscisse : chaque communauté, classée de la plus grande à la plus petite ; l'étiquette est de la forme « Langue (part %, n = connus/taille) ». Ordonnée : nombre de canaux (échelle linéaire), avec la valeur écrite au-dessus de chaque barre. Toutes les barres ont la même couleur ; la langue n'apparaît que dans l'étiquette.

**Comment le lire**

Dans l'étiquette, la langue est la langue dominante parmi les canaux dont la langue est connue ; le pourcentage est sa part parmi ces canaux ; « n = a/b » signifie que la langue est connue pour a canaux sur b dans la communauté. Plus a/b est petit, moins le nom est fiable.

**Ce qu'on observe**

La plus grande communauté compte 55 655 canaux, soit près de trois fois la suivante (19 254 puis 18 784). Les tailles décroissent ensuite vers 2 591 à la vingtième place. Presque toutes les communautés sont russophones (part de 81 à 100 %), mais on voit aussi une communauté anglophone (68 %, 16 298 canaux), une ukrainophone (83 %, 13 763), une germanophone (91 %, 8 065) et une persanophone (99 %, 7 022). La langue n'est connue que pour une fraction des canaux : par exemple 822 sur 8 065 pour la communauté germanophone.

**Précautions d'interprétation**

Le nom par langue est une étiquette de lecture, pas la définition de la communauté : les communautés sont formées uniquement par les transferts. Quand la langue est connue pour peu de canaux, la part indiquée est peu représentative. Plusieurs communautés russophones distinctes existent : elles diffèrent par leur structure de transferts, non par leur langue. Tables sources : `community_names.csv` et `community_profiles_leiden.csv`.""",
        "en": """**What the chart shows**

A bar chart of the 20 largest Leiden communities. X axis: each community, ranked from largest to smallest; the label has the form "Language (share %, n = known/size)". Y axis: number of channels (linear scale), with the value written above each bar. All bars have the same color; the language appears only in the label.

**How to read it**

In the label, the language is the dominant language among channels whose language is known; the percentage is its share among those channels; "n = a/b" means the language is known for a channels out of b in the community. The smaller a/b, the less reliable the name.

**What is observed**

The largest community has 55,655 channels, nearly three times the next one (19,254, then 18,784). Sizes then decrease to 2,591 at twentieth place. Almost all communities are Russian-speaking (share of 81 to 100%), but there is also an English-speaking community (68%, 16,298 channels), a Ukrainian-speaking one (83%, 13,763), a German-speaking one (91%, 8,065) and a Persian-speaking one (99%, 7,022). The language is known for only a fraction of channels: for example 822 out of 8,065 for the German-speaking community.

**Interpretation caveats**

The language-based name is a reading label, not the definition of the community: communities are formed solely by forwards. When the language is known for few channels, the indicated share is not very representative. Several distinct Russian-speaking communities exist: they differ in their forwarding structure, not in their language. Source tables: `community_names.csv` and `community_profiles_leiden.csv`.
""",
        "ru": """**Что показывает график**

Столбчатая диаграмма 20 крупнейших сообществ, найденных методом Лейдена. По горизонтали: сообщества от самого крупного к самому мелкому; подпись имеет вид «Язык (доля %, n = известных/размер)». По вертикали: число каналов (линейная шкала), значение подписано над каждым столбцом. Все столбцы одного цвета; язык указан только в подписи.

**Как читать**

В подписи язык — это преобладающий язык среди каналов с известным языком; процент — его доля среди этих каналов; «n = a/b» означает, что язык известен для a каналов из b в сообществе. Чем меньше a/b, тем менее надёжно название.

**Что видно**

Крупнейшее сообщество насчитывает 55 655 каналов, это почти втрое больше следующего (19 254, затем 18 784). Далее размеры убывают до 2 591 на двадцатом месте. Почти все сообщества русскоязычные (доля 81–100 %), но среди них есть англоязычное (68 %, 16 298 каналов), украиноязычное (83 %, 13 763), немецкоязычное (91 %, 8 065) и персоязычное (99 %, 7 022). Язык известен лишь для части каналов: например, для 822 из 8 065 в немецкоязычном сообществе.

**Меры предосторожности при интерпретации**

Название по языку — это подпись для чтения, а не определение сообщества: сообщества формируются только по пересылкам. Если язык известен для малого числа каналов, указанная доля малорепрезентативна. Несколько отдельных русскоязычных сообществ различаются структурой пересылок, а не языком. Исходные таблицы: `community_names.csv` и `community_profiles_leiden.csv`.""",
    },
    "yearly_stability": {
        "fr": """**Ce que montre le graphique**

La stabilité de la structure en communautés d'une année à l'autre, mesurée par l'information mutuelle normalisée (NMI, de 0 à 1). Abscisse : année (2017 à 2024). Ordonnée : NMI, de 0 (partitions sans rapport) à 1 (partitions identiques). Courbe bleue : NMI entre la partition d'une année et celle de l'année précédente, calculée sur les canaux présents les deux années. Courbe orange : NMI entre deux exécutions de Leiden sur la même année avec des graines aléatoires différentes.

**Comment le lire**

La courbe orange sert de plafond de référence : elle mesure la part de désaccord due au seul caractère aléatoire de l'algorithme. La courbe bleue doit être comparée à ce plafond : plus l'écart est grand, plus le renouvellement entre années dépasse le simple bruit.

**Ce qu'on observe**

La courbe bleue reste dans une bande étroite, d'environ 0,48 à 0,54 pour toutes les années (de 2018 à 2024), sans tendance nette. La courbe orange est beaucoup plus haute : environ 1,0 en 2017, 0,98 en 2018, 0,91 en 2019, 0,95 en 2020, puis environ 0,85 à 0,86 de 2021 à 2024. L'écart d'environ 0,35 à 0,5 montre que le renouvellement d'une année à l'autre est réel et n'est pas un artefact du hasard.

**Précautions d'interprétation**

Le NMI entre années porte uniquement sur les canaux présents les deux années, et ce sous-ensemble varie (de 3 259 à 84 622 canaux). Il n'y a pas de valeur bleue pour 2017 (pas d'année précédente). La baisse du plafond orange indique que le découpage devient moins reproductible quand le graphe grandit. Table source : `yearly_communities.csv` (colonnes `nmi_prev`, `nmi_other_seed`).""",
        "en": """**What the chart shows**

The stability of the community structure from one year to the next, measured by normalized mutual information (NMI, from 0 to 1). X axis: year (2017 to 2024). Y axis: NMI, from 0 (unrelated partitions) to 1 (identical partitions). Blue curve: NMI between a year's partition and the previous year's, computed on channels present in both years. Orange curve: NMI between two Leiden runs on the same year with different random seeds.

**How to read it**

The orange curve serves as a reference ceiling: it measures the share of disagreement due to the algorithm's randomness alone. The blue curve should be compared with this ceiling: the larger the gap, the more the turnover between years exceeds mere noise.

**What is observed**

The blue curve stays in a narrow band, from about 0.48 to 0.54 for all years (2018 to 2024), with no clear trend. The orange curve is much higher: about 1.0 in 2017, 0.98 in 2018, 0.91 in 2019, 0.95 in 2020, then about 0.85 to 0.86 from 2021 to 2024. The gap of about 0.35 to 0.5 shows that the year-to-year turnover is real and not a chance artifact.

**Interpretation caveats**

The NMI between years covers only channels present in both years, and this subset varies (from 3,259 to 84,622 channels). There is no blue value for 2017 (no previous year). The decline of the orange ceiling indicates that the partition becomes less reproducible as the graph grows. Source table: `yearly_communities.csv` (columns `nmi_prev`, `nmi_other_seed`).
""",
        "ru": """**Что показывает график**

Устойчивость разбиения на сообщества от года к году, измеренная нормированной взаимной информацией (NMI, от 0 до 1). По горизонтали: год (2017–2024). По вертикали: NMI, от 0 (разбиения никак не связаны) до 1 (разбиения одинаковы). Синяя кривая: NMI между разбиением года и разбиением предыдущего года, по каналам, присутствующим в оба года. Оранжевая кривая: NMI между двумя запусками метода Лейдена на данных одного и того же года с разными случайными зёрнами.

**Как читать**

Оранжевая кривая служит верхней опорной границей: она показывает, какая часть расхождений вызвана только случайностью алгоритма. Синюю кривую нужно сравнивать с ней: чем больше разрыв, тем сильнее обновление между годами выходит за рамки простого шума.

**Что видно**

Синяя кривая держится в узкой полосе примерно от 0,48 до 0,54 для всех лет (2018–2024), без явного тренда. Оранжевая значительно выше: около 1,0 в 2017, 0,98 в 2018, 0,91 в 2019, 0,95 в 2020, затем примерно 0,85–0,86 с 2021 по 2024. Разрыв порядка 0,35–0,5 показывает, что обновление состава сообществ от года к году реально и не является артефактом случайности.

**Меры предосторожности при интерпретации**

NMI между годами считается только по каналам, присутствующим в оба года, и это подмножество меняется (от 3 259 до 84 622 каналов). Для 2017 года синей точки нет (нет предыдущего года). Снижение оранжевой границы говорит о том, что при росте графа разбиение хуже воспроизводится. Исходная таблица: `yearly_communities.csv` (столбцы `nmi_prev`, `nmi_other_seed`).""",
    },
    "yearly_structure": {
        "fr": """**Ce que montre le graphique**

Trois panneaux côte à côte, avec la même abscisse (année, de 2017 à 2024) et une ordonnée propre à chacun, en échelle linéaire. À gauche : nombre de canaux actifs, c'est-à-dire ayant au moins un lien de transfert cette année-là. Au centre : nombre de communautés Leiden calculées sur le graphe de cette année. À droite : modularité de cette partition annuelle. Un seul style de courbe bleue avec un point par année.

**Comment le lire**

Chaque année est analysée séparément avec les mêmes paramètres de Leiden. La modularité mesure à quel point les transferts sont concentrés à l'intérieur des communautés : plus elle est haute, plus les communautés sont nettement séparées. Attention : les trois axes verticaux sont différents, et l'axe de la modularité ne démarre pas à zéro (de 0,60 à 0,80).

**Ce qu'on observe**

Le réseau croît fortement : d'environ 5 800 canaux actifs en 2017 à environ 182 600 en 2024, avec une accélération à partir de 2022. Le nombre de communautés suit : environ 90 en 2017, 150 en 2018, 250 en 2020, 380 en 2021, 790 en 2022, 1 040 en 2023 et 1 664 en 2024. La modularité reste autour de 0,60 de 2017 à 2020, puis varie : 0,67 en 2021, 0,62 en 2022, 0,72 en 2023 et 0,80 en 2024. Le dernier est le plus élevé.

**Précautions d'interprétation**

La modularité n'est pas strictement comparable entre années, car elle dépend de la taille et de la densité du graphe. Elle n'est pas monotone (creux en 2022). Davantage de communautés peut refléter l'arrivée de nouveaux petits groupes plutôt qu'un éclatement des anciens. Le nombre de canaux actifs dépend aussi de la couverture du jeu de données. Table source : `yearly_communities.csv`.""",
        "en": """**What the chart shows**

Three side-by-side panels, with the same x axis (year, from 2017 to 2024) and a y axis specific to each, on a linear scale. Left: number of active channels, that is, having at least one forwarding link that year. Center: number of Leiden communities computed on that year's graph. Right: modularity of that yearly partition. A single blue curve style with one point per year.

**How to read it**

Each year is analyzed separately with the same Leiden parameters. Modularity measures how concentrated forwards are within communities: the higher it is, the more clearly separated the communities. Note: the three vertical axes are different, and the modularity axis does not start at zero (from 0.60 to 0.80).

**What is observed**

The network grows strongly: from about 5,800 active channels in 2017 to about 182,600 in 2024, with an acceleration from 2022. The number of communities follows: about 90 in 2017, 150 in 2018, 250 in 2020, 380 in 2021, 790 in 2022, 1,040 in 2023 and 1,664 in 2024. Modularity stays around 0.60 from 2017 to 2020, then varies: 0.67 in 2021, 0.62 in 2022, 0.72 in 2023 and 0.80 in 2024. The last is the highest.

**Interpretation caveats**

Modularity is not strictly comparable between years, because it depends on the size and density of the graph. It is not monotonic (dip in 2022). More communities may reflect the arrival of new small groups rather than a breakup of the old ones. The number of active channels also depends on the coverage of the dataset. Source table: `yearly_communities.csv`.
""",
        "ru": """**Что показывает график**

Три панели рядом: общая горизонтальная ось (год, 2017–2024) и своя вертикальная ось у каждой панели, линейная шкала. Слева: число активных каналов, то есть имеющих хотя бы одну связь-пересылку в данном году. В центре: число сообществ, найденных методом Лейдена на графе этого года. Справа: модулярность этого годового разбиения. Везде одна синяя линия с точкой на каждый год.

**Как читать**

Каждый год анализируется отдельно с одинаковыми параметрами метода Лейдена. Модулярность показывает, насколько пересылки сосредоточены внутри сообществ: чем она выше, тем чётче разделены сообщества. Обратите внимание: вертикальные оси у панелей разные, а ось модулярности начинается не с нуля (от 0,60 до 0,80).

**Что видно**

Сеть сильно растёт: примерно с 5 800 активных каналов в 2017 до примерно 182 600 в 2024, с ускорением с 2022 года. Число сообществ растёт так же: около 90 в 2017, 150 в 2018, 250 в 2020, 380 в 2021, 790 в 2022, 1 040 в 2023 и 1 664 в 2024. Модулярность около 0,60 в 2017–2020, затем колеблется: 0,67 в 2021, 0,62 в 2022, 0,72 в 2023 и 0,80 в 2024. Последнее значение самое высокое.

**Меры предосторожности при интерпретации**

Модулярность разных лет нельзя строго сравнивать, потому что она зависит от размера и плотности графа. Она не монотонна (провал в 2022). Рост числа сообществ может отражать появление новых малых групп, а не дробление прежних. Число активных каналов зависит и от полноты набора данных. Исходная таблица: `yearly_communities.csv`.""",
    },
}