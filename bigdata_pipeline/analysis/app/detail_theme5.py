DETAIL = {
    "score_distribution": {
        "fr": """**Ce que montre le graphique**
Chaque barre correspond à un nombre d'indicateurs déclenchés (« score » en abscisse : 0, 1, 2… 6). La hauteur donne le nombre de canaux ayant ce score, sur une échelle **logarithmique** (ordonnée de 1 à 100 000). Le score est simplement le nombre d'indicateurs de comportement (11 au maximum) plus l'indicateur de coordination (appartenance à un groupe coordonné dense) qui se sont déclenchés pour le canal. Toutes les barres ont la même couleur ; il n'y a pas de ligne de référence.

**Comment le lire**
Une barre haute à gauche signifie que la plupart des canaux ne déclenchent rien. Chaque pas vers la droite désigne des canaux cumulant davantage de signaux, donc plus atypiques. Comme l'échelle est logarithmique, une barre dix fois plus basse représente dix fois moins de canaux, même si l'écart visuel paraît modeste.

**Ce qu'on observe**
Environ 65 000 canaux n'ont aucun indicateur (65 587 d'après le rapport), environ 3 900 en ont un seul, environ 300 en ont deux, une centaine trois, une dizaine quatre, puis un seul canal à cinq et un seul à six. La décroissance est très rapide : au total 4 322 canaux (6,18 % des 69 909 évalués) ont au moins un indicateur, 419 au moins deux et 121 au moins trois.

**Précautions d'interprétation**
Un canal signalé n'est pas forcément malveillant : on décrit un comportement atypique, pas une intention. Les indicateurs se recoupent (un canal qui relaie vite depuis une seule source déclenche souvent deux indicateurs à la fois), donc le score mesure un cumul de signaux, pas une probabilité. Tables : `suspicious_channels.csv` (une ligne par canal avec score et raisons), `suspicious_summary.csv`.""",
        "en": """**What the chart shows**
Each bar corresponds to a number of triggered indicators ("score" on the x-axis: 0, 1, 2... 6). The height gives the number of channels with that score, on a **logarithmic** scale (y-axis from 1 to 100,000). The score is simply the number of behavior indicators (11 at most) plus the coordination indicator (membership in a dense coordinated group) that were triggered for the channel. All bars have the same color; there is no reference line.

**How to read it**
A tall bar on the left means that most channels trigger nothing. Each step to the right denotes channels accumulating more signals, hence more atypical ones. Because the scale is logarithmic, a bar ten times lower represents ten times fewer channels, even if the visual gap looks modest.

**What is observed**
About 65,000 channels have no indicator (65,587 according to the report), about 3,900 have just one, about 300 have two, around a hundred have three, around ten have four, then a single channel with five and a single one with six. The decline is very fast: in total 4,322 channels (6.18% of the 69,909 evaluated) have at least one indicator, 419 at least two and 121 at least three.

**Interpretation caveats**
A flagged channel is not necessarily malicious: what is described is atypical behavior, not intent. The indicators overlap (a channel that relays quickly from a single source often triggers two indicators at once), so the score measures an accumulation of signals, not a probability. Tables: `suspicious_channels.csv` (one row per channel with score and reasons), `suspicious_summary.csv`.""",
        "ru": """**Что показывает график**
Каждый столбец соответствует числу сработавших индикаторов («балл» по горизонтали: 0, 1, 2… 6). Высота — число каналов с таким баллом, шкала по вертикали **логарифмическая** (от 1 до 100 000). Балл — это сумма сработавших индикаторов поведения (всего их 11) и индикатора координации (участие в плотной скоординированной группе). Все столбцы одного цвета, опорных линий нет.

**Как читать**
Высокий столбец слева означает, что у большинства каналов не сработало ничего. Каждый шаг вправо — каналы с большим числом сигналов, то есть более нетипичные. Из-за логарифмической шкалы столбец, который вдвое ниже на глаз, может означать на порядок меньше каналов.

**Что видно**
Около 65 000 каналов без индикаторов (по отчёту — 65 587), около 3 900 с одним, около 300 с двумя, порядка сотни с тремя, около десятка с четырьмя, затем по одному каналу с пятью и шестью. Спад очень быстрый: всего хотя бы один индикатор у 4 322 каналов (6,18 % из 69 909 оценённых), два и более — у 419, три и более — у 121.

**Оговорки**
Отмеченный канал не обязательно вредоносный: описывается нетипичное поведение, а не намерение. Индикаторы пересекаются (быстрая пересылка из одного источника часто даёт сразу два срабатывания), поэтому балл — это накопление сигналов, а не вероятность. Таблицы: `suspicious_channels.csv` (канал, балл, причины), `suspicious_summary.csv`.""",
    },
    "indicator_counts": {
        "fr": """**Ce que montre le graphique**
Barres horizontales : une par indicateur, classées dans l'ordre du script (onze indicateurs de comportement, marqués « behav », puis l'indicateur de coordination « coord »). L'abscisse est le nombre de canaux signalés (échelle linéaire), la valeur étant écrite au bout de chaque barre. Une seule couleur, pas de ligne de référence. Les 69 909 canaux évalués servent de base.

**Comment le lire**
Une barre longue indique un critère qui se déclenche souvent, donc peu sélectif ; une barre courte indique un critère rare, donc plus discriminant. Les noms décrivent le critère : fast_relay (transferts très rapides, seuil de l'ordre de 44 % en moins de 10 s), single_source (90 % ou plus d'une seule source), round_clock (publication à toute heure), fixed_second (même seconde de la minute), daily_burst, views_gap, pure_relay (99 % ou plus de transferts), broad_instant, steady_delay, high_throughput, abrupt_volume, in_tight_group.

**Ce qu'on observe**
single_source domine (1 737 canaux), suivi de in_tight_group (959), fixed_second (663), round_clock (524) et fast_relay (394). Les plus rares sont views_gap (13), high_throughput (18), broad_instant (44), abrupt_volume (51) et daily_burst (62).

**Précautions d'interprétation**
Retransmettre un seul canal est courant et banal : single_source est le moins informatif. Un canal peut figurer dans plusieurs barres, on ne peut donc pas additionner les valeurs. Un canal signalé n'est pas forcément malveillant : c'est un comportement atypique, pas une intention. Tables : `indicator_summary.csv` (nombre et part par indicateur), `suspicious_channels.csv`.""",
        "en": """**What the chart shows**
Horizontal bars: one per indicator, sorted in the order of the script (eleven behavior indicators, marked "behav", then the coordination indicator "coord"). The x-axis is the number of flagged channels (linear scale), with the value written at the end of each bar. A single color, no reference line. The 69,909 evaluated channels serve as the base.

**How to read it**
A long bar indicates a criterion that triggers often, hence not very selective; a short bar indicates a rare, therefore more discriminating, criterion. The names describe the criterion: fast_relay (very fast forwards, threshold of about 44% in under 10 s), single_source (90% or more from a single source), round_clock (posting at any hour), fixed_second (same second of the minute), daily_burst, views_gap, pure_relay (99% or more forwards), broad_instant, steady_delay, high_throughput, abrupt_volume, in_tight_group.

**What is observed**
single_source dominates (1,737 channels), followed by in_tight_group (959), fixed_second (663), round_clock (524) and fast_relay (394). The rarest are views_gap (13), high_throughput (18), broad_instant (44), abrupt_volume (51) and daily_burst (62).

**Interpretation caveats**
Forwarding a single channel is common and unremarkable: single_source is the least informative. A channel can appear in several bars, so the values cannot be added up. A flagged channel is not necessarily malicious: it is atypical behavior, not intent. Tables: `indicator_summary.csv` (count and share per indicator), `suspicious_channels.csv`.""",
        "ru": """**Что показывает график**
Горизонтальные столбцы: по одному на индикатор, в порядке скрипта (одиннадцать индикаторов поведения с пометкой «behav», затем индикатор координации «coord»). По горизонтали — число отмеченных каналов (линейная шкала), значение подписано на конце столбца. Один цвет, опорных линий нет. База — 69 909 оценённых каналов.

**Как читать**
Длинный столбец — критерий срабатывает часто и потому малоизбирателен; короткий — критерий редкий и более показательный. Названия описывают критерий: fast_relay (очень быстрые пересылки, порог порядка 44 % быстрее 10 с), single_source (90 % и более из одного источника), round_clock (публикации в любое время суток), fixed_second (одна и та же секунда минуты), daily_burst, views_gap, pure_relay (99 % и более пересылок), broad_instant, steady_delay, high_throughput, abrupt_volume, in_tight_group.

**Что видно**
Лидирует single_source (1 737 каналов), далее in_tight_group (959), fixed_second (663), round_clock (524) и fast_relay (394). Самые редкие: views_gap (13), high_throughput (18), broad_instant (44), abrupt_volume (51) и daily_burst (62).

**Оговорки**
Пересылать один канал — обычное дело, поэтому single_source наименее информативен. Канал может входить в несколько столбцов, так что значения нельзя складывать. Отмеченный канал не обязательно вредоносный: это нетипичное поведение, а не намерение. Таблицы: `indicator_summary.csv` (число и доля по индикаторам), `suspicious_channels.csv`.""",
    },
    "fast_vs_source": {
        "fr": """**Ce que montre le graphique**
Nuage de points : chaque point est un canal. En abscisse, la part de ses transferts relayés moins de 10 secondes après le message d'origine (de 0 à 1) ; en ordonnée, la part de ses transferts qui vient de sa source principale (de 0 à 1). Les points gris (« all ») sont l'ensemble des canaux évalués, en transparence ; les points rouges (« 2+ flags ») sont ceux qui déclenchent au moins deux indicateurs.

**Comment le lire**
Plus un point est à droite, plus le canal relaie vite. Plus il est haut, plus il dépend d'une seule source. Le coin haut-droit désigne les canaux qui recopient presque instantanément un seul canal : profil des miroirs et des groupes de discussion liés. En bas à droite : relais très rapides mais alimentés par de nombreuses sources, typiques d'agrégateurs automatiques. Le grand nuage à gauche est le comportement ordinaire.

**Ce qu'on observe**
La masse grise se tasse contre l'axe gauche (presque aucun transfert rapide). Les points rouges se concentrent en haut à droite et forment aussi une diagonale nette, ainsi qu'un groupe dispersé en bas à droite. Le long du bord supérieur, beaucoup de canaux ont 100 % de leurs transferts depuis une seule source.

**Précautions d'interprétation**
Un canal signalé n'est pas forcément malveillant : un miroir de presse ou un chat de discussion lié se comporte ainsi. Les deux axes sont aussi des critères des indicateurs fast_relay et single_source, la superposition est donc en partie mécanique. :red[À préciser : le rapport russe indique que les points rouges de cette image reflètent un jeu de 6 indicateurs, antérieur à la liste actuelle de 12 ; l'image doit être régénérée pour confirmer ce que représente « 2+ flags ».] Tables : `suspicious_channels.csv` (colonnes share_fast10, top_origin_share, score), `indicator_summary.csv`.""",
        "en": """**What the chart shows**
Scatter plot: each point is a channel. On the x-axis, the share of its forwards relayed less than 10 seconds after the original message (from 0 to 1); on the y-axis, the share of its forwards that come from its main source (from 0 to 1). The gray points ("all") are all the evaluated channels, in transparency; the red points ("2+ flags") are those that trigger at least two indicators.

**How to read it**
The further right a point is, the faster the channel relays. The higher it is, the more it depends on a single source. The upper-right corner denotes channels that copy a single channel almost instantly: the profile of mirrors and linked discussion groups. At the bottom right: very fast relays fed by many sources, typical of automatic aggregators. The large cloud on the left is ordinary behavior.

**What is observed**
The gray mass is packed against the left axis (almost no fast forwards). The red points concentrate at the top right and also form a clear diagonal, as well as a scattered group at the bottom right. Along the top edge, many channels have 100% of their forwards from a single source.

**Interpretation caveats**
A flagged channel is not necessarily malicious: a press mirror or a linked discussion chat behaves this way. Both axes are also criteria of the fast_relay and single_source indicators, so the overlap is partly mechanical. :red[To be clarified: the Russian report states that the red points in this image reflect a set of 6 indicators, predating the current list of 12; the image must be regenerated to confirm what "2+ flags" represents.] Tables: `suspicious_channels.csv` (columns share_fast10, top_origin_share, score), `indicator_summary.csv`.""",
        "ru": """**Что показывает график**
Диаграмма рассеяния: каждая точка — канал. По горизонтали — доля его пересылок, сделанных менее чем через 10 секунд после исходного сообщения (от 0 до 1); по вертикали — доля пересылок из его главного источника (от 0 до 1). Серые полупрозрачные точки («all») — все оценённые каналы; красные («2+ flags») — каналы, у которых сработали не менее двух индикаторов.

**Как читать**
Чем правее точка, тем быстрее канал пересылает. Чем выше — тем сильнее зависимость от одного источника. Правый верхний угол — каналы, почти мгновенно копирующие один канал: профиль зеркал и связанных групп обсуждения. Внизу справа — очень быстрые каналы со многими источниками, характерные для автоматических агрегаторов. Большое облако слева — обычное поведение.

**Что видно**
Серая масса прижата к левой оси (быстрых пересылок почти нет). Красные точки сосредоточены в правом верхнем углу, образуют отчётливую диагональ и отдельную рассеянную группу внизу справа. Вдоль верхнего края у многих каналов 100 % пересылок идёт из одного источника.

**Оговорки**
Отмеченный канал не обязательно вредоносный: так ведут себя зеркала СМИ и связанные чаты обсуждения. Обе оси — это критерии индикаторов fast_relay и single_source, поэтому наложение отчасти механическое. :red[Требует уточнения: в русском отчёте сказано, что красные точки этого рисунка отражают набор из 6 индикаторов, предшествовавший нынешним 12; рисунок нужно перестроить, чтобы подтвердить, что означает «2+ flags».] Таблицы: `suspicious_channels.csv` (столбцы share_fast10, top_origin_share, score), `indicator_summary.csv`.""",
    },
    "fast_share_monthly": {
        "fr": """**Ce que montre le graphique**
Deux courbes mensuelles, de fin 2015 à septembre 2024. En abscisse, le mois (années marquées) ; en ordonnée, le pourcentage des transferts du mois relayés moins de 10 secondes (courbe rouge) ou moins de 60 secondes (courbe bleue) après le message d'origine. Seuls les mois comptant au moins 100 transferts sont tracés. Pas de ligne de référence.

**Comment le lire**
Une valeur haute signifie qu'une plus grande part des transferts est quasi instantanée, ce qui évoque des relais automatisés ou des miroirs plutôt qu'une réaction humaine. La courbe bleue contient la rouge (tout ce qui est fait en moins de 10 s l'est aussi en moins de 60 s).

**Ce qu'on observe**
La courbe rouge reste autour de 1 à 2 % de 2016 à 2019, puis monte par paliers : environ 3 à 4 % en 2023 et jusqu'à 5 % en 2024, avant un pic à environ 9,7 % en septembre 2024. La courbe bleue oscille surtout entre 10 et 14 %, avec des pointes en 2017 et début 2022, puis un saut à environ 22,6 % en septembre 2024. Les premiers mois (fin 2015) reposent sur peu de transferts et sont bruités, d'où le pic initial de la courbe bleue (environ 24 %).

**Précautions d'interprétation**
La hausse ne dit pas qui en est responsable : voir les graphiques sur septembre 2024 et sur l'exclusion des canaux sélectionnés. Un comportement rapide n'est pas une preuve d'automatisation malveillante. Table : `monthly_trend.csv` (colonnes fast10_pct, fast60_pct).""",
        "en": """**What the chart shows**
Two monthly curves, from late 2015 to September 2024. On the x-axis, the month (years marked); on the y-axis, the percentage of the month's forwards relayed less than 10 seconds (red curve) or less than 60 seconds (blue curve) after the original message. Only months with at least 100 forwards are plotted. No reference line.

**How to read it**
A high value means a larger share of forwards is near-instant, which suggests automated relays or mirrors rather than a human reaction. The blue curve contains the red one (anything done in under 10 s is also done in under 60 s).

**What is observed**
The red curve stays around 1 to 2% from 2016 to 2019, then rises in steps: about 3 to 4% in 2023 and up to 5% in 2024, before a peak of about 9.7% in September 2024. The blue curve mostly oscillates between 10 and 14%, with spikes in 2017 and early 2022, then a jump to about 22.6% in September 2024. The first months (late 2015) rest on few forwards and are noisy, hence the initial peak of the blue curve (about 24%).

**Interpretation caveats**
The increase does not say who is responsible: see the charts on September 2024 and on the exclusion of the selected channels. Fast behavior is not proof of malicious automation. Table: `monthly_trend.csv` (columns fast10_pct, fast60_pct).""",
        "ru": """**Что показывает график**
Две помесячные кривые, с конца 2015 до сентября 2024. По горизонтали — месяц (отмечены годы); по вертикали — процент пересылок месяца, сделанных менее чем через 10 секунд (красная кривая) или менее чем через 60 секунд (синяя кривая) после исходного сообщения. Нанесены только месяцы, в которых не меньше 100 пересылок. Опорных линий нет.

**Как читать**
Высокое значение означает, что большая доля пересылок почти мгновенная; это скорее похоже на автоматические пересылки или зеркала, чем на реакцию человека. Синяя кривая включает красную (всё, что быстрее 10 с, быстрее и 60 с).

**Что видно**
Красная кривая держится около 1–2 % в 2016–2019 годах, затем растёт ступенями: около 3–4 % в 2023 и до 5 % в 2024 году, а в сентябре 2024 — пик около 9,7 %. Синяя в основном колеблется между 10 и 14 %, с всплесками в 2017 и в начале 2022 года, и в сентябре 2024 подскакивает примерно до 22,6 %. Первые месяцы (конец 2015) опираются на малое число пересылок и шумны, отсюда начальный пик синей кривой (около 24 %).

**Оговорки**
Рост не показывает, кто за него отвечает: см. графики по сентябрю 2024 и по исключению отобранных каналов. Быстрое поведение не доказывает вредоносную автоматизацию. Таблица: `monthly_trend.csv` (столбцы fast10_pct, fast60_pct).""",
    },
    "cascades_monthly": {
        "fr": """**Ce que montre le graphique**
Barres mensuelles, de 2016 à septembre 2024. L'abscisse est le mois du message d'origine ; l'ordonnée, un nombre de cascades. Une cascade est un message d'origine relayé au moins 10 fois. Les barres grises donnent toutes les cascades du mois ; les barres rouges, tracées par-dessus à partir de zéro (elles ne sont pas empilées), comptent celles dont au moins 80 % des relais arrivent dans les 10 premières minutes.

**Comment le lire**
La barre grise mesure l'ampleur du phénomène de relais en masse ; la part rouge dit combien de ces cascades sont « explosives », c'est-à-dire presque entièrement consommées en quelques minutes. Plus la part rouge est grande par rapport à la grise, plus les cascades sont rapides.

**Ce qu'on observe**
Avant 2020, les cascades sont très peu nombreuses. Leur nombre grimpe fortement dès 2021-2022, avec un pic à près de 10 000 au début de 2022, puis un niveau de 3 000 à 5 000 par mois. Le rouge reste faible (quelques centaines) presque partout, sauf en juillet 2024 (3 327 sur 9 141) et surtout en septembre 2024 : 5 964 sur 11 958, soit environ la moitié (49,9 %).

**Précautions d'interprétation**
Le mois est celui de la publication d'origine, pas des relais. Une cascade rapide peut venir de miroirs ou de discussions liées plutôt que d'une action concertée. Un canal signalé n'est pas forcément malveillant ; on décrit un comportement atypique. Table : `monthly_trend.csv` (colonnes n_cascades et n_tight, issues de la table gold `cascades`).""",
        "en": """**What the chart shows**
Monthly bars, from 2016 to September 2024. The x-axis is the month of the original message; the y-axis, a number of cascades. A cascade is an original message relayed at least 10 times. The gray bars give all the cascades of the month; the red bars, drawn on top starting from zero (they are not stacked), count those where at least 80% of the relays arrive within the first 10 minutes.

**How to read it**
The gray bar measures the scale of the mass-relay phenomenon; the red part says how many of these cascades are "explosive", that is, almost entirely consumed within a few minutes. The larger the red part relative to the gray, the faster the cascades.

**What is observed**
Before 2020, cascades are very few. Their number climbs sharply from 2021-2022, with a peak of nearly 10,000 in early 2022, then a level of 3,000 to 5,000 per month. The red stays low (a few hundred) almost everywhere, except in July 2024 (3,327 out of 9,141) and above all in September 2024: 5,964 out of 11,958, about half (49.9%).

**Interpretation caveats**
The month is that of the original publication, not of the relays. A fast cascade may come from mirrors or linked discussions rather than from concerted action. A flagged channel is not necessarily malicious; atypical behavior is being described. Table: `monthly_trend.csv` (columns n_cascades and n_tight, from the gold table `cascades`).""",
        "ru": """**Что показывает график**
Помесячные столбцы, с 2016 до сентября 2024. По горизонтали — месяц исходного сообщения; по вертикали — число каскадов. Каскад — исходное сообщение, пересланное не менее 10 раз. Серые столбцы — все каскады месяца; красные, нарисованные поверх от нуля (не поставленные друг на друга), — каскады, у которых не менее 80 % пересылок приходится на первые 10 минут.

**Как читать**
Серый столбец показывает масштаб массовых пересылок; красная часть — сколько из этих каскадов «взрывные», то есть почти целиком укладываются в несколько минут. Чем больше красная доля относительно серой, тем быстрее каскады.

**Что видно**
До 2020 года каскадов совсем мало. С 2021–2022 годов их число резко растёт, с пиком почти 10 000 в начале 2022 года, затем держится на уровне 3 000–5 000 в месяц. Красная часть почти везде невелика (несколько сотен), кроме июля 2024 (3 327 из 9 141) и особенно сентября 2024: 5 964 из 11 958, то есть около половины (49,9 %).

**Оговорки**
Месяц — это месяц исходной публикации, а не пересылок. Быстрый каскад может создаваться зеркалами или связанными обсуждениями, а не согласованным действием. Отмеченный канал не обязательно вредоносный; описывается нетипичное поведение. Таблица: `monthly_trend.csv` (столбцы n_cascades и n_tight, получены из gold-таблицы `cascades`).""",
    },
    "fast_trend_excluding": {
        "fr": """**Ce que montre le graphique**
Deux courbes mensuelles. En abscisse, le mois ; en ordonnée, le pourcentage de transferts relayés moins de 10 secondes après l'original. La courbe rouge (« all channels ») utilise tous les transferts ; la bleue (« without the selected channels ») refait le même calcul en retirant les transferts faits par les canaux sélectionnés comme miroirs rapides (canaux qui relaient vite et presque tout depuis une seule source). Les deux courbes viennent de la même table de chaînes, elles sont donc comparables entre elles.

**Comment le lire**
Si les courbes se superposent, les canaux retirés pèsent peu. Plus l'écart rouge-bleu est grand, plus ces canaux expliquent la part de transferts rapides du mois. Si la courbe bleue monte encore, la hausse vient d'autres canaux.

**Ce qu'on observe**
Les deux courbes sont confondues jusqu'en 2022 environ (autour de 1 à 3 %). L'écart apparaît ensuite, de l'ordre de 0,3 à 0,5 point en 2023-2024. Au pic de septembre 2024, la rouge atteint environ 9,7 % et la bleue environ 8,4 % : la hausse persiste sans ces canaux.

**Précautions d'interprétation**
Le retrait ne décrit pas qui est à l'origine du reste de la hausse, ni pourquoi. Un canal signalé n'est pas forcément malveillant. :red[À préciser : (1) la valeur bleue lue sur l'image (environ 8,4 %) correspond à l'exclusion des seules discussions liées ou possibles (8,37 % d'après le rapport), alors que le rapport donne 7,83 % pour l'exclusion des 137 canaux ; l'ensemble exclu pour cette image doit être confirmé ; (2) les deux courbes retombent à 0 au tout premier et au tout dernier mois, probablement des mois quasi vides, à confirmer.] Table : `fast_trend_excluding.csv` (colonnes fast10_pct_all, fast10_pct_without, share_of_fast10_from_selected_pct).""",
        "en": """**What the chart shows**
Two monthly curves. On the x-axis, the month; on the y-axis, the percentage of forwards relayed less than 10 seconds after the original. The red curve ("all channels") uses all forwards; the blue one ("without the selected channels") redoes the same calculation while removing the forwards made by the channels selected as fast mirrors (channels that relay quickly and almost everything from a single source). Both curves come from the same chains table, so they are comparable with each other.

**How to read it**
If the curves overlap, the removed channels weigh little. The larger the red-blue gap, the more these channels explain the month's share of fast forwards. If the blue curve still rises, the increase comes from other channels.

**What is observed**
The two curves coincide until about 2022 (around 1 to 3%). The gap then appears, on the order of 0.3 to 0.5 points in 2023-2024. At the September 2024 peak, the red reaches about 9.7% and the blue about 8.4%: the increase persists without these channels.

**Interpretation caveats**
The removal does not describe who is behind the rest of the increase, nor why. A flagged channel is not necessarily malicious. :red[To be clarified: (1) the blue value read from the image (about 8.4%) corresponds to the exclusion of only the linked or possible discussions (8.37% according to the report), whereas the report gives 7.83% for the exclusion of the 137 channels; the excluded set for this image must be confirmed; (2) both curves fall back to 0 in the very first and the very last month, probably nearly empty months, to be confirmed.] Table: `fast_trend_excluding.csv` (columns fast10_pct_all, fast10_pct_without, share_of_fast10_from_selected_pct).""",
        "ru": """**Что показывает график**
Две помесячные кривые. По горизонтали — месяц; по вертикали — процент пересылок, сделанных менее чем через 10 секунд после оригинала. Красная («all channels») считается по всем пересылкам; синяя («without the selected channels») — тот же расчёт без пересылок, сделанных каналами, отобранными как быстрые зеркала (каналы, быстро пересылающие почти всё из одного источника). Обе кривые строятся по одной таблице цепочек, поэтому их можно сравнивать между собой.

**Как читать**
Если кривые совпадают, исключённые каналы почти ни на что не влияют. Чем больше разрыв между красной и синей, тем больше быстрых пересылок месяца объясняют эти каналы. Если синяя всё равно растёт, рост обеспечивают другие каналы.

**Что видно**
До 2022 года кривые практически совпадают (около 1–3 %). Затем появляется разрыв порядка 0,3–0,5 пункта в 2023–2024 годах. На пике сентября 2024 красная доходит примерно до 9,7 %, синяя — примерно до 8,4 %: рост сохраняется и без этих каналов.

**Оговорки**
Исключение не объясняет, кто и почему создаёт остальной рост. Отмеченный канал не обязательно вредоносный. :red[Требует уточнения: (1) синее значение на рисунке (около 8,4 %) соответствует исключению только связанных и возможных обсуждений (8,37 % по отчёту), тогда как отчёт даёт 7,83 % для исключения всех 137 каналов; нужно подтвердить, какой набор исключён на этом рисунке; (2) обе кривые падают до 0 в самом первом и самом последнем месяце — вероятно, это почти пустые месяцы, нужно подтвердить.] Таблица: `fast_trend_excluding.csv` (столбцы fast10_pct_all, fast10_pct_without, share_of_fast10_from_selected_pct).""",
    },
    "coordinated_groups": {
        "fr": """**Ce que montre le graphique**
Barres horizontales : les 15 plus grands groupes coordonnés, classés de 1 à 15 (ordonnée). L'abscisse donne le nombre de canaux du groupe (échelle linéaire, 0 à environ 280). À droite de chaque barre, l'étiquette indique le nombre de canaux (« ch. ») et le total de messages partagés (« shared »), somme sur les paires de canaux. Une paire est retenue si elle partage au moins 5 messages avec un écart médian d'au plus 60 s ; un groupe est un ensemble de canaux reliés par de telles paires. Une seule couleur.

**Comment le lire**
La longueur donne la taille, pas la cohésion : un grand groupe peut être une simple chaîne de canaux liés. La densité (part des paires possibles réellement liées) n'est pas sur le graphique ; elle figure dans la table.

**Ce qu'on observe**
Le groupe 1 compte 278 canaux, le groupe 2 130, puis 87, 70, 61, 54, 49… jusqu'à 26 canaux pour le groupe 15. Les messages partagés varient énormément : environ 1,05 million pour le groupe 1, environ 1,15 million pour le groupe 2, mais seulement 1 340 pour le groupe 9 (42 canaux) ; le groupe 11 (37 canaux) en partage environ 95 000.

**Précautions d'interprétation**
D'après le rapport, le groupe 1 a une densité de 0,019 : c'est une chaîne, pas un groupe soudé. Les groupes denses (au moins 5 canaux, densité d'au moins 0,5) sont 127 et réunissent 959 canaux. Une coordination peut venir d'un outil de publication commun, d'un réseau éditorial ou d'une automatisation, sans distinction possible ici. Un canal membre n'est pas forcément malveillant. Tables : `coordinated_groups.csv` (808 groupes), `coordinated_members.csv`.""",
        "en": """**What the chart shows**
Horizontal bars: the 15 largest coordinated groups, ranked from 1 to 15 (y-axis). The x-axis gives the number of channels in the group (linear scale, 0 to about 280). To the right of each bar, the label indicates the number of channels ("ch.") and the total number of shared messages ("shared"), summed over channel pairs. A pair is retained if it shares at least 5 messages with a median gap of at most 60 s; a group is a set of channels linked by such pairs. A single color.

**How to read it**
The length gives the size, not the cohesion: a large group may be a mere chain of linked channels. The density (share of possible pairs actually linked) is not on the chart; it appears in the table.

**What is observed**
Group 1 has 278 channels, group 2 has 130, then 87, 70, 61, 54, 49... down to 26 channels for group 15. The shared messages vary enormously: about 1.05 million for group 1, about 1.15 million for group 2, but only 1,340 for group 9 (42 channels); group 11 (37 channels) shares about 95,000.

**Interpretation caveats**
According to the report, group 1 has a density of 0.019: it is a chain, not a tightly knit group. The dense groups (at least 5 channels, density of at least 0.5) number 127 and bring together 959 channels. Coordination may come from a shared publishing tool, an editorial network or automation, with no way to tell them apart here. A member channel is not necessarily malicious. Tables: `coordinated_groups.csv` (808 groups), `coordinated_members.csv`.""",
        "ru": """**Что показывает график**
Горизонтальные столбцы: 15 крупнейших скоординированных групп, пронумерованных от 1 до 15 (по вертикали). По горизонтали — число каналов в группе (линейная шкала, от 0 до примерно 280). Справа от каждого столбца подпись: число каналов («ch.») и суммарное число общих сообщений («shared»), сложенное по парам каналов. Пара учитывается, если у неё не менее 5 общих сообщений при медианной разнице не более 60 с; группа — это набор каналов, связанных такими парами. Один цвет.

**Как читать**
Длина показывает размер, но не сплочённость: большая группа может быть просто цепочкой связанных каналов. Плотность (доля реально связанных пар из всех возможных) на графике не показана, она есть в таблице.

**Что видно**
В группе 1 — 278 каналов, в группе 2 — 130, затем 87, 70, 61, 54, 49… и 26 каналов в группе 15. Число общих сообщений сильно различается: около 1,05 млн у группы 1, около 1,15 млн у группы 2, но всего 1 340 у группы 9 (42 канала); группа 11 (37 каналов) делит около 95 000.

**Оговорки**
По отчёту плотность группы 1 равна 0,019: это цепочка, а не сплочённая группа. Плотных групп (не менее 5 каналов, плотность не менее 0,5) — 127, в них 959 каналов. Координация может объясняться общим инструментом публикации, редакционной сетью или автоматизацией; здесь их различить нельзя. Канал-участник не обязательно вредоносный. Таблицы: `coordinated_groups.csv` (808 групп), `coordinated_members.csv`.""",
    },
    "mirror_delay": {
        "fr": """**Ce que montre le graphique**
Histogramme. En abscisse, le délai médian, en secondes, entre la publication du canal source et le transfert fait par le canal sélectionné (délai vers sa source principale) ; en ordonnée, le nombre de canaux dans chaque intervalle. Les canaux sélectionnés sont ceux qui relaient au moins 44 % de leurs transferts en moins de 10 s et au moins 90 % depuis une source unique (au moins 30 transferts). Une seule couleur ; l'abscisse est plafonnée à 120 s, mais aucune valeur ne s'en approche.

**Comment le lire**
Une barre haute signale beaucoup de canaux avec le même délai typique. Un délai identique chez de nombreux canaux est un trait de fonctionnement mécanique (par exemple le renvoi automatique d'un canal vers son groupe de discussion).

**Ce qu'on observe**
Tous les délais médians sont inférieurs ou égaux à environ 15 secondes. Un pic net se détache à environ 3 secondes (environ 50 canaux, sur 137 selon le rapport), puis des effectifs de 5 à 11 canaux entre 0 et 12 s, et quelques canaux à 13-15 s. Une dizaine de canaux ont un délai médian de 0 s, c'est-à-dire dans la même seconde.

**Précautions d'interprétation**
Le graphique ne dit pas de quel type est chaque canal (discussion liée, relais instantané, autre) : cette classification est dans la table, déduite du titre et du délai, sans vérification du contenu. Les miroirs de presse et relais officiels se comportent de même, donc un canal signalé n'est pas forcément malveillant. Tables : `fast_mirror_channels.csv` (colonnes delay_median_s, delay_iqr_s, kind), `fast_mirror_review.csv`.""",
        "en": """**What the chart shows**
Histogram. On the x-axis, the median delay, in seconds, between the publication by the source channel and the forward made by the selected channel (delay to its main source); on the y-axis, the number of channels in each bin. The selected channels are those that relay at least 44% of their forwards in under 10 s and at least 90% from a single source (at least 30 forwards). A single color; the x-axis is capped at 120 s, but no value comes close to it.

**How to read it**
A tall bar signals many channels with the same typical delay. An identical delay across many channels is a trait of mechanical operation (for example, the automatic sending of a channel's messages to its discussion group).

**What is observed**
All median delays are less than or equal to about 15 seconds. A sharp peak stands out at about 3 seconds (about 50 channels, out of 137 according to the report), then counts of 5 to 11 channels between 0 and 12 s, and a few channels at 13-15 s. Around ten channels have a median delay of 0 s, that is, within the same second.

**Interpretation caveats**
The chart does not say what type each channel is (linked discussion, instant relay, other): this classification is in the table, deduced from the title and the delay, without verification of the content. Press mirrors and official relays behave the same way, so a flagged channel is not necessarily malicious. Tables: `fast_mirror_channels.csv` (columns delay_median_s, delay_iqr_s, kind), `fast_mirror_review.csv`.""",
        "ru": """**Что показывает график**
Гистограмма. По горизонтали — медианная задержка в секундах между публикацией в канале-источнике и пересылкой отобранным каналом (задержка относительно главного источника); по вертикали — число каналов в каждом интервале. Отобраны каналы, которые не менее 44 % пересылок делают быстрее 10 с и не менее 90 % берут из одного источника (минимум 30 пересылок). Один цвет; шкала по горизонтали ограничена 120 с, но значений рядом с этим пределом нет.

**Как читать**
Высокий столбец — много каналов с одинаковой типичной задержкой. Одинаковая задержка у множества каналов — признак механической работы (например, автоматическая отправка сообщений канала в связанный чат обсуждения).

**Что видно**
Все медианные задержки не превышают примерно 15 секунд. Чётко выделяется пик около 3 секунд (около 50 каналов из 137 по отчёту), далее по 5–11 каналов в диапазоне 0–12 с и несколько каналов на 13–15 с. Около десятка каналов имеют медиану 0 с, то есть пересылают в ту же секунду.

**Оговорки**
График не показывает тип каждого канала (связанное обсуждение, мгновенная пересылка, другое): эта классификация есть в таблице, выводится из названия и задержки и не проверяет содержание. Зеркала СМИ и официальные ретрансляторы ведут себя так же, поэтому отмеченный канал не обязательно вредоносный. Таблицы: `fast_mirror_channels.csv` (столбцы delay_median_s, delay_iqr_s, kind), `fast_mirror_review.csv`.""",
    },
    "mirror_families": {
        "fr": """**Ce que montre le graphique**
Barres horizontales : une barre par « famille de miroirs », c'est-à-dire par canal source suivi presque instantanément par au moins 3 des canaux sélectionnés (même sélection que pour le graphique des délais). L'ordonnée identifie la source par son numéro ; l'abscisse donne le nombre de canaux qui la suivent. L'étiquette à droite précise ce nombre et le délai médian, en secondes. Une seule couleur.

**Comment le lire**
Une barre longue signale une source copiée par de nombreux miroirs. Un délai médian proche de 0 s indique des copies dans la même seconde.

**Ce qu'on observe**
Une seule famille atteint le seuil : la source 1295892133, suivie par 3 canaux avec un délai médian de 0 s. Les autres miroirs sélectionnés (137 au total selon le rapport) suivent chacun une source qui n'a pas trois suiveurs ou plus dans la sélection, et n'apparaissent donc pas ici.

**Précautions d'interprétation**
Le graphique est très pauvre : il ne permet pas de conclure à des réseaux de miroirs structurés. Un canal source suivi par plusieurs miroirs n'est pas forcément concerné par une manœuvre : une agence de presse ou un canal officiel est volontiers recopié. L'identifiant est le numéro du canal, sans titre affiché ici. Un canal signalé n'est pas forcément malveillant. Tables : `fast_mirror_families.csv` (top_source, n_followers, relays_total, delay_median_s, first_month, last_month), `fast_mirror_channels.csv`.""",
        "en": """**What the chart shows**
Horizontal bars: one bar per "mirror family", that is, per source channel followed almost instantly by at least 3 of the selected channels (same selection as for the delay chart). The y-axis identifies the source by its number; the x-axis gives the number of channels that follow it. The label on the right specifies this number and the median delay, in seconds. A single color.

**How to read it**
A long bar signals a source copied by many mirrors. A median delay close to 0 s indicates copies within the same second.

**What is observed**
Only one family reaches the threshold: source 1295892133, followed by 3 channels with a median delay of 0 s. The other selected mirrors (137 in total according to the report) each follow a source that does not have three or more followers in the selection, and therefore do not appear here.

**Interpretation caveats**
The chart is very sparse: it does not allow concluding that structured mirror networks exist. A source channel followed by several mirrors is not necessarily involved in a maneuver: a news agency or an official channel is readily copied. The identifier is the channel number, with no title displayed here. A flagged channel is not necessarily malicious. Tables: `fast_mirror_families.csv` (top_source, n_followers, relays_total, delay_median_s, first_month, last_month), `fast_mirror_channels.csv`.""",
        "ru": """**Что показывает график**
Горизонтальные столбцы: по одному на «семейство зеркал», то есть на канал-источник, за которым почти мгновенно следуют не менее 3 отобранных каналов (тот же отбор, что и на графике задержек). По вертикали источник обозначен номером; по горизонтали — число следующих за ним каналов. Подпись справа указывает это число и медианную задержку в секундах. Один цвет.

**Как читать**
Длинный столбец — источник, который копирует много зеркал. Медианная задержка около 0 с означает копирование в ту же секунду.

**Что видно**
Порог проходит только одно семейство: источник 1295892133, за которым следуют 3 канала с медианной задержкой 0 с. Остальные отобранные зеркала (всего 137 по отчёту) следуют за источниками, у которых в отборе меньше трёх подписчиков, и поэтому здесь не показаны.

**Оговорки**
График очень скуден: он не позволяет говорить о структурированных сетях зеркал. Источник, за которым следуют несколько зеркал, не обязательно замешан в манипуляции: информационные агентства и официальные каналы часто копируют. Идентификатор — это номер канала, название здесь не выводится. Отмеченный канал не обязательно вредоносный. Таблицы: `fast_mirror_families.csv` (top_source, n_followers, relays_total, delay_median_s, first_month, last_month), `fast_mirror_channels.csv`.""",
    },
    "month_drivers_concentration": {
        "fr": """**Ce que montre le graphique**
Courbe de concentration pour septembre 2024. En abscisse (échelle **logarithmique**, de 1 à environ 3 000), le rang des canaux, classés du plus au moins actif en transferts rapides (moins de 10 s après l'original) ; en ordonnée, la part cumulée, en pourcentage, des transferts rapides du mois produits par les canaux jusqu'à ce rang. La courbe part du premier canal et atteint 100 % quand tous les canaux (2 824 participants) sont comptés. Pas de ligne de référence.

**Comment le lire**
Plus la courbe monte vite à gauche, plus la production de transferts rapides est concentrée sur quelques canaux. Une courbe qui monte lentement indiquerait un phénomène diffus.

**Ce qu'on observe**
La courbe démarre haut : le premier canal fournit environ 25 % des transferts rapides du mois (25,4 % d'après le rapport), les 10 premiers environ 42 %. Elle franchit 50 % vers 20 canaux, environ 80 % à 100 canaux et dépasse 90 % à quelques centaines. Le rapport précise que 11 canaux suffisent pour la moitié de la hausse elle-même (127 554 transferts rapides de plus qu'en août, de 38 331 à 165 885).

**Précautions d'interprétation**
Le graphique dit qui et combien, pas pourquoi : il ne distingue ni miroirs, ni discussions liées, ni agrégateurs. Le premier canal est cité par le rapport (Ukraine Reality), mais cela décrit un comportement atypique, pas une intention. Tables : `month_drivers_summary.csv` (parts des 1, 10, 50, 100 premiers canaux), `month_drivers_channels.csv`, `month_drivers_sources.csv`.""",
        "en": """**What the chart shows**
Concentration curve for September 2024. On the x-axis (**logarithmic** scale, from 1 to about 3,000), the rank of the channels, sorted from most to least active in fast forwards (under 10 s after the original); on the y-axis, the cumulative share, in percent, of the month's fast forwards produced by the channels up to that rank. The curve starts from the first channel and reaches 100% when all channels (2,824 participants) are counted. No reference line.

**How to read it**
The faster the curve rises on the left, the more the production of fast forwards is concentrated in a few channels. A slowly rising curve would indicate a diffuse phenomenon.

**What is observed**
The curve starts high: the first channel supplies about 25% of the month's fast forwards (25.4% according to the report), the first 10 about 42%. It crosses 50% at around 20 channels, about 80% at 100 channels and exceeds 90% at a few hundred. The report specifies that 11 channels are enough for half of the increase itself (127,554 more fast forwards than in August, from 38,331 to 165,885).

**Interpretation caveats**
The chart says who and how much, not why: it distinguishes neither mirrors, nor linked discussions, nor aggregators. The first channel is named in the report (Ukraine Reality), but this describes atypical behavior, not intent. Tables: `month_drivers_summary.csv` (shares of the top 1, 10, 50, 100 channels), `month_drivers_channels.csv`, `month_drivers_sources.csv`.""",
        "ru": """**Что показывает график**
Кривая концентрации для сентября 2024. По горизонтали (**логарифмическая** шкала, от 1 до примерно 3 000) — ранг каналов, упорядоченных от самого активного к наименее активному по быстрым пересылкам (быстрее 10 с после оригинала); по вертикали — накопленная доля быстрых пересылок месяца в процентах, приходящаяся на каналы до этого ранга. Кривая начинается с первого канала и доходит до 100 %, когда учтены все каналы (2 824 участника). Опорных линий нет.

**Как читать**
Чем быстрее кривая растёт слева, тем сильнее быстрые пересылки сосредоточены в нескольких каналах. Медленный рост означал бы рассеянное явление.

**Что видно**
Кривая стартует высоко: первый канал даёт около 25 % быстрых пересылок месяца (25,4 % по отчёту), первые 10 — около 42 %. Отметку 50 % она проходит примерно на 20 каналах, около 80 % — на 100 каналах и превышает 90 % на нескольких сотнях. Согласно отчёту, половину самого роста (на 127 554 быстрых пересылки больше, чем в августе: с 38 331 до 165 885) дают 11 каналов.

**Оговорки**
График показывает, кто и сколько, но не почему: он не различает зеркала, связанные обсуждения и агрегаторы. Первый канал назван в отчёте (Ukraine Reality), но это описание нетипичного поведения, а не намерения. Таблицы: `month_drivers_summary.csv` (доли первых 1, 10, 50, 100 каналов), `month_drivers_channels.csv`, `month_drivers_sources.csv`.""",
    },
}