# -*- coding: utf-8 -*-
DETAIL = {
    "chain_size_distribution": {
        "fr": """**Ce que montre le graphique**

Chaque barre regroupe les messages d'origine selon le nombre de relais (transferts) dont ils ont fait l'objet : 1, 2, 3 à 5, 6 à 10, 11 à 50, 51 à 100, 101 à 1000, plus de 1000. L'abscisse est cette classe de taille ; l'ordonnée est le nombre de messages d'origine, en échelle logarithmique (chaque graduation vaut dix fois la précédente). Au-dessus de chaque barre figurent l'effectif et sa part du total. Une seule couleur est utilisée.

**Comment le lire**

Une barre haute à gauche signifie que la plupart des messages ne voyagent pas loin ; plus on va vers la droite, plus la chaîne de transferts est large. Comme l'échelle est logarithmique, une barre deux fois plus basse en apparence peut représenter des centaines de fois moins de messages : il faut lire les effectifs affichés, pas seulement les hauteurs.

**Ce qu'on observe**

Environ 15,8 millions de messages d'origine (77,1 %) ne sont transférés qu'une seule fois, 2,7 millions (13,1 %) deux fois, 1,5 million (7,3 %) de 3 à 5 fois. La décroissance est très rapide : environ 2 800 messages entre 51 et 100 relais, 351 entre 101 et 1000, et seulement 3 au-delà de 1000. Le rapport donne une moyenne de 1,54 transfert par message pour un maximum de 4 809.

**Précautions d'interprétation**

Seul l'auteur d'origine est conservé par Telegram : un relais pointe directement vers sa source, les maillons intermédiaires (A, puis B, puis C) ne sont pas observés. La « taille de chaîne » est donc un nombre de relais, pas une profondeur. Seuls les transferts de niveau A (message d'origine connu) sont comptés. Table : `chain_size_distribution.csv`.""",
        "en": """**What the chart shows**

Each bar groups the original messages by the number of relays (forwards) they received: 1, 2, 3 to 5, 6 to 10, 11 to 50, 51 to 100, 101 to 1000, more than 1000. The x-axis is this size class; the y-axis is the number of original messages, on a logarithmic scale (each tick is ten times the previous one). Above each bar are the count and its share of the total. A single color is used.

**How to read it**

A tall bar on the left means most messages do not travel far; the further right, the wider the chain of forwards. Because the scale is logarithmic, a bar that looks twice as low can represent hundreds of times fewer messages: read the displayed counts, not just the heights.

**What is observed**

About 15.8 million original messages (77.1%) are forwarded only once, 2.7 million (13.1%) twice, 1.5 million (7.3%) 3 to 5 times. The decline is very rapid: about 2,800 messages between 51 and 100 relays, 351 between 101 and 1000, and only 3 beyond 1000. The report gives a mean of 1.54 forwards per message for a maximum of 4,809.

**Interpretation caveats**

Telegram keeps only the original author: a relay points directly to its source, and the intermediate links (A, then B, then C) are not observed. The "chain size" is therefore a number of relays, not a depth. Only level A forwards (original message known) are counted. Table: `chain_size_distribution.csv`.""",
        "ru": """**Что показывает график**

Каждый столбец объединяет исходные сообщения по числу их ретрансляций (пересылок): 1, 2, 3–5, 6–10, 11–50, 51–100, 101–1000, более 1000. По оси X откладывается класс размера, по оси Y — число исходных сообщений в логарифмическом масштабе (каждое деление в десять раз больше предыдущего). Над столбцами подписаны абсолютное число и доля от общего количества. Используется один цвет.

**Как читать**

Высокий столбец слева означает, что большинство сообщений распространяются недалеко; чем правее, тем шире цепочка пересылок. Поскольку шкала логарифмическая, столбец, кажущийся лишь немного ниже, может соответствовать в сотни раз меньшему числу сообщений, поэтому нужно ориентироваться на подписанные значения, а не только на высоту.

**Что видно**

Около 15,8 млн исходных сообщений (77,1 %) переслано всего один раз, около 2,7 млн (13,1 %) — дважды, около 1,5 млн (7,3 %) — от 3 до 5 раз. Далее убывание очень быстрое: около 2 800 сообщений имеют от 51 до 100 ретрансляций, 351 — от 101 до 1000 и только 3 — более 1000. В отчёте указано в среднем 1,54 пересылки на сообщение при максимуме 4 809.

**Ограничения интерпретации**

Telegram сохраняет только исходного автора: ретрансляция указывает прямо на источник, промежуточные звенья (A, затем B, затем C) не наблюдаются. Поэтому «размер цепочки» — это число ретрансляций, а не глубина. Учитываются только пересылки уровня A (исходное сообщение известно). Таблица: `chain_size_distribution.csv`.""",
    },
    "delay_by_year": {
        "fr": """**Ce que montre le graphique**

Deux courbes en fonction de l'année du relais (abscisse, 2015 à 2024). L'ordonnée est une part de relais, entre 0 et 1. La courbe bleue (ronds) donne la part des relais publiés moins d'une heure après le message d'origine ; la courbe orange (carrés) la part publiée moins d'un jour après. Échelle linéaire.

**Comment le lire**

Plus une courbe est haute, plus la diffusion est rapide cette année-là. L'écart entre les deux courbes correspond aux relais situés entre une heure et un jour. Une baisse signifie que davantage de relais arrivent tardivement.

**Ce qu'on observe**

La part sous une heure passe d'environ 0,45 en 2015 à un maximum d'environ 0,63 en 2018, puis redescend progressivement à environ 0,50 en 2024. La part sous un jour monte d'environ 0,68 en 2015 à environ 0,94 de 2018 à 2022, puis baisse à environ 0,88 en 2024. Les deux courbes évoluent donc dans le même sens, avec un recul visible après 2022.

**Précautions d'interprétation**

Le délai est déduit de la date inscrite dans l'en-tête du transfert et de la date du relais ; il n'est pas mesuré directement. Les années 2015 et 2016 reposent sur très peu de relais (877 et 16 566, contre environ 9,8 millions en 2024) : leurs valeurs sont peu stables. L'année est celle du relais, pas celle du message d'origine. La cause du recul récent n'est pas établie ici. Table : `delay_by_year.csv`.""",
        "en": """**What the chart shows**

Two curves as a function of the relay year (x-axis, 2015 to 2024). The y-axis is a share of relays, between 0 and 1. The blue curve (circles) gives the share of relays published less than one hour after the original message; the orange curve (squares) the share published less than one day after. Linear scale.

**How to read it**

The higher a curve, the faster the spread that year. The gap between the two curves corresponds to relays between one hour and one day. A decline means more relays arrive late.

**What is observed**

The share under one hour rises from about 0.45 in 2015 to a maximum of about 0.63 in 2018, then gradually falls back to about 0.50 in 2024. The share under one day climbs from about 0.68 in 2015 to about 0.94 from 2018 to 2022, then drops to about 0.88 in 2024. Both curves thus move in the same direction, with a visible decline after 2022.

**Interpretation caveats**

The delay is deduced from the date in the forward header and the date of the relay; it is not measured directly. The years 2015 and 2016 rest on very few relays (877 and 16,566, versus about 9.8 million in 2024): their values are unstable. The year is that of the relay, not that of the original message. The cause of the recent decline is not established here. Table: `delay_by_year.csv`.""",
        "ru": """**Что показывает график**

Две кривые по годам ретрансляции (ось X, 2015–2024). По оси Y — доля ретрансляций от 0 до 1. Синяя кривая (кружки) — доля ретрансляций, опубликованных менее чем через час после исходного сообщения; оранжевая (квадраты) — менее чем через сутки. Шкала линейная.

**Как читать**

Чем выше кривая, тем быстрее распространялись сообщения в этом году. Разрыв между кривыми — это ретрансляции с задержкой от одного часа до суток. Снижение означает, что больше ретрансляций появляется с опозданием.

**Что видно**

Доля в пределах часа растёт примерно с 0,45 в 2015 году до максимума около 0,63 в 2018 году, затем постепенно снижается примерно до 0,50 в 2024 году. Доля в пределах суток растёт примерно с 0,68 в 2015 году до около 0,94 в 2018–2022 годах, а к 2024 году падает примерно до 0,88. Обе кривые меняются согласованно, после 2022 года заметен спад.

**Ограничения интерпретации**

Задержка вычисляется по дате в заголовке пересылки и дате ретрансляции, а не измеряется напрямую. Данные за 2015 и 2016 годы опираются на очень малое число ретрансляций (877 и 16 566 против примерно 9,8 млн в 2024 году), поэтому значения нестабильны. Год — это год ретрансляции, а не исходного сообщения. Причина недавнего спада здесь не установлена. Таблица: `delay_by_year.csv`.""",
    },
    "delay_distribution": {
        "fr": """**Ce que montre le graphique**

Histogramme des délais entre le message d'origine et son relais. L'abscisse est la classe de délai (avant l'original, moins de 1 min, 1 à 10 min, 10 à 60 min, 1 à 24 h, 1 à 7 jours, 7 à 30 jours, plus de 30 jours). L'ordonnée est une part (échelle linéaire). Barres bleues : tous les relais, la part se calcule sur l'ensemble des relais. Barres orange : le premier relais de chaque message d'origine, la part se calcule sur les messages d'origine.

**Comment le lire**

Comparer les deux couleurs d'une même classe : si l'orange dépasse le bleu, les premiers relais sont plus rapides que l'ensemble des relais. Les barres de chaque couleur somment à 1.

**Ce qu'on observe**

La classe la plus haute est « 1 à 24 h » : environ 0,37 pour tous les relais et 0,32 pour les premiers relais. Environ 0,13 des relais (0,16 des premiers relais) arrivent en moins d'une minute, environ 0,19 (0,22) entre 1 et 10 minutes, environ 0,22 entre 10 et 60 minutes. Au-delà d'un jour, les parts sont faibles : environ 0,06 entre 1 et 7 jours, environ 0,01 entre 7 et 30 jours et environ 0,015 au-delà. La classe « avant l'original » est vide.

**Précautions d'interprétation**

Délais déduits de la date de l'en-tête de transfert et de la date du relais, au pas de la seconde. Aucun relais négatif n'est observé, ce qui est cohérent avec la définition mais ne prouve rien sur la fiabilité des horodatages. Les classes ont des largeurs très différentes. Table : `delay_distribution.csv`.""",
        "en": """**What the chart shows**

Histogram of the delays between the original message and its relay. The x-axis is the delay class (before the original, under 1 min, 1 to 10 min, 10 to 60 min, 1 to 24 h, 1 to 7 days, 7 to 30 days, more than 30 days). The y-axis is a share (linear scale). Blue bars: all relays, the share is computed over all relays. Orange bars: the first relay of each original message, the share is computed over original messages.

**How to read it**

Compare the two colors within a class: if orange exceeds blue, first relays are faster than relays as a whole. The bars of each color sum to 1.

**What is observed**

The highest class is "1 to 24 h": about 0.37 for all relays and 0.32 for first relays. About 0.13 of relays (0.16 of first relays) arrive in under a minute, about 0.19 (0.22) between 1 and 10 minutes, about 0.22 between 10 and 60 minutes. Beyond one day, the shares are small: about 0.06 between 1 and 7 days, about 0.01 between 7 and 30 days and about 0.015 beyond. The "before the original" class is empty.

**Interpretation caveats**

Delays are deduced from the forward header date and the relay date, to the second. No negative relay is observed, which is consistent with the definition but proves nothing about the reliability of the timestamps. The classes have very different widths. Table: `delay_distribution.csv`.""",
        "ru": """**Что показывает график**

Гистограмма задержек между исходным сообщением и его ретрансляцией. По оси X — класс задержки (до оригинала, менее 1 мин, 1–10 мин, 10–60 мин, 1–24 ч, 1–7 суток, 7–30 суток, более 30 суток). По оси Y — доля (линейная шкала). Синие столбцы — все ретрансляции (доля считается от всех ретрансляций). Оранжевые — первая ретрансляция каждого исходного сообщения (доля считается от числа исходных сообщений).

**Как читать**

Сравнивайте два цвета в одном классе: если оранжевый столбец выше синего, первые ретрансляции происходят быстрее, чем ретрансляции в целом. Сумма столбцов каждого цвета равна 1.

**Что видно**

Самый высокий класс — «1–24 ч»: около 0,37 для всех ретрансляций и около 0,32 для первых. Менее чем через минуту приходит около 0,13 ретрансляций (0,16 для первых), через 1–10 минут — около 0,19 (0,22), через 10–60 минут — около 0,22. После суток доли малы: около 0,06 для 1–7 суток, около 0,01 для 7–30 суток и около 0,015 для более чем 30 суток. Класс «до оригинала» пуст.

**Ограничения интерпретации**

Задержки вычисляются по дате в заголовке пересылки и дате ретрансляции с точностью до секунды. Отрицательных задержек нет, что согласуется с определением, но ничего не говорит о надёжности временных меток. Ширина классов сильно различается. Таблица: `delay_distribution.csv`.""",
    },
    "source_concentration": {
        "fr": """**Ce que montre le graphique**

Une courbe de concentration (de type Lorenz). L'abscisse est la part des canaux sources, classés du plus relayé au moins relayé (de 0 à 1). L'ordonnée est la part cumulée de l'ensemble des relais détenue par ces canaux. La ligne grise en pointillés (« equal shares ») représente le cas où tous les canaux sources seraient relayés autant les uns que les autres.

**Comment le lire**

Plus la courbe bleue s'écarte de la diagonale vers le coin supérieur gauche, plus les relais sont concentrés sur un petit nombre de sources. Une courbe confondue avec la diagonale indiquerait une répartition uniforme.

**Ce qu'on observe**

La courbe monte presque verticalement au départ puis s'aplatit. D'après la table : les 0,1 % de canaux les plus relayés (260 canaux) concentrent environ 27 % des relais, 1 % (2 603 canaux) environ 58 %, 5 % environ 82 % et 10 % environ 90 %. La moitié des canaux sources détient plus de 99 % des relais, l'autre moitié moins de 1 %. Le jeu compte 260 256 canaux sources.

**Précautions d'interprétation**

Le classement porte sur les canaux d'origine des messages relayés dans le jeu de données, pas sur l'audience des canaux. Un canal à beaucoup de relais n'est pas forcément « influent » au sens large : seuls les transferts de niveau A sont comptés. Aucun maillon intermédiaire n'est visible. Table : `source_concentration.csv` (calculée à partir de la liste complète des sources, dont `top_sources.csv` donne les 50 premières).""",
        "en": """**What the chart shows**

A concentration curve (Lorenz type). The x-axis is the share of source channels, ranked from most relayed to least relayed (from 0 to 1). The y-axis is the cumulative share of all relays held by these channels. The dashed gray line ("equal shares") represents the case where all source channels would be relayed equally.

**How to read it**

The further the blue curve departs from the diagonal toward the upper-left corner, the more relays are concentrated on a small number of sources. A curve coinciding with the diagonal would indicate a uniform distribution.

**What is observed**

The curve rises almost vertically at first, then flattens. According to the table: the top 0.1% most relayed channels (260 channels) concentrate about 27% of relays, 1% (2,603 channels) about 58%, 5% about 82% and 10% about 90%. Half of the source channels hold more than 99% of relays, the other half less than 1%. The dataset has 260,256 source channels.

**Interpretation caveats**

The ranking covers the origin channels of relayed messages in the dataset, not the audience of the channels. A channel with many relays is not necessarily "influential" in the broad sense: only level A forwards are counted. No intermediate link is visible. Table: `source_concentration.csv` (computed from the full list of sources, of which `top_sources.csv` gives the top 50).""",
        "ru": """**Что показывает график**

Кривая концентрации (типа кривой Лоренца). По оси X — доля каналов-источников, упорядоченных от наиболее ретранслируемых к наименее (от 0 до 1). По оси Y — накопленная доля всех ретрансляций, приходящаяся на эти каналы. Серая пунктирная линия («equal shares») соответствует случаю, когда все каналы-источники ретранслируются одинаково часто.

**Как читать**

Чем сильнее синяя кривая отклоняется от диагонали к левому верхнему углу, тем больше ретрансляций сосредоточено у небольшого числа источников. Совпадение с диагональю означало бы равномерное распределение.

**Что видно**

Кривая почти вертикально поднимается в начале, затем выравнивается. По таблице: 0,1 % самых ретранслируемых каналов (260 каналов) дают около 27 % ретрансляций, 1 % (2 603 канала) — около 58 %, 5 % — около 82 %, 10 % — около 90 %. Половина каналов-источников даёт более 99 % ретрансляций, другая половина — менее 1 %. Всего в данных 260 256 каналов-источников.

**Ограничения интерпретации**

Рейтинг построен по каналам — авторам ретранслированных сообщений в данной выборке, а не по аудитории каналов. Много ретрансляций не означает «влиятельность» в широком смысле: учитываются только пересылки уровня A. Промежуточные звенья не видны. Таблица: `source_concentration.csv` (считается по полному списку источников; первые 50 даны в `top_sources.csv`).""",
    },
    "source_verification": {
        "fr": """**Ce que montre le graphique**

Quatre barres verticales, chacune donnant une part de relais (ordonnée, de 0 à 1, valeur écrite au-dessus). Pour les transferts de niveau A, on vérifie la source dans le jeu de données : « origin channel in corpus » (le canal source a des messages dans le jeu), « origin post found » (le message d'origine lui-même s'y trouve), « date identical » (la date de l'en-tête est identique à celle du message retrouvé) et « date within 60s » (à moins d'une minute près). Une seule couleur.

**Comment le lire**

Une barre haute signifie que cette vérification réussit pour une grande part des relais. Les deux dernières barres se lisent par rapport à la deuxième : elles ne concernent que les messages d'origine effectivement retrouvés.

**Ce qu'on observe**

Le canal source est présent pour environ 85,0 % des relais, mais le message d'origine n'est retrouvé que pour environ 47,1 %. Parmi les messages retrouvés, la date de l'en-tête est identique dans la quasi-totalité des cas : les trois barres affichent 47,1 %. D'après la table, seuls 102 messages d'origine présentent un écart de plus d'une minute.

**Précautions d'interprétation**

Un message d'origine absent du jeu n'est pas la preuve qu'il n'a jamais existé : il peut avoir été supprimé, publié hors de la période collectée ou jamais collecté. Environ 15 % des relais proviennent de canaux jamais collectés, traçables jusqu'à leur identifiant seulement. Les parts sont calculées par relais, non par message d'origine (la table donne aussi les deux). Table : `source_verification.csv`.""",
        "en": """**What the chart shows**

Four vertical bars, each giving a share of relays (y-axis, from 0 to 1, value written above). For level A forwards, the source is checked in the dataset: "origin channel in corpus" (the source channel has messages in the dataset), "origin post found" (the original message itself is there), "date identical" (the header date is identical to that of the message found) and "date within 60s" (within one minute). A single color.

**How to read it**

A tall bar means this check succeeds for a large share of relays. The last two bars are read relative to the second: they concern only the original messages actually found.

**What is observed**

The source channel is present for about 85.0% of relays, but the original message is found for only about 47.1%. Among the messages found, the header date is identical in almost all cases: the three bars show 47.1%. According to the table, only 102 original messages show a gap of more than one minute.

**Interpretation caveats**

An original message absent from the dataset is not proof that it never existed: it may have been deleted, published outside the collected period or never collected. About 15% of relays come from channels that were never collected, traceable only to their identifier. Shares are computed per relay, not per original message (the table gives both). Table: `source_verification.csv`.""",
        "ru": """**Что показывает график**

Четыре вертикальных столбца, каждый показывает долю ретрансляций (ось Y, от 0 до 1, значение подписано сверху). Для пересылок уровня A источник проверяется по набору данных: «origin channel in corpus» (у канала-источника есть сообщения в данных), «origin post found» (само исходное сообщение есть в данных), «date identical» (дата в заголовке совпадает с датой найденного сообщения) и «date within 60s» (совпадает с точностью до минуты). Один цвет.

**Как читать**

Высокий столбец означает, что проверка прошла для большой доли ретрансляций. Два последних столбца нужно читать относительно второго: они относятся только к исходным сообщениям, которые действительно найдены.

**Что видно**

Канал-источник присутствует в данных примерно для 85,0 % ретрансляций, но само исходное сообщение найдено лишь примерно для 47,1 %. Среди найденных сообщений дата в заголовке практически всегда совпадает: три столбца показывают 47,1 %. По таблице расхождение более чем на минуту имеют только 102 исходных сообщения.

**Ограничения интерпретации**

Отсутствие исходного сообщения в данных не доказывает, что его никогда не было: оно могло быть удалено, опубликовано вне собранного периода или просто не собрано. Около 15 % ретрансляций приходится на каналы, которые не были собраны вовсе, поэтому прослеживаются только до идентификатора. Доли считаются по ретрансляциям, а не по исходным сообщениям (в таблице есть оба варианта). Таблица: `source_verification.csv`.""",
    },
    "top_sources": {
        "fr": """**Ce que montre le graphique**

Barres horizontales des 20 canaux sources les plus relayés. En ordonnée : l'identifiant numérique du canal, suivi de sa langue entre parenthèses (d'après le fichier des langues). En abscisse : le nombre de relais de leurs messages (échelle linéaire), écrit à droite de chaque barre. Les canaux sont classés du plus relayé (en haut) au moins relayé (en bas). Une seule couleur.

**Comment le lire**

La longueur de la barre est le total de relais obtenus par tous les messages d'origine du canal ; le rang donne l'ordre d'importance comme source. Un grand total peut venir de beaucoup de messages peu relayés ou de quelques messages très relayés.

**Ce qu'on observe**

Le premier canal compte environ 278 000 relais, le deuxième environ 258 000, puis une chute à environ 166 000 et 163 000. Le vingtième se situe à environ 73 000. Dix-neuf des vingt canaux sont marqués « ru » ; un seul, environ 87 000 relais, est marqué « uk ». Selon la table, le premier canal représente environ 0,88 % de tous les relais.

**Précautions d'interprétation**

Les canaux ne sont désignés que par leur identifiant, sans nom. Le classement porte sur les relais observés dans le jeu de données, pas sur l'audience, et seuls les transferts de niveau A sont comptés. La langue provient d'un fichier externe, certaines pouvant être inférées. Table : `top_sources.csv` (50 lignes, les 20 premières sont tracées).""",
        "en": """**What the chart shows**

Horizontal bars of the 20 most relayed source channels. On the y-axis: the numeric identifier of the channel, followed by its language in parentheses (from the languages file). On the x-axis: the number of relays of their messages (linear scale), written to the right of each bar. Channels are ranked from most relayed (top) to least relayed (bottom). A single color.

**How to read it**

The bar length is the total of relays obtained by all the channel's original messages; the rank gives the order of importance as a source. A large total can come from many lightly relayed messages or from a few heavily relayed ones.

**What is observed**

The first channel has about 278,000 relays, the second about 258,000, then a drop to about 166,000 and 163,000. The twentieth is at about 73,000. Nineteen of the twenty channels are marked "ru"; only one, with about 87,000 relays, is marked "uk". According to the table, the first channel accounts for about 0.88% of all relays.

**Interpretation caveats**

Channels are designated only by their identifier, without a name. The ranking covers relays observed in the dataset, not audience, and only level A forwards are counted. The language comes from an external file, and some may be inferred. Table: `top_sources.csv` (50 rows, the first 20 are plotted).""",
        "ru": """**Что показывает график**

Горизонтальные столбцы для 20 наиболее ретранслируемых каналов-источников. По оси Y — числовой идентификатор канала и в скобках его язык (по файлу языков). По оси X — число ретрансляций их сообщений (линейная шкала), значение подписано справа от столбца. Каналы упорядочены от наиболее ретранслируемого (сверху) к менее (снизу). Один цвет.

**Как читать**

Длина столбца — суммарное число ретрансляций всех исходных сообщений канала; место в рейтинге показывает значимость как источника. Большой итог может складываться из множества слабо ретранслируемых сообщений или из нескольких очень популярных.

**Что видно**

Первый канал набрал около 278 000 ретрансляций, второй — около 258 000, затем идёт спад до примерно 166 000 и 163 000. Двадцатый канал — около 73 000. Девятнадцать из двадцати каналов помечены «ru»; один (около 87 000 ретрансляций) — «uk». По таблице первый канал даёт около 0,88 % всех ретрансляций.

**Ограничения интерпретации**

Каналы обозначены только идентификаторами, без названий. Рейтинг строится по ретрансляциям, наблюдаемым в данных, а не по аудитории, и учитываются только пересылки уровня A. Язык берётся из внешнего файла, часть языков может быть выведена. Таблица: `top_sources.csv` (50 строк, на графике первые 20).""",
    },
    "traceability_levels": {
        "fr": """**Ce que montre le graphique**

Barres empilées par année du transfert (abscisse, 2015 à 2024). L'ordonnée est la part des messages transférés (de 0 à 1) ; chaque barre totalise 1. Couleurs : bleu = niveau A (depuis un canal, message d'origine connu, traçable jusqu'au message), orange = B (depuis un canal, numéro du message manquant, traçable jusqu'au canal), vert = C (depuis un utilisateur, la source est une personne), rouge = D (origine masquée par les paramètres de confidentialité, source inconnue).

**Comment le lire**

Plus la part bleue est grande, plus les transferts peuvent être rattachés à leur message d'origine. Le vert et le rouge représentent les transferts dont la source n'est pas un canal identifiable.

**Ce qu'on observe**

En 2015, le niveau A représente environ 30 % des transferts, le niveau C environ 70 %. En 2016, A atteint environ 54 %, puis environ 93 % en 2017 et plus de 98 % de 2018 à 2022. En 2023 et 2024, le niveau A redescend à environ 94-95 % ; le rouge (D) apparaît visiblement, de l'ordre de 2 à 3 %, et le vert reste de 2 à 3 %. Le niveau B est presque invisible. Sur l'ensemble, A représente 96,05 %, B 0,32 %, C 1,66 %, D 1,98 %.

**Précautions d'interprétation**

Seul l'auteur d'origine est conservé ; les maillons intermédiaires ne sont pas observés. Les parts sont calculées par année et ne tiennent pas compte du volume : les premières années comptent très peu de messages. :red[À préciser : la forte part du niveau C en 2015-2016 n'est pas expliquée par les sources (changement de règle de Telegram ou effet de collecte ?).] Tables : `traceability_by_year.csv` (graphique) et `traceability_levels.csv` (totaux).""",
        "en": """**What the chart shows**

Stacked bars by forward year (x-axis, 2015 to 2024). The y-axis is the share of forwarded messages (from 0 to 1); each bar totals 1. Colors: blue = level A (from a channel, original message known, traceable to the message), orange = B (from a channel, message number missing, traceable to the channel), green = C (from a user, the source is a person), red = D (origin hidden by privacy settings, source unknown).

**How to read it**

The larger the blue share, the more forwards can be linked to their original message. Green and red represent forwards whose source is not an identifiable channel.

**What is observed**

In 2015, level A represents about 30% of forwards, level C about 70%. In 2016, A reaches about 54%, then about 93% in 2017 and more than 98% from 2018 to 2022. In 2023 and 2024, level A falls back to about 94-95%; red (D) appears visibly, around 2 to 3%, and green stays at 2 to 3%. Level B is almost invisible. Overall, A represents 96.05%, B 0.32%, C 1.66%, D 1.98%.

**Interpretation caveats**

Only the original author is kept; intermediate links are not observed. Shares are computed per year and do not account for volume: the early years have very few messages. :red[To be clarified: the large share of level C in 2015-2016 is not explained by the sources (Telegram rule change or collection effect?).] Tables: `traceability_by_year.csv` (chart) and `traceability_levels.csv` (totals).""",
        "ru": """**Что показывает график**

Столбчатая диаграмма с накоплением по годам пересылки (ось X, 2015–2024). По оси Y — доля пересланных сообщений (от 0 до 1), каждый столбец в сумме равен 1. Цвета: синий — уровень A (из канала, исходное сообщение известно, прослеживается до сообщения), оранжевый — B (из канала, номер сообщения отсутствует, прослеживается до канала), зелёный — C (от пользователя, источник — человек), красный — D (источник скрыт настройками конфиденциальности, источник неизвестен).

**Как читать**

Чем больше синяя часть, тем большую долю пересылок можно привязать к исходному сообщению. Зелёная и красная части — пересылки, источник которых не является идентифицируемым каналом.

**Что видно**

В 2015 году уровень A составляет около 30 % пересылок, уровень C — около 70 %. В 2016 году A достигает около 54 %, в 2017 году — около 93 %, а с 2018 по 2022 год превышает 98 %. В 2023 и 2024 годах доля A снижается до примерно 94–95 %; заметно появляется красный уровень D (порядка 2–3 %), зелёный остаётся на уровне 2–3 %. Уровень B почти не виден. В целом A составляет 96,05 %, B — 0,32 %, C — 1,66 %, D — 1,98 %.

**Ограничения интерпретации**

Сохраняется только исходный автор; промежуточные звенья не наблюдаются. Доли считаются внутри каждого года без учёта объёма: в первые годы сообщений очень мало. :red[À préciser : высокая доля уровня C в 2015–2016 годах не объясняется источниками (изменение правил Telegram или особенность сбора данных?).] Таблицы: `traceability_by_year.csv` (график) и `traceability_levels.csv` (итоги).""",
    },
}