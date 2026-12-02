DETAIL = {
    "assortativity_by_year": {
        "fr": """**Ce que montre le graphique**

Une courbe unique : en abscisse l'année (2015 à 2024), en ordonnée le coefficient d'assortativité linguistique (de 0 à environ 1, sans unité). Chaque point est la valeur d'une année, calculée sur les transferts (forwards) entre canaux dont la langue est connue des deux côtés. La ligne orange en tirets marque 0, c'est-à-dire le cas où la langue serait ignorée.

**Comment le lire**

Le coefficient compare la part observée de transferts restant dans la même langue à la part attendue si la langue ne jouait aucun rôle : (observé − attendu) / (1 − attendu). 0 signifie « langue ignorée », 1 signifie « les transferts ne franchissent jamais une frontière linguistique ». Plus la courbe est haute, plus les transferts sont fermés par langue.

**Ce qu'on observe**

La courbe reste très haute et loin de la ligne de référence : entre environ 0,81 (2020) et 0,94 (2017). Elle est d'environ 0,90 en 2015, descend vers 0,83 en 2018-2019, atteint son minimum vers 2020, puis remonte à environ 0,89 en 2024. Il n'y a donc pas de tendance nette : la fermeture par langue est forte et stable sur toute la période.

**Précautions d'interprétation**

Seuls les canaux dont la langue est détectée (environ un quart des canaux du graphe) entrent dans le calcul ; la langue inférée par vote des voisins n'est pas utilisée ici. Les premières années reposent sur peu de transferts, donc les écarts d'une année à l'autre sont à prendre avec prudence. Source : table `language_yearly.csv` (colonne `assortativity`). :red[À préciser : l'image montre aussi 2015 et des valeurs légèrement différentes de la table actuelle (qui commence en 2016) ; elle provient vraisemblablement d'un calcul antérieur.]""",
        "en": """**What the chart shows**

A single curve: the x axis is the year (2015 to 2024), the y axis is the language assortativity coefficient (from 0 to about 1, unitless). Each point is the value for one year, computed on forwards between channels whose language is known on both sides. The dashed orange line marks 0, that is, the case where language would be ignored.

**How to read it**

The coefficient compares the observed share of forwards staying within the same language to the share expected if language played no role: (observed − expected) / (1 − expected). 0 means "language ignored", 1 means "forwards never cross a language boundary". The higher the curve, the more closed forwards are by language.

**What is observed**

The curve stays very high and far from the reference line: between about 0.81 (2020) and 0.94 (2017). It is about 0.90 in 2015, drops to about 0.83 in 2018-2019, reaches its minimum around 2020, then rises back to about 0.89 in 2024. There is therefore no clear trend: closure by language is strong and stable over the whole period.

**Interpretation caveats**

Only channels whose language is detected (about a quarter of the graph's channels) enter the computation; the language inferred by neighbor voting is not used here. The early years rest on few forwards, so year-to-year differences should be taken with caution. Source: table `language_yearly.csv` (column `assortativity`). :red[To be clarified: the image also shows 2015 and slightly different values from the current table (which starts in 2016); it likely comes from an earlier computation.]
""",
        "ru": """**Что показывает график**

Одна кривая: по оси X год (с 2015 по 2024), по оси Y коэффициент языковой ассортативности (от 0 примерно до 1, безразмерная величина). Каждая точка соответствует одному году и считается по пересылкам (forwards) между каналами, язык которых известен с обеих сторон. Оранжевый пунктир отмечает 0, то есть случай, когда язык никак не учитывается.

**Как читать**

Коэффициент сравнивает наблюдаемую долю пересылок внутри одного языка с долей, ожидаемой при независимости от языка: (наблюдаемая − ожидаемая) / (1 − ожидаемая). 0 означает «язык игнорируется», 1 означает «пересылки никогда не пересекают языковую границу». Чем выше кривая, тем сильнее пересылки замкнуты по языку.

**Что наблюдается**

Кривая всё время держится высоко и далеко от опорной линии: от примерно 0,81 (2020) до 0,94 (2017). В 2015 году она около 0,90, к 2018–2019 годам снижается до 0,83, минимум приходится примерно на 2020 год, затем значение возвращается к примерно 0,89 в 2024 году. Явного тренда нет: языковая замкнутость высока и устойчива на всём периоде.

**Ограничения интерпретации**

В расчёте участвуют только каналы с определённым языком (примерно четверть каналов графа); язык, выведенный голосованием соседей, здесь не используется. В первые годы пересылок мало, поэтому различия между годами нужно трактовать осторожно. Источник: таблица `language_yearly.csv` (столбец `assortativity`). :red[À préciser : на изображении есть 2015 год и значения немного отличаются от текущей таблицы (она начинается с 2016); вероятно, график построен по более раннему расчёту.]""",
    },
    "community_purity": {
        "fr": """**Ce que montre le graphique**

Un diagramme en barres pour les 20 plus grandes communautés (détectées par la méthode de Leiden, sans tenir compte de la langue), de la plus grande (C0) à la plus petite. L'ordonnée est la pureté : part de la langue dominante parmi les canaux de la communauté dont la langue est connue (de 0 à 1, valeur écrite au-dessus de chaque barre en %). Sous chaque barre : numéro de communauté, langue dominante et (n = canaux de langue connue / taille totale de la communauté).

**Comment le lire**

100 % signifie que tous les canaux de langue connue parlent la même langue ; plus la barre est basse, plus la communauté est mélangée. Le dénominateur de n permet de juger de la fiabilité : une pureté calculée sur peu de canaux connus est moins solide.

**Ce qu'on observe**

Presque toutes les communautés sont à 94-100 % et dominées par le russe. Les exceptions visibles sont C3 (anglais, environ 68 %), C5 (ukrainien, environ 83 %), C15 (russe, environ 81 %) et C19 (russe, environ 84 %), puis C9 (allemand, environ 91 %). C12 est persane (environ 99 %). Les communautés correspondent donc très largement à des langues, avec quelques communautés plus mélangées.

**Précautions d'interprétation**

La langue n'est connue que pour une partie des canaux (par exemple 10 962 sur 55 655 pour C0, soit environ 20 %) ; la pureté ne décrit que ce sous-ensemble. Seules les communautés comptant au moins 3 canaux de langue connue sont retenues. Une communauté pure n'implique pas qu'une langue tienne dans une seule communauté (le russe est réparti sur de nombreuses communautés). Source : table `community_language_purity.csv` (colonnes `purity`, `known_language`, `size`, `dominant_name`).""",
        "en": """**What the chart shows**

A bar chart for the 20 largest communities (detected by the Leiden method, without regard to language), from the largest (C0) to the smallest. The y axis is purity: the share of the dominant language among the community's channels whose language is known (from 0 to 1, value written above each bar in %). Under each bar: community number, dominant language and (n = channels with known language / total community size).

**How to read it**

100% means all channels with a known language speak the same language; the lower the bar, the more mixed the community. The denominator of n lets you judge reliability: a purity computed on few known channels is less solid.

**What is observed**

Almost all communities are at 94-100% and dominated by Russian. The visible exceptions are C3 (English, about 68%), C5 (Ukrainian, about 83%), C15 (Russian, about 81%) and C19 (Russian, about 84%), then C9 (German, about 91%). C12 is Persian (about 99%). Communities therefore correspond very largely to languages, with a few more mixed communities.

**Interpretation caveats**

The language is known only for part of the channels (for example 10,962 out of 55,655 for C0, about 20%); purity describes only this subset. Only communities with at least 3 channels of known language are kept. A pure community does not imply that a language fits within a single community (Russian is spread across many communities). Source: table `community_language_purity.csv` (columns `purity`, `known_language`, `size`, `dominant_name`).
""",
        "ru": """**Что показывает график**

Столбчатая диаграмма для 20 крупнейших сообществ (выделены методом Лейдена без учёта языка), от самого большого (C0) к меньшим. По оси Y чистота: доля доминирующего языка среди каналов сообщества с известным языком (от 0 до 1, над столбцом подписано значение в %). Под каждым столбцом указаны номер сообщества, доминирующий язык и (n = каналов с известным языком / общий размер сообщества).

**Как читать**

100 % означает, что все каналы с известным языком используют один язык; чем ниже столбец, тем смешаннее сообщество. По числителю n можно судить о надёжности: чистота, посчитанная по малому числу каналов с известным языком, менее достоверна.

**Что наблюдается**

Почти все сообщества имеют чистоту 94–100 % и преимущественно русскоязычные. Заметные исключения: C3 (английский, около 68 %), C5 (украинский, около 83 %), C15 (русский, около 81 %), C19 (русский, около 84 %), затем C9 (немецкий, около 91 %). C12 персоязычное (около 99 %). Таким образом, сообщества в основном совпадают с языками, но есть и более смешанные.

**Ограничения интерпретации**

Язык известен лишь для части каналов (например, 10 962 из 55 655 в C0, около 20 %); чистота описывает только это подмножество. Учитываются только сообщества минимум с тремя каналами с известным языком. Чистое сообщество не означает, что язык целиком помещается в одно сообщество (русский язык распределён по многим сообществам). Источник: таблица `community_language_purity.csv` (столбцы `purity`, `known_language`, `size`, `dominant_name`).""",
    },
    "homophily_by_year": {
        "fr": """**Ce que montre le graphique**

Deux courbes par année (2015 à 2024) : la part des transferts (forwards) qui restent dans la même langue, observée (ligne bleue pleine, ronds) et attendue si la langue ne jouait aucun rôle (ligne orange en tirets, carrés). L'ordonnée va d'environ 0,72 à 1,00 (part, sans unité).

**Comment le lire**

La courbe attendue est la part que l'on aurait si les transferts se répartissaient au hasard selon le poids de chaque langue ; elle dépend donc de la domination du russe. L'écart entre les deux courbes mesure l'homophilie : plus la courbe bleue est au-dessus de l'orange, plus la langue structure les transferts.

**Ce qu'on observe**

La courbe observée reste entre environ 0,96 et 0,99 : très stable, avec un creux en 2016 (environ 0,96). La courbe attendue varie beaucoup : environ 0,94 en 2015, un creux d'environ 0,72 en 2016, un maximum d'environ 0,95 en 2018, puis une baisse régulière jusqu'à environ 0,79 en 2024. L'écart est faible en 2018 (environ 0,04) et grand en 2016 et 2024 : le réseau se diversifie en langues, mais les transferts restent fermés par langue.

**Précautions d'interprétation**

Langue détectée seulement pour une partie des canaux ; la langue inférée n'est pas utilisée. Les premières années (2015-2016) reposent sur très peu de transferts, d'où des valeurs attendues instables. Source : table `language_yearly.csv` (colonnes `same_language_share` et `expected_same_language_share`). :red[À préciser : l'image inclut 2015 et de légères différences avec la table actuelle (qui commence en 2016) ; elle provient vraisemblablement d'un calcul antérieur.]""",
        "en": """**What the chart shows**

Two curves per year (2015 to 2024): the share of forwards that stay within the same language, observed (solid blue line, circles) and expected if language played no role (dashed orange line, squares). The y axis runs from about 0.72 to 1.00 (share, unitless).

**How to read it**

The expected curve is the share one would get if forwards were distributed at random according to the weight of each language; it therefore depends on the dominance of Russian. The gap between the two curves measures homophily: the further the blue curve is above the orange, the more language structures forwards.

**What is observed**

The observed curve stays between about 0.96 and 0.99: very stable, with a dip in 2016 (about 0.96). The expected curve varies a lot: about 0.94 in 2015, a dip of about 0.72 in 2016, a maximum of about 0.95 in 2018, then a steady decline to about 0.79 in 2024. The gap is small in 2018 (about 0.04) and large in 2016 and 2024: the network is diversifying in languages, but forwards remain closed by language.

**Interpretation caveats**

Language is detected for only part of the channels; the inferred language is not used. The early years (2015-2016) rest on very few forwards, hence unstable expected values. Source: table `language_yearly.csv` (columns `same_language_share` and `expected_same_language_share`). :red[To be clarified: the image includes 2015 and slight differences from the current table (which starts in 2016); it likely comes from an earlier computation.]
""",
        "ru": """**Что показывает график**

Две кривые по годам (с 2015 по 2024): доля пересылок (forwards), остающихся внутри одного языка, наблюдаемая (синяя сплошная линия, кружки) и ожидаемая, если бы язык ни на что не влиял (оранжевый пунктир, квадраты). Ось Y примерно от 0,72 до 1,00 (доля, безразмерная).

**Как читать**

Ожидаемая кривая показывает долю, которая получилась бы при случайном распределении пересылок пропорционально весу каждого языка; поэтому она зависит от доминирования русского. Разрыв между кривыми измеряет гомофилию: чем выше синяя кривая над оранжевой, тем сильнее язык структурирует пересылки.

**Что наблюдается**

Наблюдаемая доля держится между примерно 0,96 и 0,99 и очень стабильна, с провалом в 2016 году (около 0,96). Ожидаемая доля сильно колеблется: около 0,94 в 2015 году, минимум около 0,72 в 2016, максимум около 0,95 в 2018, затем устойчивое снижение до примерно 0,79 в 2024. Разрыв мал в 2018 году (около 0,04) и велик в 2016 и 2024: сеть становится разнообразнее по языкам, но пересылки по-прежнему замкнуты по языку.

**Ограничения интерпретации**

Язык определён лишь для части каналов; выведенный язык не используется. Первые годы (2015–2016) опираются на очень малое число пересылок, поэтому ожидаемые значения нестабильны. Источник: таблица `language_yearly.csv` (столбцы `same_language_share` и `expected_same_language_share`). :red[À préciser : на изображении есть 2015 год и небольшие отличия от текущей таблицы (она начинается с 2016); вероятно, график построен по более раннему расчёту.]""",
    },
    "language_activity": {
        "fr": """**Ce que montre le graphique**

Pour les 10 langues comptant le plus de canaux, deux barres côte à côte sur une échelle logarithmique : en bleu la part des canaux (parmi les canaux de langue connue), en vert la part des transferts (forwards) reçus, c'est-à-dire le nombre de fois où le contenu des canaux de cette langue a été retransmis, rapporté au total. Au-dessus de chaque paire, « xN » est le rapport vert / bleu : transferts reçus par rapport au poids en canaux.

**Comment le lire**

x1,0 signifie qu'une langue est retransmise exactement à hauteur de son nombre de canaux ; au-dessus de 1, ses canaux sont plus influents que leur nombre ne le laisse prévoir ; en dessous, moins. Comme l'axe est logarithmique, une barre deux fois plus basse n'est pas à moitié de hauteur : lire les puissances de 10.

**Ce qu'on observe**

Le russe domine (près de 85 % des canaux, plus de 90 % des transferts reçus, x1,1). L'espagnol et l'arabe sont à x1,0. L'ukrainien et l'anglais sont à environ x0,6, l'italien à x0,7, l'allemand à x0,4 ; le persan, le bulgare et l'estonien sont les plus faibles, à environ x0,3 : beaucoup de canaux, peu retransmis.

**Précautions d'interprétation**

Seuls les canaux dont la langue est détectée sont comptés ; la langue inférée n'est pas utilisée. Les petites langues reposent sur peu de canaux (quelques centaines ou moins), donc quelques gros canaux peuvent faire varier le rapport. Le rapport mesure la retransmission, non la qualité ni l'audience réelle. Source : table `language_activity.csv` (colonnes `share_of_channels`, `share_of_times_forwarded`, `influence_ratio`).""",
        "en": """**What the chart shows**

For the 10 languages with the most channels, two bars side by side on a logarithmic scale: in blue the share of channels (among channels with known language), in green the share of forwards received, that is, the number of times the content of channels in that language was forwarded, relative to the total. Above each pair, "xN" is the green / blue ratio: forwards received relative to weight in channels.

**How to read it**

x1.0 means a language is forwarded exactly in proportion to its number of channels; above 1, its channels are more influential than their number would suggest; below, less. Since the axis is logarithmic, a bar twice as low is not half the height: read the powers of 10.

**What is observed**

Russian dominates (nearly 85% of channels, more than 90% of forwards received, x1.1). Spanish and Arabic are at x1.0. Ukrainian and English are at about x0.6, Italian at x0.7, German at x0.4; Persian, Bulgarian and Estonian are the weakest, at about x0.3: many channels, little forwarded.

**Interpretation caveats**

Only channels whose language is detected are counted; the inferred language is not used. Small languages rest on few channels (a few hundred or fewer), so a few large channels can swing the ratio. The ratio measures forwarding, not quality or real audience. Source: table `language_activity.csv` (columns `share_of_channels`, `share_of_times_forwarded`, `influence_ratio`).
""",
        "ru": """**Что показывает график**

Для 10 языков с наибольшим числом каналов показаны два столбца рядом в логарифмическом масштабе: синий это доля каналов (среди каналов с известным языком), зелёный это доля полученных пересылок (forwards), то есть сколько раз контент каналов этого языка был переслан, от общего числа. Над каждой парой подпись «xN»: отношение зелёного к синему, то есть полученные пересылки относительно веса в каналах.

**Как читать**

x1,0 означает, что язык пересылают ровно пропорционально числу его каналов; выше 1 каналы влиятельнее, чем можно ожидать по их числу; ниже 1 менее влиятельны. Ось логарифмическая: столбец вдвое ниже не вдвое короче по высоте, ориентируйтесь на степени десяти.

**Что наблюдается**

Доминирует русский (около 85 % каналов, более 90 % полученных пересылок, x1,1). Испанский и арабский имеют x1,0. Украинский и английский около x0,6, итальянский x0,7, немецкий x0,4; персидский, болгарский и эстонский самые слабые, около x0,3: каналов много, пересылают их мало.

**Ограничения интерпретации**

Считаются только каналы с определённым языком; выведенный язык не используется. Малые языки опираются на небольшое число каналов (несколько сотен и меньше), поэтому несколько крупных каналов способны сильно изменить отношение. Отношение измеряет пересылаемость, а не качество или реальную аудиторию. Источник: таблица `language_activity.csv` (столбцы `share_of_channels`, `share_of_times_forwarded`, `influence_ratio`).""",
    },
    "language_bridges": {
        "fr": """**Ce que montre le graphique**

Deux classements horizontaux de 15 canaux chacun. À gauche (bleu) : les canaux dont le contenu est retransmis par des canaux d'une autre langue (« exports »). À droite (orange) : les canaux qui retransmettent des contenus écrits dans une autre langue (« imports »). Chaque ligne porte l'identifiant du canal et sa langue ; la longueur de la barre est le nombre de transferts (forwards) franchissant une frontière linguistique, suivi, entre parenthèses, de la part que cela représente dans tous les transferts du canal dans ce sens.

**Comment le lire**

Un grand nombre indique un canal très actif comme « pont » entre langues ; un pourcentage élevé indique que la plupart de ses transferts sont interlinguistiques, un pourcentage faible que ce n'est qu'une petite fraction de gros volumes.

**Ce qu'on observe**

À gauche, le canal 1074511071 (anglais) domine avec environ 15 700 transferts (41 %), loin devant les suivants (environ 7 600 et 7 500). On y voit des canaux russes, ukrainiens, anglais et un allemand ; les parts vont de 2 % à 100 %. À droite, le canal 1792908769 (slovaque) atteint environ 21 100 transferts (77 %), puis 1162074204 (français, environ 15 100, 62 %) et 1409172206 (bulgare, environ 10 100, 68 %).

**Précautions d'interprétation**

Seuls les transferts entre canaux de langue connue des deux côtés sont comptés, et seuls les canaux avec au moins 50 transferts. Une part proche de 100 % pour un canal d'une langue majeure peut aussi refléter une langue détectée peu fiable. Source : table `language_bridges.csv` (colonnes `direction`, `forwards_across_languages`, `cross_share`, `main_other_language`).""",
        "en": """**What the chart shows**

Two horizontal rankings of 15 channels each. Left (blue): channels whose content is forwarded by channels of another language ("exports"). Right (orange): channels that forward content written in another language ("imports"). Each row carries the channel identifier and its language; the bar length is the number of forwards crossing a language boundary, followed, in parentheses, by the share this represents of all the channel's forwards in that direction.

**How to read it**

A large number indicates a channel very active as a "bridge" between languages; a high percentage indicates that most of its forwards are cross-language, a low percentage that it is only a small fraction of large volumes.

**What is observed**

On the left, channel 1074511071 (English) dominates with about 15,700 forwards (41%), far ahead of the next ones (about 7,600 and 7,500). Russian, Ukrainian and English channels and one German channel appear; shares range from 2% to 100%. On the right, channel 1792908769 (Slovak) reaches about 21,100 forwards (77%), then 1162074204 (French, about 15,100, 62%) and 1409172206 (Bulgarian, about 10,100, 68%).

**Interpretation caveats**

Only forwards between channels with a known language on both sides are counted, and only channels with at least 50 forwards. A share close to 100% for a channel in a major language may also reflect an unreliably detected language. Source: table `language_bridges.csv` (columns `direction`, `forwards_across_languages`, `cross_share`, `main_other_language`).
""",
        "ru": """**Что показывает график**

Два горизонтальных рейтинга по 15 каналов. Слева (синий): каналы, чей контент пересылают каналы другого языка («экспорт»). Справа (оранжевый): каналы, которые пересылают контент, написанный на другом языке («импорт»). Каждая строка содержит идентификатор канала и его язык; длина столбца это число пересылок (forwards) через языковую границу, в скобках указана доля, которую они составляют от всех пересылок канала в этом направлении.

**Как читать**

Большое число означает канал, очень активный как «мост» между языками; высокий процент означает, что большинство его пересылок межъязыковые, низкий процент означает, что это лишь малая часть больших объёмов.

**Что наблюдается**

Слева лидирует канал 1074511071 (английский): около 15 700 пересылок (41 %), далеко впереди следующих (около 7 600 и 7 500). Среди каналов есть русские, украинские, английские и один немецкий; доли от 2 % до 100 %. Справа канал 1792908769 (словацкий) даёт около 21 100 пересылок (77 %), далее 1162074204 (французский, около 15 100, 62 %) и 1409172206 (болгарский, около 10 100, 68 %).

**Ограничения интерпретации**

Учитываются только пересылки между каналами, язык которых известен с обеих сторон, и только каналы минимум с 50 пересылками. Доля, близкая к 100 %, у канала крупного языка может также отражать ненадёжно определённый язык. Источник: таблица `language_bridges.csv` (столбцы `direction`, `forwards_across_languages`, `cross_share`, `main_other_language`).""",
    },
    "language_distribution": {
        "fr": """**Ce que montre le graphique**

Un diagramme en barres des 15 langues les plus fréquentes parmi les canaux du graphe des transferts (forwards). En abscisse la langue, en ordonnée le nombre de canaux (échelle linéaire, de 0 à 60 000) ; le nombre exact est écrit au-dessus de chaque barre.

**Comment le lire**

La hauteur d'une barre est le nombre de canaux dont la langue détectée est celle-ci. L'échelle linéaire rend visible l'inégalité entre langues : une barre minuscule ne signifie pas zéro, il faut lire l'étiquette.

**Ce qu'on observe**

Le russe écrase tout : 58 859 canaux, soit environ 85 % des canaux de langue connue. Viennent ensuite l'ukrainien (3 299), l'anglais (2 822), le persan (1 576) et l'allemand (788). Les autres langues sont sous 300 canaux : bulgare 282, espagnol 233, arabe 201, estonien 191, italien 184, français 183, macédonien 125, turc 86, hébreu 56 et indonésien 45. La distribution est donc extrêmement concentrée sur une langue.

**Précautions d'interprétation**

La langue n'est connue que pour 69 213 des 267 518 canaux du graphe (environ 26 %) ; les 74 % restants sont absents de ce graphique, et les langues inférées par vote des voisins ne sont pas comptées. Le fichier de détection contient 47 langues au total, seules les 15 premières sont montrées. Il n'existe pas de table dédiée : les effectifs se retrouvent dans la colonne `channels` de `language_activity.csv` ; la source brute est `Channel_Language.csv`.""",
        "en": """**What the chart shows**

A bar chart of the 15 most frequent languages among the channels of the forwarding graph. The x axis is the language, the y axis the number of channels (linear scale, from 0 to 60,000); the exact number is written above each bar.

**How to read it**

The height of a bar is the number of channels whose detected language is this one. The linear scale makes the inequality between languages visible: a tiny bar does not mean zero, read the label.

**What is observed**

Russian crushes everything: 58,859 channels, about 85% of channels with a known language. Next come Ukrainian (3,299), English (2,822), Persian (1,576) and German (788). The other languages are under 300 channels: Bulgarian 282, Spanish 233, Arabic 201, Estonian 191, Italian 184, French 183, Macedonian 125, Turkish 86, Hebrew 56 and Indonesian 45. The distribution is therefore extremely concentrated on one language.

**Interpretation caveats**

The language is known for only 69,213 of the graph's 267,518 channels (about 26%); the remaining 74% are absent from this chart, and languages inferred by neighbor voting are not counted. The detection file contains 47 languages in total, only the first 15 are shown. There is no dedicated table: the counts can be found in the `channels` column of `language_activity.csv`; the raw source is `Channel_Language.csv`.
""",
        "ru": """**Что показывает график**

Столбчатая диаграмма 15 самых частых языков среди каналов графа пересылок (forwards). По оси X язык, по оси Y число каналов (линейная шкала от 0 до 60 000); точное число подписано над каждым столбцом.

**Как читать**

Высота столбца это число каналов с таким определённым языком. Линейная шкала хорошо показывает неравенство между языками: крошечный столбец не означает ноль, нужно смотреть на подпись.

**Что наблюдается**

Русский язык подавляет остальные: 58 859 каналов, около 85 % каналов с известным языком. Далее идут украинский (3 299), английский (2 822), персидский (1 576) и немецкий (788). Остальные языки менее 300 каналов: болгарский 282, испанский 233, арабский 201, эстонский 191, итальянский 184, французский 183, македонский 125, турецкий 86, иврит 56 и индонезийский 45. Распределение крайне сконцентрировано на одном языке.

**Ограничения интерпретации**

Язык известен лишь для 69 213 из 267 518 каналов графа (около 26 %); остальные примерно 74 % на графике отсутствуют, а языки, выведенные голосованием соседей, не учитываются. В файле определения языков всего 47 языков, показаны только первые 15. Отдельной таблицы нет: числа можно найти в столбце `channels` файла `language_activity.csv`; исходные данные находятся в `Channel_Language.csv`.""",
    },
    "language_diversity_entropy": {
        "fr": """**Ce que montre le graphique**

Un diagramme en barres de l'entropie de Shannon de la répartition des langues, en bits : une barre « all » pour l'ensemble de la période, puis une barre par année de 2015 à 2024. La valeur est écrite au-dessus de chaque barre.

**Comment le lire**

L'entropie mesure la diversité : 0 bit signifie une seule langue ; plus la valeur est élevée, plus les langues sont nombreuses et équilibrées. Une entropie de 1 bit équivaut à peu près à 2 langues de poids égal (nombre effectif de langues = 2 puissance entropie).

**Ce qu'on observe**

Sur l'ensemble, l'entropie est d'environ 1,05 bit (soit environ 2 langues effectives), ce qui reste faible à cause de la domination du russe. Par année : maximum d'environ 1,28 en 2016, minimum d'environ 0,79 en 2018, puis remontée progressive (environ 0,84 en 2019, 0,92 en 2020) jusqu'à environ 1,03 en 2021 et 2024, avec environ 0,96 en 2022 et 2023. La diversité linguistique augmente donc depuis 2018, sans retrouver le pic de 2016.

**Précautions d'interprétation**

Le pic de 2016 vient d'une période où peu de canaux avaient une langue connue et où le persan pesait presque autant que le russe : il reflète un petit échantillon plutôt qu'une vraie diversité. Seule la langue détectée est utilisée. Sources : `language_summary.csv` (mesure `language_entropy_bits`, pour « all ») et `language_yearly.csv` (colonne `language_entropy_bits`). :red[À préciser : l'image contient 2015 et des valeurs légèrement différentes de la table actuelle (par exemple 1,05 contre 1,04 pour l'ensemble) ; elle provient vraisemblablement d'un calcul antérieur, et la population exacte des barres annuelles est à confirmer.]""",
        "en": """**What the chart shows**

A bar chart of the Shannon entropy of the language distribution, in bits: one "all" bar for the whole period, then one bar per year from 2015 to 2024. The value is written above each bar.

**How to read it**

Entropy measures diversity: 0 bits means a single language; the higher the value, the more numerous and balanced the languages. An entropy of 1 bit is roughly equivalent to 2 languages of equal weight (effective number of languages = 2 to the power of entropy).

**What is observed**

Overall, entropy is about 1.05 bits (about 2 effective languages), which remains low because of the dominance of Russian. By year: maximum of about 1.28 in 2016, minimum of about 0.79 in 2018, then a gradual recovery (about 0.84 in 2019, 0.92 in 2020) up to about 1.03 in 2021 and 2024, with about 0.96 in 2022 and 2023. Language diversity has therefore been increasing since 2018, without regaining the 2016 peak.

**Interpretation caveats**

The 2016 peak comes from a period when few channels had a known language and Persian weighed almost as much as Russian: it reflects a small sample rather than real diversity. Only the detected language is used. Sources: `language_summary.csv` (measure `language_entropy_bits`, for "all") and `language_yearly.csv` (column `language_entropy_bits`). :red[To be clarified: the image contains 2015 and slightly different values from the current table (for example 1.05 versus 1.04 overall); it likely comes from an earlier computation, and the exact population of the yearly bars is to be confirmed.]
""",
        "ru": """**Что показывает график**

Столбчатая диаграмма энтропии Шеннона распределения языков, в битах: один столбец «all» за весь период и затем по столбцу на каждый год с 2015 по 2024. Значение подписано над каждым столбцом.

**Как читать**

Энтропия измеряет разнообразие: 0 бит означает один язык; чем выше значение, тем больше языков и тем они равномернее. Энтропия 1 бит примерно соответствует двум языкам равного веса (эффективное число языков = 2 в степени энтропии).

**Что наблюдается**

В целом энтропия около 1,05 бит (примерно 2 эффективных языка), что мало из-за доминирования русского. По годам: максимум около 1,28 в 2016, минимум около 0,79 в 2018, затем постепенный рост (около 0,84 в 2019, 0,92 в 2020) до примерно 1,03 в 2021 и 2024 годах, около 0,96 в 2022 и 2023. Таким образом, языковое разнообразие растёт с 2018 года, не достигая пика 2016 года.

**Ограничения интерпретации**

Пик 2016 года объясняется тем, что тогда язык был известен у малого числа каналов, а персидский весил почти как русский: он отражает небольшую выборку, а не реальное разнообразие. Используется только определённый язык. Источники: `language_summary.csv` (показатель `language_entropy_bits`, для «all») и `language_yearly.csv` (столбец `language_entropy_bits`). :red[À préciser : на изображении есть 2015 год и значения немного отличаются от текущей таблицы (например, 1,05 против 1,04 в целом); вероятно, график построен по более раннему расчёту, а точный состав совокупности для годовых столбцов нужно уточнить.]""",
    },
    "language_flows_heatmap": {
        "fr": """**Ce que montre le graphique**

Une matrice de chaleur 11 x 11. Chaque ligne est la langue du canal d'origine (celui qui a écrit le message) ; chaque colonne est la langue du canal qui retransmet (forward). Les langues sont les 10 qui émettent le plus de transferts, plus « Other » pour toutes les autres. Chaque cellule est le pourcentage de transferts de la ligne qui atterrissent dans la colonne ; la somme d'une ligne fait donc 100 %. Les cellules sont d'autant plus foncées que la valeur est élevée (échelle de 0 à 1) ; seules les valeurs d'au moins 1 % sont écrites.

**Comment le lire**

La diagonale représente les transferts qui restent dans la langue ; hors diagonale, ce sont les passages d'une langue vers une autre. Lire une ligne : « où va le contenu de cette langue ? ».

**Ce qu'on observe**

La diagonale est très sombre : russe 99 %, persan 99 %, arabe 94 %, espagnol 93 %, allemand 92 %, italien 90 %. Plus clair : ukrainien et français 82 %, anglais 81 %, bulgare 78 %, « Other » 58 %. Presque tout le reste va vers le russe : ukrainien 18 %, bulgare 20 %, français 12 %, anglais 11 %, « Other » 35 %. Le flux vers l'anglais est secondaire (3 à 4 %).

**Précautions d'interprétation**

Seuls les transferts entre canaux de langue connue des deux côtés sont comptés. La normalisation par ligne cache les volumes : un 99 % du russe pèse des millions de transferts, un 99 % du persan beaucoup moins. Le fichier `language_flows.csv` ne contient que les 30 plus gros flux, la matrice est calculée sur l'ensemble des flux ; la ligne principale se lit aussi dans `language_homophily.csv`.""",
        "en": """**What the chart shows**

An 11 x 11 heat matrix. Each row is the language of the origin channel (the one that wrote the message); each column is the language of the channel that forwards. The languages are the 10 that emit the most forwards, plus "Other" for all the rest. Each cell is the percentage of the row's forwards that land in the column; a row therefore sums to 100%. Cells are darker the higher the value (scale from 0 to 1); only values of at least 1% are written.

**How to read it**

The diagonal represents forwards that stay within the language; off the diagonal, they are crossings from one language to another. Read a row as: "where does this language's content go?".

**What is observed**

The diagonal is very dark: Russian 99%, Persian 99%, Arabic 94%, Spanish 93%, German 92%, Italian 90%. Lighter: Ukrainian and French 82%, English 81%, Bulgarian 78%, "Other" 58%. Almost all the rest goes to Russian: Ukrainian 18%, Bulgarian 20%, French 12%, English 11%, "Other" 35%. The flow toward English is secondary (3 to 4%).

**Interpretation caveats**

Only forwards between channels with a known language on both sides are counted. Row normalization hides volumes: Russian's 99% weighs millions of forwards, Persian's 99% far fewer. The file `language_flows.csv` contains only the 30 largest flows, while the matrix is computed on all flows; the main row can also be read in `language_homophily.csv`.
""",
        "ru": """**Что показывает график**

Тепловая карта 11 x 11. Каждая строка это язык исходного канала (того, что написал сообщение); каждый столбец это язык канала, который пересылает (forward). Взяты 10 языков с наибольшим числом исходящих пересылок и «Other» для всех остальных. Каждая ячейка это процент пересылок строки, попадающих в столбец; поэтому сумма по строке равна 100 %. Чем темнее ячейка, тем выше значение (шкала от 0 до 1); подписаны только значения не менее 1 %.

**Как читать**

Диагональ показывает пересылки, остающиеся внутри языка; вне диагонали переходы из языка в язык. Читать строку нужно как ответ на вопрос «куда уходит контент этого языка?».

**Что наблюдается**

Диагональ очень тёмная: русский 99 %, персидский 99 %, арабский 94 %, испанский 93 %, немецкий 92 %, итальянский 90 %. Светлее: украинский и французский 82 %, английский 81 %, болгарский 78 %, «Other» 58 %. Почти всё остальное уходит в русский: украинский 18 %, болгарский 20 %, французский 12 %, английский 11 %, «Other» 35 %. Поток в английский второстепенный (3–4 %).

**Ограничения интерпретации**

Учитываются только пересылки между каналами с известным языком с обеих сторон. Нормировка по строкам скрывает объёмы: 99 % у русского это миллионы пересылок, 99 % у персидского значительно меньше. Файл `language_flows.csv` содержит только 30 крупнейших потоков, тогда как матрица построена по всем потокам; основные значения по строкам можно также сверить с `language_homophily.csv`.""",
    },
    "language_homophily": {
        "fr": """**Ce que montre le graphique**

Pour les 12 langues qui émettent le plus de transferts (forwards), deux barres côte à côte : en bleu la part observée des transferts de la langue qui restent dans la même langue, en orange la part attendue si la langue ne jouait aucun rôle (c'est la part de tous les transferts reçus par cette langue). L'ordonnée va de 0 à 1.

**Comment le lire**

Plus la barre bleue est haute, plus la langue est cohésive. La barre orange est la référence du hasard : l'écart bleu − orange est l'effet de la langue. Pour les petites langues, l'attendu est quasi nul (une petite langue reçoit très peu de transferts au hasard), si bien que tout niveau observé élevé est un très fort signal d'homophilie.

**Ce qu'on observe**

Russe et persan sont à environ 0,99 ; arabe environ 0,94, espagnol 0,93, allemand 0,92, italien 0,90, macédonien environ 0,89, français environ 0,82, ukrainien environ 0,82, anglais environ 0,81, bulgare environ 0,78. L'attendu est d'environ 0,93 pour le russe (la langue est si dominante que le hasard donnerait déjà beaucoup), et presque invisible (moins de 0,03) pour toutes les autres. Valeur atypique : l'estonien, environ 0,18 seulement.

**Précautions d'interprétation**

Pour le russe l'écart est modeste malgré 0,99 : le rapport observé / attendu n'est que de 1,07 contre 33 pour l'ukrainien ou 131 pour le persan (voir `lift`). Seuls les canaux de langue connue des deux côtés comptent ; les petites langues reposent sur peu de canaux. Source : table `language_homophily.csv` (colonnes `same_language_share`, `expected_share`, `lift`).""",
        "en": """**What the chart shows**

For the 12 languages that emit the most forwards, two bars side by side: in blue the observed share of the language's forwards that stay within the same language, in orange the share expected if language played no role (this is the share of all forwards received by that language). The y axis runs from 0 to 1.

**How to read it**

The higher the blue bar, the more cohesive the language. The orange bar is the chance reference: the blue − orange gap is the effect of language. For small languages, the expected value is almost zero (a small language receives very few forwards by chance), so any high observed level is a very strong homophily signal.

**What is observed**

Russian and Persian are at about 0.99; Arabic about 0.94, Spanish 0.93, German 0.92, Italian 0.90, Macedonian about 0.89, French about 0.82, Ukrainian about 0.82, English about 0.81, Bulgarian about 0.78. The expected value is about 0.93 for Russian (the language is so dominant that chance would already give a lot), and almost invisible (under 0.03) for all the others. Atypical value: Estonian, only about 0.18.

**Interpretation caveats**

For Russian the gap is modest despite 0.99: the observed / expected ratio is only 1.07 versus 33 for Ukrainian or 131 for Persian (see `lift`). Only channels with a known language on both sides count; small languages rest on few channels. Source: table `language_homophily.csv` (columns `same_language_share`, `expected_share`, `lift`).
""",
        "ru": """**Что показывает график**

Для 12 языков с наибольшим числом исходящих пересылок (forwards) показаны два столбца рядом: синий это наблюдаемая доля пересылок языка, остающихся внутри того же языка, оранжевый это доля, ожидаемая, если бы язык ни на что не влиял (то есть доля всех пересылок, полученных этим языком). Ось Y от 0 до 1.

**Как читать**

Чем выше синий столбец, тем более сплочён язык. Оранжевый столбец это опорная величина случайности: разность синий − оранжевый и есть эффект языка. Для малых языков ожидаемое значение почти нулевое (малый язык при случайном выборе получает очень мало пересылок), поэтому любое высокое наблюдаемое значение это очень сильный сигнал гомофилии.

**Что наблюдается**

Русский и персидский около 0,99; арабский около 0,94, испанский 0,93, немецкий 0,92, итальянский 0,90, македонский около 0,89, французский около 0,82, украинский около 0,82, английский около 0,81, болгарский около 0,78. Ожидаемое значение для русского около 0,93 (язык настолько доминирует, что даже случай даёт много), а у остальных почти не видно (меньше 0,03). Выбивающийся случай: эстонский, всего около 0,18.

**Ограничения интерпретации**

Для русского разрыв невелик, несмотря на 0,99: отношение наблюдаемого к ожидаемому всего 1,07 против 33 у украинского и 131 у персидского (см. `lift`). Учитываются только пересылки между каналами с известным языком; малые языки опираются на небольшое число каналов. Источник: таблица `language_homophily.csv` (столбцы `same_language_share`, `expected_share`, `lift`).""",
    },
    "language_inference_accuracy": {
        "fr": """**Ce que montre le graphique**

La qualité de la méthode qui devine la langue d'un canal par vote de ses voisins de transfert (forwards, dans les deux sens, pondérés). Pour l'évaluer, on masque 10 % des langues connues (6 888 canaux) et on compare la langue devinée à la vraie. En abscisse : la part des voix remportée par la langue gagnante (tranches de 0,1 de 0 à 1). En ordonnée : la précision (part de canaux bien devinés) ; au-dessus de chaque barre, la précision et l'effectif n de la tranche. La ligne orange en tirets est la référence : toujours prédire la langue la plus fréquente (environ 0,85).

**Comment le lire**

Une barre au-dessus de la ligne orange fait mieux que la réponse « toujours russe ». Plus la part de voix est élevée, plus le voisinage est unanime, donc fiable.

**Ce qu'on observe**

La précision augmente avec l'unanimité : environ 39 % (n = 18), 56 % (57), 69 % (80), 80 % (107), 91 % (165), puis 98 % (6 394). Les trois premières tranches de 0,7 ou moins restent sous la référence ; la précision dépasse la ligne à partir de 0,8, seuil retenu comme règle d'acceptation. Avec cette règle, la précision globale est d'environ 98,1 %.

**Précautions d'interprétation**

La grande majorité des canaux masqués tombent dans la dernière tranche (cas faciles, dominés par le russe), ce qui tire la précision globale ; elle est donc moins bonne pour les langues rares ou les voisinages mixtes. Cette inférence n'est pas utilisée dans les autres graphiques de langues. Source : table `inference_accuracy.csv` (colonnes `row`, `held_out_channels`, `accuracy`, `baseline_majority_language`).""",
        "en": """**What the chart shows**

The quality of the method that guesses a channel's language by a vote of its forwarding neighbors (forwards, in both directions, weighted). To evaluate it, 10% of known languages (6,888 channels) are masked and the guessed language is compared with the true one. X axis: the share of votes won by the winning language (bins of 0.1 from 0 to 1). Y axis: accuracy (share of channels guessed correctly); above each bar, the accuracy and the count n of the bin. The dashed orange line is the baseline: always predict the most frequent language (about 0.85).

**How to read it**

A bar above the orange line does better than the answer "always Russian". The higher the vote share, the more unanimous the neighborhood, and therefore the more reliable.

**What is observed**

Accuracy increases with unanimity: about 39% (n = 18), 56% (57), 69% (80), 80% (107), 91% (165), then 98% (6,394). The first three bins, at 0.7 or less, stay below the baseline; accuracy exceeds the line from 0.8, the threshold retained as the acceptance rule. With this rule, overall accuracy is about 98.1%.

**Interpretation caveats**

The vast majority of masked channels fall in the last bin (easy cases, dominated by Russian), which pulls up the overall accuracy; it is therefore worse for rare languages or mixed neighborhoods. This inference is not used in the other language charts. Source: table `inference_accuracy.csv` (columns `row`, `held_out_channels`, `accuracy`, `baseline_majority_language`).
""",
        "ru": """**Что показывает график**

Качество метода, который определяет язык канала голосованием его соседей по пересылкам (forwards, в обоих направлениях, с весами). Для проверки скрыты 10 % известных языков (6 888 каналов) и угаданный язык сравнивается с настоящим. По оси X доля голосов, набранная победившим языком (интервалы по 0,1 от 0 до 1). По оси Y точность (доля верно угаданных каналов); над столбцом подписаны точность и число каналов n в интервале. Оранжевый пунктир это опорный уровень: всегда предсказывать самый частый язык (около 0,85).

**Как читать**

Столбец выше оранжевой линии лучше ответа «всегда русский». Чем выше доля голосов, тем единодушнее окружение и тем надёжнее результат.

**Что наблюдается**

Точность растёт с единодушием: около 39 % (n = 18), 56 % (57), 69 % (80), 80 % (107), 91 % (165), затем 98 % (6 394). Интервалы до 0,8 остаются ниже опорного уровня; выше линии точность оказывается начиная с 0,8, этот порог принят как правило принятия. По этому правилу общая точность около 98,1 %.

**Ограничения интерпретации**

Подавляющее большинство скрытых каналов попадает в последний интервал (лёгкие случаи, с преобладанием русского), что поднимает общую точность; для редких языков и смешанных окружений она ниже. Это определение языка не используется на остальных графиках по языкам. Источник: таблица `inference_accuracy.csv` (столбцы `row`, `held_out_channels`, `accuracy`, `baseline_majority_language`).""",
    },
    "language_neighbour_diversity": {
        "fr": """**Ce que montre le graphique**

Pour 15 langues (russe, ukrainien, anglais, persan, allemand, espagnol, arabe, italien, bulgare, français, estonien, macédonien « mk », slovaque, hébreu, turc), deux barres : en bleu la diversité linguistique des voisins « sortants », en vert celle des voisins « entrants ». La diversité est une entropie de Shannon en bits (de 0 à environ 1,7). La ligne orange en tirets est l'entropie globale des langues (environ 1,05 bit).

**Comment le lire**

0 bit : tous les voisins de la langue parlent une seule langue. Plus l'entropie est haute, plus l'entourage est varié. Au-dessus de la ligne orange, l'entourage est plus varié que la population des canaux dans son ensemble.

**Ce qu'on observe**

Le russe (environ 0,09 / 0,11) et le persan (environ 0,09 / 0,13) ont des voisins presque tous de leur propre langue. L'allemand, l'espagnol et l'arabe sont autour de 0,3 à 0,7. L'anglais est le plus diversifié côté sortant (environ 1,11). À l'autre extrémité, estonien (environ 1,44 / 1,70), turc (environ 1,27 / 1,59), français (environ 0,96 / 1,43), slovaque, bulgare et italien dépassent ou approchent la ligne globale ; pour ces langues, les voisins entrants sont plus variés que les sortants.

**Précautions d'interprétation**

Les petites langues reposent sur peu de canaux : leur entropie élevée peut venir de quelques canaux très reliés. Seuls les canaux de langue détectée sont considérés. :red[À préciser : la définition exacte de « sortants » et « entrants » n'est pas documentée pour cette version du graphique ; les barres bleues correspondent aux valeurs de la colonne `audience_entropy_bits` de `language_homophily.csv` (langues des canaux qui retransmettent), mais aucune colonne actuelle ne reproduit les barres vertes.]""",
        "en": """**What the chart shows**

For 15 languages (Russian, Ukrainian, English, Persian, German, Spanish, Arabic, Italian, Bulgarian, French, Estonian, Macedonian "mk", Slovak, Hebrew, Turkish), two bars: in blue the language diversity of "outgoing" neighbors, in green that of "incoming" neighbors. Diversity is a Shannon entropy in bits (from 0 to about 1.7). The dashed orange line is the overall entropy of languages (about 1.05 bits).

**How to read it**

0 bits: all of the language's neighbors speak a single language. The higher the entropy, the more varied the surroundings. Above the orange line, the surroundings are more varied than the channel population as a whole.

**What is observed**

Russian (about 0.09 / 0.11) and Persian (about 0.09 / 0.13) have neighbors almost all in their own language. German, Spanish and Arabic are around 0.3 to 0.7. English is the most diverse on the outgoing side (about 1.11). At the other extreme, Estonian (about 1.44 / 1.70), Turkish (about 1.27 / 1.59), French (about 0.96 / 1.43), Slovak, Bulgarian and Italian exceed or approach the global line; for these languages, incoming neighbors are more varied than outgoing ones.

**Interpretation caveats**

Small languages rest on few channels: their high entropy may come from a few highly connected channels. Only channels with a detected language are considered. :red[To be clarified: the exact definition of "outgoing" and "incoming" is not documented for this version of the chart; the blue bars correspond to the values of the `audience_entropy_bits` column of `language_homophily.csv` (languages of the channels that forward), but no current column reproduces the green bars.]
""",
        "ru": """**Что показывает график**

Для 15 языков (русский, украинский, английский, персидский, немецкий, испанский, арабский, итальянский, болгарский, французский, эстонский, македонский «mk», словацкий, иврит, турецкий) показаны два столбца: синий это языковое разнообразие «исходящих» соседей, зелёный это разнообразие «входящих» соседей. Разнообразие измеряется энтропией Шеннона в битах (от 0 примерно до 1,7). Оранжевый пунктир это глобальная энтропия языков (около 1,05 бит).

**Как читать**

0 бит означает, что все соседи языка говорят на одном языке. Чем выше энтропия, тем разнообразнее окружение. Выше оранжевой линии окружение разнообразнее, чем совокупность каналов в целом.

**Что наблюдается**

У русского (около 0,09 / 0,11) и персидского (около 0,09 / 0,13) соседи почти целиком того же языка. У немецкого, испанского и арабского значения около 0,3–0,7. Английский самый разнообразный по исходящим соседям (около 1,11). На другом краю эстонский (около 1,44 / 1,70), турецкий (около 1,27 / 1,59), французский (около 0,96 / 1,43), словацкий, болгарский и итальянский превышают глобальную линию или приближаются к ней; у этих языков входящие соседи разнообразнее исходящих.

**Ограничения интерпретации**

Малые языки опираются на небольшое число каналов: высокая энтропия может объясняться несколькими сильно связанными каналами. Рассматриваются только каналы с определённым языком. :red[À préciser : точное определение «исходящих» и «входящих» соседей для этого графика не задокументировано; синие столбцы соответствуют значениям столбца `audience_entropy_bits` в `language_homophily.csv` (языки каналов, которые пересылают контент), но в текущих таблицах нет столбца, воспроизводящего зелёные столбцы.]""",
    },
    "language_share_by_year": {
        "fr": """**Ce que montre le graphique**

Un graphique en aires empilées de la composition linguistique par année (2015 à 2024). En ordonnée, la part des canaux de langue connue (de 0 à 1) ; chaque couleur est une langue : bulgare (bleu), allemand (orange), anglais (vert), espagnol (rouge), persan (violet), italien (marron), russe (rose), ukrainien (gris). À chaque année, la hauteur d'une bande est le poids de la langue.

**Comment le lire**

Les bandes sont empilées : on lit le poids d'une langue par l'épaisseur de sa bande, pas par sa hauteur. Le total approche 1 ; ce qui manque pour atteindre 1 correspond aux langues non représentées (les 8 montrées seulement).

**Ce qu'on observe**

Au départ (2015) le persan occupe la plus grande part (environ 0,8 ou plus), le russe environ 0,1. Le persan s'effondre très vite (environ 0,18 en 2017, moins de 0,1 en 2018, et quelques pourcents ensuite), tandis que le russe devient dominant dès 2017-2018 et se maintient à environ 0,85-0,87. L'ukrainien (gris, en haut) grossit à quelques pourcents, l'anglais à environ 4 % ; l'allemand apparaît vers 2019-2021, l'espagnol et l'italien sont à peine visibles.

**Précautions d'interprétation**

Les toutes premières années reposent sur peu de canaux actifs avec langue connue : l'inversion persan / russe reflète surtout l'évolution de l'échantillon de canaux actifs. Les petites langues sont invisibles sur une échelle linéaire (voir `language_yearly_shares` pour l'échelle logarithmique). Source probable : `language_yearly_by_language.csv` (colonne `share_of_active`). :red[À préciser : l'image montre aussi 2015 et inclut le bulgare, alors que la table actuelle commence en 2016 et que l'arabe est dans ses huit langues ; elle provient d'un calcul antérieur.]""",
        "en": """**What the chart shows**

A stacked area chart of the language composition by year (2015 to 2024). The y axis is the share of channels with a known language (from 0 to 1); each color is a language: Bulgarian (blue), German (orange), English (green), Spanish (red), Persian (purple), Italian (brown), Russian (pink), Ukrainian (gray). At each year, the height of a band is the weight of the language.

**How to read it**

The bands are stacked: a language's weight is read from the thickness of its band, not from its height. The total approaches 1; what is missing to reach 1 corresponds to unrepresented languages (only the 8 shown).

**What is observed**

At the start (2015) Persian occupies the largest share (about 0.8 or more), Russian about 0.1. Persian collapses very quickly (about 0.18 in 2017, under 0.1 in 2018, and a few percent afterward), while Russian becomes dominant from 2017-2018 and holds at about 0.85-0.87. Ukrainian (gray, at the top) grows to a few percent, English to about 4%; German appears around 2019-2021, Spanish and Italian are barely visible.

**Interpretation caveats**

The very first years rest on few active channels with a known language: the Persian / Russian reversal mostly reflects the evolution of the sample of active channels. Small languages are invisible on a linear scale (see `language_yearly_shares` for the logarithmic scale). Likely source: `language_yearly_by_language.csv` (column `share_of_active`). :red[To be clarified: the image also shows 2015 and includes Bulgarian, whereas the current table starts in 2016 and Arabic is among its eight languages; it comes from an earlier computation.]
""",
        "ru": """**Что показывает график**

График с областями с накоплением, показывающий языковой состав по годам (с 2015 по 2024). По оси Y доля каналов с известным языком (от 0 до 1); каждый цвет это язык: болгарский (синий), немецкий (оранжевый), английский (зелёный), испанский (красный), персидский (фиолетовый), итальянский (коричневый), русский (розовый), украинский (серый). В каждом году высота полосы это вес языка.

**Как читать**

Полосы уложены друг на друга: вес языка определяется толщиной его полосы, а не высотой положения. Сумма близка к 1; недостающее до 1 это языки, не показанные на графике (показаны только 8).

**Что наблюдается**

В начале (2015) наибольшую долю занимает персидский (около 0,8 и более), русский около 0,1. Персидский очень быстро сокращается (около 0,18 в 2017, менее 0,1 в 2018 и несколько процентов далее), а русский становится доминирующим уже в 2017–2018 годах и держится на уровне около 0,85–0,87. Украинский (серый, вверху) вырастает до нескольких процентов, английский до примерно 4 %; немецкий появляется около 2019–2021 годов, испанский и итальянский едва заметны.

**Ограничения интерпретации**

Самые ранние годы опираются на малое число активных каналов с известным языком: смена персидский / русский отражает прежде всего изменение выборки активных каналов. Малые языки на линейной шкале не видны (см. `language_yearly_shares` с логарифмической шкалой). Вероятный источник: `language_yearly_by_language.csv` (столбец `share_of_active`). :red[À préciser : на изображении есть 2015 год и болгарский язык, тогда как текущая таблица начинается с 2016, а в её восьми языках вместо болгарского арабский; график построен по более раннему расчёту.]""",
    },
    "language_yearly_cohesion": {
        "fr": """**Ce que montre le graphique**

Six courbes, une par langue (russe, ukrainien, anglais, persan, allemand, espagnol), de 2016 à 2024. L'ordonnée est la cohésion : part des transferts (forwards) de la langue qui sont retransmis par un canal de la même langue (de 0 à 1). Chaque point est une année.

**Comment le lire**

1 signifie que tout le contenu de la langue reste dans la langue ; 0 qu'il en sort entièrement. Une courbe qui monte indique que la langue forme un réseau de plus en plus fermé sur elle-même.

**Ce qu'on observe**

Russe et persan sont à environ 0,99-1,0 sur toute la période. Les autres langues partent de très bas puis montent : l'anglais passe d'environ 0,01 (2016) à environ 0,87 (2024) ; l'ukrainien part d'environ 0,80 en 2016, tombe vers 0,19 en 2018, puis remonte vers 0,86 ; l'allemand reste à 0 jusqu'en 2018, grimpe à environ 0,85 en 2020 et 0,96 en 2021, baisse à 0,78 en 2022, puis revient vers 0,96 ; l'espagnol passe de 0 (2019-2020) à environ 0,90 en 2022 et 0,96 en 2024. En 2024, toutes les langues sont à 0,86 ou plus.

**Précautions d'interprétation**

Les valeurs de début de période portent sur très peu de transferts : par exemple, seulement 3 canaux espagnols actifs en 2019 (d'où les sauts brusques). Ne pas interpréter 0 comme une vraie absence de cohésion. Seule la langue détectée est utilisée. Les six langues sont celles qui émettent le plus de transferts. Source : table `language_yearly_by_language.csv` (colonnes `same_language_share`, `forwards_out`).""",
        "en": """**What the chart shows**

Six curves, one per language (Russian, Ukrainian, English, Persian, German, Spanish), from 2016 to 2024. The y axis is cohesion: the share of the language's forwards that are forwarded by a channel of the same language (from 0 to 1). Each point is a year.

**How to read it**

1 means all of the language's content stays within the language; 0 that it leaves entirely. A rising curve indicates that the language forms an increasingly closed network.

**What is observed**

Russian and Persian are at about 0.99-1.0 over the whole period. The other languages start very low then rise: English goes from about 0.01 (2016) to about 0.87 (2024); Ukrainian starts at about 0.80 in 2016, falls to about 0.19 in 2018, then rises back to about 0.86; German stays at 0 until 2018, climbs to about 0.85 in 2020 and 0.96 in 2021, drops to 0.78 in 2022, then returns to about 0.96; Spanish goes from 0 (2019-2020) to about 0.90 in 2022 and 0.96 in 2024. In 2024, all languages are at 0.86 or more.

**Interpretation caveats**

Early-period values rest on very few forwards: for example, only 3 active Spanish channels in 2019 (hence the abrupt jumps). Do not interpret 0 as a real absence of cohesion. Only the detected language is used. The six languages are those that emit the most forwards. Source: table `language_yearly_by_language.csv` (columns `same_language_share`, `forwards_out`).
""",
        "ru": """**Что показывает график**

Шесть кривых, по одной на язык (русский, украинский, английский, персидский, немецкий, испанский), с 2016 по 2024 год. По оси Y сплочённость: доля пересылок (forwards) языка, которые пересылает канал того же языка (от 0 до 1). Каждая точка это год.

**Как читать**

1 означает, что весь контент языка остаётся внутри языка; 0 что он целиком уходит наружу. Растущая кривая говорит о том, что язык образует всё более замкнутую на себя сеть.

**Что наблюдается**

Русский и персидский держатся на уровне около 0,99–1,0 весь период. Остальные языки стартуют очень низко и растут: английский с около 0,01 (2016) до около 0,87 (2024); украинский начинает с около 0,80 в 2016, падает до около 0,19 в 2018, затем поднимается до около 0,86; немецкий равен 0 до 2018 года, поднимается до около 0,85 в 2020 и 0,96 в 2021, снижается до 0,78 в 2022 и возвращается к около 0,96; испанский с 0 (2019–2020) вырастает до около 0,90 в 2022 и 0,96 в 2024. В 2024 году все языки на уровне 0,86 и выше.

**Ограничения интерпретации**

В начале периода значения опираются на очень малое число пересылок: например, всего 3 активных испанских канала в 2019 году (отсюда резкие скачки). Не стоит воспринимать 0 как реальное отсутствие сплочённости. Используется только определённый язык. Шесть языков это те, что отправляют больше всего пересылок. Источник: таблица `language_yearly_by_language.csv` (столбцы `same_language_share`, `forwards_out`).""",
    },
    "language_yearly_diversity": {
        "fr": """**Ce que montre le graphique**

Une courbe annuelle (2016 à 2024) du nombre effectif de langues parmi les canaux actifs de langue connue, défini comme 2 puissance l'entropie de Shannon. Chaque point porte deux étiquettes : la valeur du nombre effectif et, entre parenthèses, la part de la langue la plus fréquente (« top »). L'axe des ordonnées commence à 1 (une seule langue).

**Comment le lire**

Le nombre effectif est le nombre de langues de poids égal qui donnerait la même diversité : 1,0 = une seule langue, 2,0 = l'équivalent de deux langues à parts égales. Il est inférieur au nombre réel de langues parce que les petites langues pèsent peu. Plus la part « top » est grande, moins la diversité est élevée.

**Ce qu'on observe**

Le maximum est en 2016 : environ 2,43 (la langue dominante ne représente que 50 %). La valeur chute à environ 1,92 en 2017 (79 %) puis à un minimum d'environ 1,72 en 2018 (87 %). Elle remonte ensuite : environ 1,78 (2019), 1,88 (2020), 2,03 (2021), puis 1,93-1,94 en 2022-2023 et environ 2,03 en 2024 (la langue principale pèse alors environ 85 %). La diversité est donc stable autour de 2 langues effectives depuis 2021.

**Précautions d'interprétation**

La baisse de 2016 à 2018 reflète surtout l'arrivée massive de canaux russes face aux canaux persans des premières années. Le nombre effectif est calculé sur les canaux de langue détectée seulement. Source : table `language_yearly.csv` (colonnes `effective_languages`, `top_language_share`, `language_entropy_bits`).""",
        "en": """**What the chart shows**

A yearly curve (2016 to 2024) of the effective number of languages among active channels with a known language, defined as 2 to the power of the Shannon entropy. Each point carries two labels: the value of the effective number and, in parentheses, the share of the most frequent language ("top"). The y axis starts at 1 (a single language).

**How to read it**

The effective number is the number of equal-weight languages that would give the same diversity: 1.0 = a single language, 2.0 = the equivalent of two languages with equal shares. It is lower than the real number of languages because small languages weigh little. The larger the "top" share, the lower the diversity.

**What is observed**

The maximum is in 2016: about 2.43 (the dominant language represents only 50%). The value drops to about 1.92 in 2017 (79%) then to a minimum of about 1.72 in 2018 (87%). It then rises: about 1.78 (2019), 1.88 (2020), 2.03 (2021), then 1.93-1.94 in 2022-2023 and about 2.03 in 2024 (the main language then weighs about 85%). Diversity has therefore been stable around 2 effective languages since 2021.

**Interpretation caveats**

The decline from 2016 to 2018 mostly reflects the massive arrival of Russian channels against the Persian channels of the early years. The effective number is computed on channels with a detected language only. Source: table `language_yearly.csv` (columns `effective_languages`, `top_language_share`, `language_entropy_bits`).
""",
        "ru": """**Что показывает график**

Годовая кривая (с 2016 по 2024) эффективного числа языков среди активных каналов с известным языком, определяемого как 2 в степени энтропии Шеннона. У каждой точки две подписи: значение эффективного числа и в скобках доля самого частого языка («top»). Ось Y начинается с 1 (один язык).

**Как читать**

Эффективное число это количество языков равного веса, дающее такое же разнообразие: 1,0 = один язык, 2,0 = эквивалент двух языков с равными долями. Оно меньше реального числа языков, потому что малые языки весят мало. Чем больше доля «top», тем ниже разнообразие.

**Что наблюдается**

Максимум приходится на 2016 год: около 2,43 (доминирующий язык составляет лишь 50 %). В 2017 значение падает до около 1,92 (79 %), затем до минимума около 1,72 в 2018 (87 %). Далее оно растёт: около 1,78 (2019), 1,88 (2020), 2,03 (2021), затем 1,93–1,94 в 2022–2023 и около 2,03 в 2024 (главный язык весит около 85 %). С 2021 года разнообразие стабильно держится около 2 эффективных языков.

**Ограничения интерпретации**

Снижение с 2016 по 2018 год отражает прежде всего массовое появление русских каналов на фоне персидских каналов первых лет. Эффективное число считается только по каналам с определённым языком. Источник: таблица `language_yearly.csv` (столбцы `effective_languages`, `top_language_share`, `language_entropy_bits`).""",
    },
    "language_yearly_homophily": {
        "fr": """**Ce que montre le graphique**

Trois courbes annuelles (2016 à 2024), toutes sur la même échelle de 0 à 1 : en bleu (ronds) la part observée des transferts (forwards) qui restent dans la même langue ; en orange (carrés) la part attendue si la langue ne comptait pas ; en vert (triangles) l'assortativité, qui vaut 0 quand la langue est ignorée.

**Comment le lire**

Si la courbe bleue est au-dessus de l'orange, les transferts restent dans la langue plus que le hasard ne le prévoit. L'assortativité résume cet écart sur une échelle normalisée : (observé − attendu) / (1 − attendu), 1 = jamais de passage d'une langue à l'autre.

**Ce qu'on observe**

La part observée est quasi constante, entre environ 0,96 et 0,99 (environ 0,96 en 2016, environ 0,99 en 2018-2021, environ 0,98 ensuite). La part attendue varie : environ 0,73 en 2016, environ 0,82 en 2017, maximum d'environ 0,95 en 2018, puis baisse jusqu'à environ 0,79 en 2024. L'assortativité reste entre environ 0,81 et 0,95 : pic d'environ 0,95 en 2017, creux d'environ 0,81 en 2020, environ 0,89 en 2024. La fermeture par langue ne diminue pas, alors que le hasard prédirait de moins en moins de transferts intralinguistiques.

**Précautions d'interprétation**

L'attendu dépend de la répartition des langues ; quand le russe pèse davantage (2018-2020), l'attendu monte et l'assortativité baisse mécaniquement. Les premières années reposent sur peu de transferts. Seule la langue détectée est prise en compte. Source : table `language_yearly.csv` (colonnes `same_language_share`, `expected_same_language_share`, `assortativity`).""",
        "en": """**What the chart shows**

Three yearly curves (2016 to 2024), all on the same scale from 0 to 1: in blue (circles) the observed share of forwards that stay within the same language; in orange (squares) the share expected if language did not matter; in green (triangles) the assortativity, which equals 0 when language is ignored.

**How to read it**

If the blue curve is above the orange, forwards stay within the language more than chance would predict. Assortativity summarizes this gap on a normalized scale: (observed − expected) / (1 − expected), 1 = never crossing from one language to another.

**What is observed**

The observed share is almost constant, between about 0.96 and 0.99 (about 0.96 in 2016, about 0.99 in 2018-2021, about 0.98 afterward). The expected share varies: about 0.73 in 2016, about 0.82 in 2017, a maximum of about 0.95 in 2018, then a decline to about 0.79 in 2024. Assortativity stays between about 0.81 and 0.95: a peak of about 0.95 in 2017, a dip of about 0.81 in 2020, about 0.89 in 2024. Closure by language does not decrease, even though chance would predict fewer and fewer intra-language forwards.

**Interpretation caveats**

The expected value depends on the distribution of languages; when Russian weighs more (2018-2020), the expected value rises and assortativity mechanically falls. The early years rest on few forwards. Only the detected language is taken into account. Source: table `language_yearly.csv` (columns `same_language_share`, `expected_same_language_share`, `assortativity`).
""",
        "ru": """**Что показывает график**

Три годовые кривые (с 2016 по 2024) на общей шкале от 0 до 1: синяя (кружки) наблюдаемая доля пересылок (forwards), остающихся внутри одного языка; оранжевая (квадраты) доля, ожидаемая, если бы язык не имел значения; зелёная (треугольники) ассортативность, равная 0, когда язык игнорируется.

**Как читать**

Если синяя кривая выше оранжевой, пересылки остаются внутри языка чаще, чем предсказывает случайность. Ассортативность подытоживает этот разрыв в нормированном виде: (наблюдаемая − ожидаемая) / (1 − ожидаемая), 1 = пересылок между языками никогда нет.

**Что наблюдается**

Наблюдаемая доля почти постоянна, примерно от 0,96 до 0,99 (около 0,96 в 2016, около 0,99 в 2018–2021, около 0,98 позже). Ожидаемая доля меняется: около 0,73 в 2016, около 0,82 в 2017, максимум около 0,95 в 2018, затем снижение до около 0,79 в 2024. Ассортативность держится между примерно 0,81 и 0,95: пик около 0,95 в 2017, минимум около 0,81 в 2020, около 0,89 в 2024. Языковая замкнутость не ослабевает, хотя случай предсказывал бы всё меньше внутриязыковых пересылок.

**Ограничения интерпретации**

Ожидаемая доля зависит от распределения языков; когда вес русского выше (2018–2020), ожидаемая доля растёт, а ассортативность механически снижается. Первые годы опираются на малое число пересылок. Учитывается только определённый язык. Источник: таблица `language_yearly.csv` (столбцы `same_language_share`, `expected_same_language_share`, `assortativity`).""",
    },
    "language_yearly_shares": {
        "fr": """**Ce que montre le graphique**

Huit courbes annuelles (2016 à 2024), une par langue (russe, ukrainien, anglais, persan, allemand, espagnol, arabe, italien). L'ordonnée est la part de la langue parmi les canaux actifs de langue connue, sur une échelle logarithmique (de 10^-3 à 10^0 = 100 %).

**Comment le lire**

Sur une échelle logarithmique, chaque graduation multiplie la valeur par 10 : une pente identique représente la même variation relative, quelle que soit la langue, ce qui permet de comparer une grande et une petite langue. Les années où la langue est absente ne sont pas tracées.

**Ce qu'on observe**

Le russe monte d'environ 0,5 (2016) à environ 0,8 (2017) puis reste stable autour de 0,85-0,87. Le persan fait l'inverse : environ 0,46 en 2016, puis baisse jusqu'à environ 0,011 en 2023 avant un léger regain (environ 0,017 en 2024). L'ukrainien grimpe de moins de 0,01 à environ 0,05 ; l'anglais passe d'environ 0,02 à environ 0,04. L'allemand émerge de moins de 10^-3 en 2017 jusqu'à un pic d'environ 0,03 en 2021 avant de redescendre vers 0,011. L'espagnol (environ 0,0035-0,004) et l'italien (environ 0,003) deviennent visibles à partir de 2022 ; l'arabe reste entre environ 10^-3 et 3 x 10^-3.

**Précautions d'interprétation**

L'échelle logarithmique rend les petites langues aussi visibles que le russe, alors que leurs effectifs sont très faibles (quelques canaux), donc leurs variations sont bruitées. Seule la langue détectée est utilisée. Source : table `language_yearly_by_language.csv` (colonnes `share_of_active`, `active_channels`).""",
        "en": """**What the chart shows**

Eight yearly curves (2016 to 2024), one per language (Russian, Ukrainian, English, Persian, German, Spanish, Arabic, Italian). The y axis is the share of the language among active channels with a known language, on a logarithmic scale (from 10^-3 to 10^0 = 100%).

**How to read it**

On a logarithmic scale, each tick multiplies the value by 10: an identical slope represents the same relative change, whatever the language, which allows comparing a large and a small language. Years in which the language is absent are not plotted.

**What is observed**

Russian rises from about 0.5 (2016) to about 0.8 (2017) then stays stable around 0.85-0.87. Persian does the opposite: about 0.46 in 2016, then declines to about 0.011 in 2023 before a slight rebound (about 0.017 in 2024). Ukrainian climbs from under 0.01 to about 0.05; English goes from about 0.02 to about 0.04. German emerges from under 10^-3 in 2017 to a peak of about 0.03 in 2021 before dropping back toward 0.011. Spanish (about 0.0035-0.004) and Italian (about 0.003) become visible from 2022; Arabic stays between about 10^-3 and 3 x 10^-3.

**Interpretation caveats**

The logarithmic scale makes small languages as visible as Russian, although their counts are very small (a few channels), so their variations are noisy. Only the detected language is used. Source: table `language_yearly_by_language.csv` (columns `share_of_active`, `active_channels`).
""",
        "ru": """**Что показывает график**

Восемь годовых кривых (с 2016 по 2024), по одной на язык (русский, украинский, английский, персидский, немецкий, испанский, арабский, итальянский). По оси Y доля языка среди активных каналов с известным языком в логарифмической шкале (от 10^-3 до 10^0 = 100 %).

**Как читать**

В логарифмической шкале каждое деление умножает значение на 10: одинаковый наклон означает одинаковое относительное изменение для любого языка, что позволяет сравнивать большой и малый язык. В годы, когда языка нет, кривая не рисуется.

**Что наблюдается**

Русский растёт с около 0,5 (2016) до около 0,8 (2017), затем держится около 0,85–0,87. Персидский движется в обратную сторону: около 0,46 в 2016, затем снижение до около 0,011 в 2023 и небольшой подъём (около 0,017 в 2024). Украинский вырастает с менее 0,01 до около 0,05; английский с около 0,02 до около 0,04. Немецкий поднимается с менее 10^-3 в 2017 до пика около 0,03 в 2021 и снова опускается к 0,011. Испанский (около 0,0035–0,004) и итальянский (около 0,003) становятся заметными с 2022 года; арабский колеблется между примерно 10^-3 и 3 x 10^-3.

**Ограничения интерпретации**

Логарифмическая шкала делает малые языки такими же заметными, как русский, хотя их численность очень мала (несколько каналов), поэтому их колебания шумные. Используется только определённый язык. Источник: таблица `language_yearly_by_language.csv` (столбцы `share_of_active`, `active_channels`).""",
    },
}