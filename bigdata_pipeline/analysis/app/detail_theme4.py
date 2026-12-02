# -*- coding: utf-8 -*-
"""Explications détaillées (FR / RU) du thème 4 : activité géolocalisée et pics anormaux."""

DETAIL = {
    "city_coverage_by_language": {
        "fr": """**Ce que montre le graphique**

Un diagramme à barres horizontales : pour chacune des 25 plus grandes langues dotées d'une liste de villes (gazetteer), la part des canaux de cette langue pour lesquels une ville a été trouvée, par n'importe quelle méthode. L'axe horizontal est un pourcentage (0 à environ 33 %) ; une barre = une langue (codes ru, uk, en, fa…). Une seule couleur, la longueur est la seule information ; l'absence de barre signifie 0 %.

**Comment le lire**

Comparez la longueur des barres d'une langue à l'autre : elle indique à quel point la ville d'un canal est « trouvable » dans cette langue, pas le poids de la langue. Pour les effectifs, voir la table source : ru compte 85 399 canaux (dont 25 069 avec ville), uk 4 454, en 3 703, fa 2 853, et les petites langues quelques dizaines de canaux seulement.

**Ce qu'on observe**

L'ukrainien (environ 33 %) et le russe (environ 29 %) sont les mieux couverts, devant le persan (environ 20 %) et le grec (environ 20 %, mais sur 10 canaux seulement). Suivent le portugais, le suédois (environ 10 %), le polonais, le slovaque, le tchèque (7 à 8 %). L'anglais (environ 2 %), l'espagnol, le français, le macédonien et le roumain restent autour de 2 à 6 %. L'hébreu, l'indonésien, le croate, le catalan, le somali et le néerlandais n'ont aucune barre : 0 canal avec ville.

**Précautions d'interprétation**

La ville d'un canal est déduite indirectement (nom dans le titre, la description ou le pseudonyme, puis vote des canaux voisins) : il n'y a pas de coordonnées dans les métadonnées. Le taux dépend de la liste de villes de chaque langue (1 à 6 villes pour ca, so, hr, he, id, nl), donc un 0 % ne prouve pas l'absence de géographie. Les petites langues reposent sur très peu de canaux. Comportement observé ≠ cause.

Tables sources : `language_coverage` (colonnes n_channels, n_with_city, share_with_city, in_gazetteer) et `city_coverage`, dossier geo_cities.""",
        "en": """**What the chart shows**

A horizontal bar chart: for each of the 25 largest languages that have a city list (gazetteer), the share of channels in that language for which a city was found, by any method. The horizontal axis is a percentage (0 to about 33%); one bar = one language (codes ru, uk, en, fa...). A single color, length is the only information; the absence of a bar means 0%.

**How to read it**

Compare bar lengths from one language to another: they indicate how "findable" a channel's city is in that language, not the weight of the language. For counts, see the source table: ru has 85,399 channels (of which 25,069 with a city), uk 4,454, en 3,703, fa 2,853, and the small languages only a few dozen channels.

**What is observed**

Ukrainian (about 33%) and Russian (about 29%) are the best covered, ahead of Persian (about 20%) and Greek (about 20%, but on only 10 channels). Next come Portuguese, Swedish (about 10%), Polish, Slovak, Czech (7 to 8%). English (about 2%), Spanish, French, Macedonian and Romanian remain around 2 to 6%. Hebrew, Indonesian, Croatian, Catalan, Somali and Dutch have no bar: 0 channels with a city.

**Interpretation caveats**

A channel's city is deduced indirectly (name in the title, the description or the username, then vote of neighboring channels): there are no coordinates in the metadata. The rate depends on each language's city list (1 to 6 cities for ca, so, hr, he, id, nl), so a 0% does not prove the absence of geography. Small languages rest on very few channels. Observed behavior ≠ cause.

Source tables: `language_coverage` (columns n_channels, n_with_city, share_with_city, in_gazetteer) and `city_coverage`, folder geo_cities.""",
        "ru": """**Что показывает график**

Горизонтальная столбчатая диаграмма: для каждого из 25 крупнейших языков, для которых есть список городов (газеттир), показана доля каналов этого языка, для которых найден город любым методом. Ось X — проценты (от 0 до примерно 33 %); один столбец — один язык (коды ru, uk, en, fa…). Цвет один, информация только в длине; отсутствие столбца означает 0 %.

**Как читать**

Сравнивайте длину столбцов между языками: она показывает, насколько часто город канала удаётся определить для этого языка, а не вес самого языка. Объёмы смотрите в исходной таблице: ru — 85 399 каналов (из них 25 069 с городом), uk — 4 454, en — 3 703, fa — 2 853, у малых языков всего несколько десятков каналов.

**Что видно**

Лучше всего охвачены украинский (около 33 %) и русский (около 29 %), затем персидский (около 20 %) и греческий (около 20 %, но всего по 10 каналам). Далее португальский, шведский (около 10 %), польский, словацкий, чешский (7–8 %). Английский (около 2 %), испанский, французский, македонский и румынский — примерно 2–6 %. У иврита, индонезийского, хорватского, каталанского, сомалийского и нидерландского столбцов нет: ни одного канала с городом.

**Оговорки при интерпретации**

Город канала определяется косвенно (название в заголовке, описании или имени, затем голосование соседних каналов): координат в метаданных нет. Доля зависит от списка городов для языка (от 1 до 6 городов у ca, so, hr, he, id, nl), поэтому 0 % не означает отсутствия географии. Малые языки опираются на очень малое число каналов. Наблюдаемое поведение ≠ причина.

Исходные таблицы: `language_coverage` (столбцы n_channels, n_with_city, share_with_city, in_gazetteer) и `city_coverage`, папка geo_cities.""",
    },
    "coverage_by_method": {
        "fr": """**Ce que montre le graphique**

Un diagramme à barres horizontales : nombre de canaux (axe horizontal, de 0 à plus de 30 000) pour lesquels une ville a été trouvée, selon la méthode. Cinq méthodes : `neighbours` (vote des canaux voisins dans le graphe des transferts, seuil de 60 % des voix), `direct_channel_language` (ville de la langue déclarée du canal citée dans son titre, sa description ou son pseudonyme), `direct_inferred` (même recherche avec la langue inférée au thème 2), `direct_title_language` (langue déduite de l'écriture du titre) et `direct_votes` (canaux n'ayant que des langues candidates, tranchées notamment par le fuseau horaire).

**Comment le lire**

Chaque barre est un effectif brut, pas un pourcentage. Comparez la part des méthodes directes (texte) à celle du vote des voisins.

**Ce qu'on observe**

Le vote des voisins domine : environ 31 000 canaux, soit environ 85 % du total. Parmi les méthodes directes, `direct_channel_language` donne environ 4 200 canaux, `direct_inferred` environ 1 250, `direct_title_language` quelques centaines au plus (environ 150) ; `direct_votes` est invisible à cette échelle (une dizaine de canaux).

**Précautions d'interprétation**

La ville vient surtout d'une déduction indirecte : plus de la moitié de la couverture repose sur la propagation par les voisins, dont la précision mesurée (93,2 % sur 369 canaux masqués) est probablement optimiste, car ces canaux sont surtout locaux. Les fuseaux horaires servent seulement de contrôle de cohérence : ils sont en heure standard, avec environ ±1 h de bruit. Un canal ayant plusieurs villes candidates peut être compté plusieurs fois, car le décompte est fait par ville et par méthode. Comportement observé ≠ cause.

Tables sources : `city_coverage` (langue, pays, ville, méthode, n_channels), `geo_summary` et `channel_geo`, dossier geo_cities.""",
        "en": """**What the chart shows**

A horizontal bar chart: number of channels (horizontal axis, from 0 to over 30,000) for which a city was found, by method. Five methods: `neighbours` (vote of neighboring channels in the forwarding graph, 60% vote threshold), `direct_channel_language` (city of the channel's declared language mentioned in its title, description or username), `direct_inferred` (same search with the language inferred in theme 2), `direct_title_language` (language deduced from the script of the title) and `direct_votes` (channels having only candidate languages, resolved notably by time zone).

**How to read it**

Each bar is a raw count, not a percentage. Compare the share of direct (text) methods with that of the neighbor vote.

**What is observed**

The neighbor vote dominates: about 31,000 channels, or about 85% of the total. Among direct methods, `direct_channel_language` gives about 4,200 channels, `direct_inferred` about 1,250, `direct_title_language` a few hundred at most (about 150); `direct_votes` is invisible at this scale (about ten channels).

**Interpretation caveats**

The city comes mostly from indirect deduction: more than half of the coverage rests on propagation by neighbors, whose measured precision (93.2% on 369 masked channels) is probably optimistic, because these channels are mostly local. Time zones serve only as a consistency check: they are in standard time, with about ±1 h of noise. A channel with several candidate cities can be counted several times, because the count is done per city and per method. Observed behavior ≠ cause.

Source tables: `city_coverage` (language, country, city, method, n_channels), `geo_summary` and `channel_geo`, folder geo_cities.""",
        "ru": """**Что показывает график**

Горизонтальная столбчатая диаграмма: число каналов (ось X, от 0 до более чем 30 000), для которых найден город, по методам. Пять методов: `neighbours` (голосование соседних каналов в графе пересылок, порог 60 % голосов), `direct_channel_language` (город языка канала назван в заголовке, описании или имени), `direct_inferred` (тот же поиск по языку, выведенному в теме 2), `direct_title_language` (язык определён по письму заголовка) и `direct_votes` (каналы, у которых есть только языки-кандидаты; выбор делается в том числе по часовому поясу).

**Как читать**

Каждый столбец — абсолютное число каналов, а не процент. Сравнивайте вклад прямых методов (по тексту) и голосования соседей.

**Что видно**

Преобладает голосование соседей: около 31 000 каналов, примерно 85 % всех найденных. Среди прямых методов `direct_channel_language` даёт около 4 200 каналов, `direct_inferred` — около 1 250, `direct_title_language` — не более нескольких сотен (около 150); `direct_votes` в этом масштабе не виден (около десятка каналов).

**Оговорки при интерпретации**

Город получен в основном косвенно: больше половины охвата дают соседи, а измеренная точность этого метода (93,2 % на 369 скрытых каналах) скорее завышена, так как такие каналы в основном локальные. Часовые пояса служат лишь проверкой согласованности: они даны в стандартном времени, шум около ±1 ч. Канал с несколькими городами-кандидатами может быть посчитан несколько раз, поскольку подсчёт идёт по городу и методу. Наблюдаемое поведение ≠ причина.

Исходные таблицы: `city_coverage` (язык, страна, город, метод, n_channels), `geo_summary` и `channel_geo`, папка geo_cities.""",
    },
    "top_cities": {
        "fr": """**Ce que montre le graphique**

Un diagramme à barres horizontales des 30 villes qui comptent le plus de canaux. L'axe horizontal est le nombre de canaux (de 0 à plus de 8 000) ; chaque ville apparaît une seule fois, tous langues et méthodes confondus. Le pays n'est ajouté au nom que si la ville est ambiguë. Une seule couleur : seule la longueur compte.

**Comment le lire**

Lisez de haut en bas : l'ordre est décroissant. Une barre indique combien de canaux ont été rattachés à la ville, pas combien de messages ils publient.

**Ce qu'on observe**

Moscou domine avec environ 8 100 canaux, soit plus du double de Saint-Pétersbourg (environ 3 950). Viennent Donetsk (environ 3 100), Khabarovsk (environ 1 770), Kharkiv (environ 1 700), Krasnodar (environ 1 540), Sébastopol (environ 1 240) et Rostov-sur-le-Don (environ 1 080). Le reste du classement (Vladivostok, Irkoutsk, Louhansk, Minsk, Kyiv, etc.) tourne autour de 900 à 270 canaux. Deux villes iraniennes (Téhéran, Mashhad) figurent dans la liste.

**Précautions d'interprétation**

La ville d'un canal est déduite indirectement (titre, description, vote des voisins) : le classement reflète donc la méthode autant que la géographie, et le vote des voisins favorise les grandes villes déjà bien représentées. Un nom de ville cité dans un titre peut désigner autre chose que le lieu du canal. Comportement observé ≠ cause.

:red[À préciser : la 4e place de Khabarovsk, devant Kharkiv, Novossibirsk ou Iekaterinbourg, est surprenante ; une partie des correspondances peut venir de formes adjectivales dans des titres administratifs (par exemple « хабаровского »), mais cela n'a pas été quantifié.]

Table source : `city_totals` (pays, ville, n_channels et décompte par méthode), dossier geo_cities.""",
        "en": """**What the chart shows**

A horizontal bar chart of the 30 cities with the most channels. The horizontal axis is the number of channels (from 0 to over 8,000); each city appears once, all languages and methods combined. The country is added to the name only if the city is ambiguous. A single color: only length matters.

**How to read it**

Read from top to bottom: the order is descending. A bar indicates how many channels were attached to the city, not how many messages they publish.

**What is observed**

Moscow dominates with about 8,100 channels, more than double Saint Petersburg (about 3,950). Then come Donetsk (about 3,100), Khabarovsk (about 1,770), Kharkiv (about 1,700), Krasnodar (about 1,540), Sevastopol (about 1,240) and Rostov-on-Don (about 1,080). The rest of the ranking (Vladivostok, Irkutsk, Luhansk, Minsk, Kyiv, etc.) ranges from about 900 to 270 channels. Two Iranian cities (Tehran, Mashhad) appear in the list.

**Interpretation caveats**

A channel's city is deduced indirectly (title, description, neighbor vote): the ranking therefore reflects the method as much as the geography, and the neighbor vote favors large cities that are already well represented. A city name mentioned in a title can refer to something other than the channel's location. Observed behavior ≠ cause.

:red[To be clarified: Khabarovsk's 4th place, ahead of Kharkiv, Novosibirsk or Yekaterinburg, is surprising; some of the matches may come from adjectival forms in administrative titles (for example "хабаровского"), but this has not been quantified.]

Source table: `city_totals` (country, city, n_channels and count by method), folder geo_cities.""",
        "ru": """**Что показывает график**

Горизонтальная столбчатая диаграмма 30 городов с наибольшим числом каналов. Ось X — число каналов (от 0 до более чем 8 000); каждый город показан один раз, все языки и методы вместе. Страна добавляется к названию только при неоднозначности. Цвет один: важна только длина.

**Как читать**

Читайте сверху вниз: порядок убывающий. Столбец показывает, сколько каналов отнесено к городу, а не сколько сообщений они публикуют.

**Что видно**

Москва лидирует с примерно 8 100 каналов, это более чем вдвое больше, чем у Санкт-Петербурга (около 3 950). Далее Донецк (около 3 100), Хабаровск (около 1 770), Харьков (около 1 700), Краснодар (около 1 540), Севастополь (около 1 240) и Ростов-на-Дону (около 1 080). Остальные города (Владивосток, Иркутск, Луганск, Минск, Киев и др.) — примерно от 900 до 270 каналов. В списке есть два иранских города (Тегеран, Мешхед).

**Оговорки при интерпретации**

Город канала определяется косвенно (заголовок, описание, голосование соседей), поэтому рейтинг отражает и метод, и географию; голосование соседей усиливает уже хорошо представленные крупные города. Название города в заголовке может означать не место канала. Наблюдаемое поведение ≠ причина.

:red[Уточнить: четвёртое место Хабаровска, выше Харькова, Новосибирска и Екатеринбурга, неожиданно; часть совпадений может давать прилагательная форма в административных названиях (например, «хабаровского»), но это не оценивалось количественно.]

Исходная таблица: `city_totals` (страна, город, n_channels и разбивка по методам), папка geo_cities.""",
    },
    "cities_anomalous_per_day": {
        "fr": """**Ce que montre le graphique**

Une série temporelle : pour chaque jour UTC (axe horizontal, de fin 2015 à fin septembre 2024), le nombre de villes en anomalie d'activité (axe vertical, de 0 à 25, sur 75 villes analysées). Un jour-ville est anormal si son score z est au moins 4 et s'il compte au moins 20 messages ; le score compare ln(1 + n), corrigé de l'effet du jour de la semaine, à la médiane des 56 jours précédents, divisée par max(1,4826 × MAD ; 0,15). Les bandes orange sont les pics synchronisés : périodes où au moins trois villes sont anormales ensemble. Une bande serait rouge si elle était « globale » (plus de la moitié des villes).

**Comment le lire**

La courbe bleue donne l'ampleur du phénomène jour par jour ; une bande indique la durée d'un pic synchronisé. Plus la courbe est haute au milieu d'une bande, plus un grand nombre de villes réagissent en même temps.

**Ce qu'on observe**

Jusqu'à 2020, la courbe reste le plus souvent entre 0 et 2 villes, avec quelques sursauts isolés (environ 8 début 2018, environ 6 fin 2018, environ 9 fin 2019). Les bandes se multiplient ensuite : environ 9 à 10 villes début et mi-2021, environ 18 vers septembre 2021, puis un groupe dense de bandes début 2022 avec un maximum d'environ 23 villes. Un pic net d'environ 24 villes apparaît en un seul jour vers mi-2023, et un autre d'environ 17 début 2024. Aucune bande rouge n'est visible.

**Précautions d'interprétation**

Chaque ville est un ensemble de canaux placés indirectement (pas de coordonnées dans les métadonnées). Les jours sont découpés en UTC. Un pic « global » peut venir d'une lacune de collecte plutôt que d'un événement : ici aucun ne dépasse la moitié des villes. Comportement observé ≠ cause ; le nombre de villes d'un pic synchronisé (jusqu'à 33) cumule les villes de tous ses jours, donc dépasse le maximum d'un seul jour.

Tables sources : `synchronized_peaks` (bandes) et `anomaly_episodes` ; la courbe est recalculée à partir de `city_daily` (job 5).""",
        "en": """**What the chart shows**

A time series: for each UTC day (horizontal axis, from late 2015 to late September 2024), the number of cities in activity anomaly (vertical axis, from 0 to 25, out of 75 cities analyzed). A city-day is anomalous if its z-score is at least 4 and it has at least 20 messages; the score compares ln(1 + n), corrected for the day-of-week effect, to the median of the previous 56 days, divided by max(1.4826 × MAD; 0.15). Orange bands are synchronized peaks: periods when at least three cities are anomalous together. A band would be red if it were "global" (more than half of the cities).

**How to read it**

The blue curve gives the magnitude of the phenomenon day by day; a band indicates the duration of a synchronized peak. The higher the curve in the middle of a band, the more cities react at the same time.

**What is observed**

Until 2020, the curve stays mostly between 0 and 2 cities, with a few isolated bursts (about 8 in early 2018, about 6 in late 2018, about 9 in late 2019). Bands then multiply: about 9 to 10 cities in early and mid-2021, about 18 around September 2021, then a dense group of bands in early 2022 with a maximum of about 23 cities. A sharp peak of about 24 cities appears on a single day around mid-2023, and another of about 17 in early 2024. No red band is visible.

**Interpretation caveats**

Each city is a set of channels placed indirectly (no coordinates in the metadata). Days are split in UTC. A "global" peak may come from a collection gap rather than an event: here none exceeds half of the cities. Observed behavior ≠ cause; the number of cities of a synchronized peak (up to 33) accumulates the cities of all its days, so it exceeds the maximum of a single day.

Source tables: `synchronized_peaks` (bands) and `anomaly_episodes`; the curve is recomputed from `city_daily` (job 5).""",
        "ru": """**Что показывает график**

Временной ряд: для каждого дня по UTC (ось X, с конца 2015 по конец сентября 2024) показано число городов с аномалией активности (ось Y, от 0 до 25, всего 75 проанализированных городов). День-город считается аномальным, если его z-оценка не ниже 4 и сообщений не менее 20; оценка сравнивает ln(1 + n) с поправкой на день недели с медианой за предыдущие 56 дней, делённой на max(1,4826 × MAD; 0,15). Оранжевые полосы — синхронные пики: периоды, когда одновременно аномальны не менее трёх городов. Полоса была бы красной, если бы пик был «глобальным» (более половины городов).

**Как читать**

Синяя линия показывает масштаб явления по дням; полоса — длительность синхронного пика. Чем выше линия внутри полосы, тем больше городов отреагировали одновременно.

**Что видно**

До 2020 года линия в основном держится на уровне 0–2 городов, с редкими всплесками (около 8 в начале 2018, около 6 в конце 2018, около 9 в конце 2019). Затем полос становится больше: около 9–10 городов в начале и середине 2021, около 18 примерно в сентябре 2021, потом плотная группа полос в начале 2022 с максимумом около 23 городов. Резкий пик около 24 городов приходится на один день в середине 2023, ещё один (около 17) — на начало 2024. Красных полос не видно.

**Оговорки при интерпретации**

Город — это набор каналов, расположенных косвенно (координат в метаданных нет). Дни считаются по UTC. «Глобальный» пик может быть следствием пропуска в сборе данных, а не события: здесь ни один не превышает половины городов. Наблюдаемое поведение ≠ причина; число городов синхронного пика (до 33) суммирует города всех его дней, поэтому больше максимума за один день.

Исходные таблицы: `synchronized_peaks` (полосы) и `anomaly_episodes`; линия пересчитывается из `city_daily` (job 5).""",
    },
    "episodes_per_month": {
        "fr": """**Ce que montre le graphique**

Un histogramme empilé : pour chaque mois (axe horizontal), le nombre d'épisodes d'anomalie qui ont commencé ce mois-là, toutes villes confondues (axe vertical, de 0 à environ 33). Un épisode est une suite de jours-villes anormaux (écart toléré d'un jour). Trois couleurs selon la durée : orange = `spike` (1 à 2 jours), bleu = `short` (3 à 7 jours), vert = `sustained` (plus de 7 jours).

**Comment le lire**

La hauteur totale d'une barre est le nombre d'épisodes commencés ; la part de chaque couleur donne la forme. Les graduations de l'axe sont espacées d'environ 9 barres.

**Ce qu'on observe**

L'orange domine presque partout : la plupart des épisodes sont de brefs sursauts (sur 604 épisodes au total, 89 % durent 1 à 2 jours). Jusqu'à 2020, les barres dépassent rarement 5, avec quelques mois à environ 7 à 10. Les hauteurs montent ensuite (environ 20 à 22 fin 2020 et été 2021). Le maximum est début 2022 : environ 33 épisodes, dont environ 12 courts et environ 9 prolongés, suivi d'une barre d'environ 22. Après 2022, de nombreux mois dépassent 15, avec des pics d'environ 26 à 27.

**Précautions d'interprétation**

Seuls les mois comptant au moins un épisode ont une barre : l'axe n'est donc pas un calendrier strictement régulier. Les villes ne sont pas équivalentes (ville déduite indirectement, volumes très différents) et la hausse peut refléter en partie la croissance des volumes, car un seuil d'au moins 20 messages s'applique. Comportement observé ≠ cause.

Table source : `anomaly_episodes` (city_key, start, end, n_days, shape, excess_posts…).""",
        "en": """**What the chart shows**

A stacked histogram: for each month (horizontal axis), the number of anomaly episodes that started that month, all cities combined (vertical axis, from 0 to about 33). An episode is a sequence of anomalous city-days (gap of one day tolerated). Three colors by duration: orange = `spike` (1 to 2 days), blue = `short` (3 to 7 days), green = `sustained` (more than 7 days).

**How to read it**

The total height of a bar is the number of episodes started; the share of each color gives the shape. The axis ticks are spaced about 9 bars apart.

**What is observed**

Orange dominates almost everywhere: most episodes are brief bursts (of 604 episodes in total, 89% last 1 to 2 days). Until 2020, bars rarely exceed 5, with a few months at about 7 to 10. Heights then rise (about 20 to 22 in late 2020 and summer 2021). The maximum is in early 2022: about 33 episodes, of which about 12 short and about 9 sustained, followed by a bar of about 22. After 2022, many months exceed 15, with peaks of about 26 to 27.

**Interpretation caveats**

Only months with at least one episode have a bar: the axis is therefore not a strictly regular calendar. Cities are not equivalent (city deduced indirectly, very different volumes) and the increase may partly reflect growth in volumes, because a threshold of at least 20 messages applies. Observed behavior ≠ cause.

Source table: `anomaly_episodes` (city_key, start, end, n_days, shape, excess_posts...).""",
        "ru": """**Что показывает график**

Гистограмма с накоплением: для каждого месяца (ось X) показано число эпизодов аномалии, начавшихся в этом месяце, по всем городам (ось Y, от 0 до примерно 33). Эпизод — серия аномальных дней-городов (допускается пропуск в один день). Три цвета по длительности: оранжевый — `spike` (1–2 дня), синий — `short` (3–7 дней), зелёный — `sustained` (более 7 дней).

**Как читать**

Полная высота столбца — число начавшихся эпизодов; доля цвета показывает форму. Подписи на оси стоят примерно через каждые 9 столбцов.

**Что видно**

Почти везде преобладает оранжевый: большинство эпизодов — краткие всплески (из 604 эпизодов 89 % длятся 1–2 дня). До 2020 года столбцы редко выше 5, иногда месяцы около 7–10. Затем высота растёт (около 20–22 в конце 2020 и летом 2021). Максимум — начало 2022: около 33 эпизодов, из них около 12 коротких и около 9 затяжных, затем столбец около 22. После 2022 года многие месяцы выше 15, с пиками около 26–27.

**Оговорки при интерпретации**

Столбец есть только у месяцев хотя бы с одним эпизодом: поэтому ось не является строго равномерным календарём. Города неравноценны (город определён косвенно, объёмы сильно различаются), а рост может отчасти отражать увеличение объёмов, так как действует порог не менее 20 сообщений. Наблюдаемое поведение ≠ причина.

Исходная таблица: `anomaly_episodes` (city_key, start, end, n_days, shape, excess_posts…).""",
    },
    "top_cities_series": {
        "fr": """**Ce que montre le graphique**

Six petits graphiques empilés, un par ville parmi les plus actives (Moscou, Donetsk, Saint-Pétersbourg, Kharkiv, Téhéran, Sébastopol). Axe horizontal commun : le temps (de fin 2015 à fin 2024). Axe vertical propre à chaque ville : nombre de messages publiés par jour par les canaux de la ville. Ligne grise : série quotidienne ; point rouge : jour anormal (score z ≥ 4 et au moins 20 messages).

**Comment le lire**

Comparez la forme de chaque série plutôt que les niveaux : les échelles verticales diffèrent d'une ville à l'autre (de 4 000 à 50 000). Un point rouge sur un sursaut isolé est un pic bref ; une grappe de points est un épisode plus long.

**Ce qu'on observe**

Les volumes croissent fortement. Début 2022, la série fait un saut net pour Donetsk (d'environ 3 000 à plus de 10 000 par jour, avec un pic d'environ 20 000), Kharkiv (d'environ 1 000 à environ 7 000) et Moscou (d'environ 7 000 à plus de 12 000), avec une grappe de points rouges. Moscou atteint environ 50 000 messages par jour en 2024. Téhéran suit une trajectoire plus stable (autour de 1 000) avec des points rouges isolés (environ 2 500 début 2020, environ 3 300 début 2024). Toutes les séries s'effondrent à la toute fin.

**Précautions d'interprétation**

La ville est déduite indirectement, et chaque série est faite de jours UTC. Les pics concernent la ville dans son ensemble, pas un canal. La chute finale est probablement un artefact de fin de collecte (dernier jour incomplet). Comportement observé ≠ cause.

:red[À préciser : un creux simultané apparaît début 2024 dans toutes les villes ; les sources lues ne permettent pas de dire s'il s'agit d'une lacune de collecte ou d'un changement réel d'activité.]

Tables sources : `city_daily` (job 5, série quotidienne) et `anomaly_episodes`.""",
        "en": """**What the chart shows**

Six small stacked charts, one per city among the most active (Moscow, Donetsk, Saint Petersburg, Kharkiv, Tehran, Sevastopol). Shared horizontal axis: time (from late 2015 to late 2024). Vertical axis specific to each city: number of messages published per day by the city's channels. Gray line: daily series; red dot: anomalous day (z-score ≥ 4 and at least 20 messages).

**How to read it**

Compare the shape of each series rather than the levels: the vertical scales differ from one city to another (from 4,000 to 50,000). A red dot on an isolated burst is a brief peak; a cluster of dots is a longer episode.

**What is observed**

Volumes grow strongly. In early 2022, the series jumps sharply for Donetsk (from about 3,000 to over 10,000 per day, with a peak of about 20,000), Kharkiv (from about 1,000 to about 7,000) and Moscow (from about 7,000 to over 12,000), with a cluster of red dots. Moscow reaches about 50,000 messages per day in 2024. Tehran follows a more stable trajectory (around 1,000) with isolated red dots (about 2,500 in early 2020, about 3,300 in early 2024). All series collapse at the very end.

**Interpretation caveats**

The city is deduced indirectly, and each series is made of UTC days. Peaks concern the city as a whole, not a single channel. The final drop is probably a collection-end artifact (incomplete last day). Observed behavior ≠ cause.

:red[To be clarified: a simultaneous dip appears in early 2024 in all cities; the sources read do not say whether it is a collection gap or a real change in activity.]

Source tables: `city_daily` (job 5, daily series) and `anomaly_episodes`.""",
        "ru": """**Что показывает график**

Шесть небольших графиков друг под другом — по одному для самых активных городов (Москва, Донецк, Санкт-Петербург, Харьков, Тегеран, Севастополь). Общая ось X — время (с конца 2015 до конца 2024). Ось Y у каждого города своя: число сообщений в день, опубликованных каналами города. Серая линия — ежедневный ряд; красная точка — аномальный день (z ≥ 4 и не менее 20 сообщений).

**Как читать**

Сравнивайте форму рядов, а не уровни: вертикальные шкалы у городов разные (от 4 000 до 50 000). Красная точка на одиночном всплеске — краткий пик; скопление точек — более длинный эпизод.

**Что видно**

Объёмы сильно растут. В начале 2022 года ряд резко скачет у Донецка (примерно с 3 000 до более 10 000 в день, пик около 20 000), Харькова (примерно с 1 000 до около 7 000) и Москвы (примерно с 7 000 до более 12 000), здесь же скопление красных точек. Москва к 2024 году достигает около 50 000 сообщений в день. Тегеран ведёт себя ровнее (около 1 000) с отдельными красными точками (около 2 500 в начале 2020, около 3 300 в начале 2024). В самом конце все ряды обрушиваются.

**Оговорки при интерпретации**

Город определён косвенно, дни считаются по UTC. Пики относятся к городу в целом, а не к отдельному каналу. Финальный обвал, вероятно, артефакт конца сбора (неполный последний день). Наблюдаемое поведение ≠ причина.

:red[Уточнить: в начале 2024 года во всех городах одновременно виден провал; по прочитанным источникам нельзя сказать, это пропуск в сборе данных или реальное изменение активности.]

Исходные таблицы: `city_daily` (job 5, ежедневный ряд) и `anomaly_episodes`.""",
    },
    "map_anomaly_activity": {
        "fr": """**Ce que montre la carte**

Une carte interactive (Plotly) avec une bulle par ville ayant au moins un épisode d'anomalie et une position connue. Taille de la bulle : nombre d'épisodes (7 + 3 × racine carrée du nombre, plafonnée à 40 px). Couleur : log10 du total de messages en excès, de jaune pâle à rouge sombre (échelle YlOrRd), avec une barre de couleurs « log10(excess posts) » à droite. Les messages en excès sont la somme, sur les jours anormaux, de l'écart au niveau attendu. Fond : projection Natural Earth, pays délimités en gris, terres beige clair, océans bleu pâle, noms de pays en gris discret ; la vue s'ajuste aux villes. Il n'y a ni menu ni curseur.

**Comment l'utiliser**

Survolez une bulle : l'infobulle donne la ville, le nombre d'épisodes (avec le partage spike, short, sustained), le nombre de jours anormaux, les messages en excès et le plus grand pic (« x » fois le niveau attendu). Zoom et déplacement par la barre d'outils Plotly ou la souris.

**Ce qu'on peut y chercher**

Les villes où les épisodes sont nombreux (grosses bulles) et celles où les excès sont massifs (couleur sombre) : ce ne sont pas toujours les mêmes. Une grosse bulle claire = beaucoup de petits sursauts ; une petite bulle sombre = peu d'épisodes mais volumineux. On peut aussi repérer les regroupements régionaux. Les valeurs précises sont dans l'infobulle.

**Précautions d'interprétation**

La ville d'un canal est déduite indirectement (pas de coordonnées dans les métadonnées) ; la position est celle de la ville de la liste de coordonnées, pas du canal. Les villes sans position sont omises. Les journées sont en UTC ; un épisode peut refléter une lacune de collecte. Comportement observé ≠ cause.

:red[À préciser : le script charge plotly.js depuis un CDN par défaut (internet nécessaire) ; l'option --offline l'embarque. Le mode utilisé pour ce fichier n'est pas indiqué.]

Tables sources : `anomaly_episodes` et `city_coordinates` (country, city, lat, lon).""",
        "en": """**What the map shows**

An interactive map (Plotly) with one bubble per city that has at least one anomaly episode and a known position. Bubble size: number of episodes (7 + 3 × square root of the number, capped at 40 px). Color: log10 of total excess messages, from pale yellow to dark red (YlOrRd scale), with a "log10(excess posts)" color bar on the right. Excess messages are the sum, over anomalous days, of the gap to the expected level. Background: Natural Earth projection, countries outlined in gray, light beige land, pale blue oceans, country names in subtle gray; the view fits the cities. There is no menu or slider.

**How to use it**

Hover over a bubble: the tooltip gives the city, the number of episodes (with the spike, short, sustained split), the number of anomalous days, the excess messages and the largest peak ("x" times the expected level). Zoom and pan with the Plotly toolbar or the mouse.

**What to look for**

Cities where episodes are numerous (large bubbles) and those where excesses are massive (dark color): they are not always the same. A large pale bubble = many small bursts; a small dark bubble = few episodes but voluminous ones. Regional clusters can also be spotted. Precise values are in the tooltip.

**Interpretation caveats**

A channel's city is deduced indirectly (no coordinates in the metadata); the position is that of the city in the coordinates list, not of the channel. Cities without a position are omitted. Days are in UTC; an episode may reflect a collection gap. Observed behavior ≠ cause.

:red[To be clarified: the script loads plotly.js from a CDN by default (internet required); the --offline option embeds it. The mode used for this file is not stated.]

Source tables: `anomaly_episodes` and `city_coordinates` (country, city, lat, lon).""",
        "ru": """**Что показывает карта**

Интерактивная карта (Plotly): один пузырь на город, у которого есть хотя бы один эпизод аномалии и известная позиция. Размер пузыря — число эпизодов (7 + 3 × корень из числа, не более 40 px). Цвет — log10 суммарного избытка сообщений, от бледно-жёлтого до тёмно-красного (шкала YlOrRd), справа цветовая шкала «log10(excess posts)». Избыток сообщений — сумма по аномальным дням разницы с ожидаемым уровнем. Подложка: проекция Natural Earth, границы стран серым, суша светло-бежевая, океан бледно-голубой, названия стран приглушённо-серые; вид подгоняется под города. Меню и ползунков нет.

**Как использовать**

Наведите курсор на пузырь: во всплывающей подсказке город, число эпизодов (с разбивкой spike, short, sustained), число аномальных дней, избыток сообщений и самый большой пик («x» раз от ожидаемого уровня). Масштаб и перемещение — панелью Plotly или мышью.

**Что можно искать**

Города с множеством эпизодов (крупные пузыри) и с огромным избытком (тёмный цвет): это не всегда одни и те же города. Крупный светлый пузырь — много небольших всплесков; маленький тёмный — мало эпизодов, но объёмных. Можно также искать региональные группы. Точные значения — в подсказке.

**Оговорки при интерпретации**

Город канала определяется косвенно (координат в метаданных нет); позиция — это позиция города из списка координат, а не канала. Города без позиции пропускаются. Сутки считаются по UTC; эпизод может отражать пропуск в сборе данных. Наблюдаемое поведение ≠ причина.

:red[Уточнить: по умолчанию скрипт подгружает plotly.js из CDN (нужен интернет); параметр --offline встраивает библиотеку. Какой режим использован для этого файла, не указано.]

Исходные таблицы: `anomaly_episodes` и `city_coordinates` (country, city, lat, lon).""",
    },
    "map_city_correlation": {
        "fr": """**Ce que montre la carte**

Une carte interactive des paires de villes dont les anomalies sont les plus corrélées. Points gris foncé : les villes (taille selon le nombre d'épisodes). Lignes : une par paire retenue (corrélation d'au moins 0,35 par défaut, 80 paires au plus, 4 liens par ville au plus). Largeur de ligne : force de la corrélation, en trois classes (fine, moyenne, épaisse) selon les terciles. Couleur : orange = une ville suit l'autre de 1 à 3 jours ; bleu = même jour. La corrélation porte sur les scores d'anomalie positifs, pour les 40 villes les plus actives, avec décalages de −3 à +3 jours. Fond : Natural Earth, pays en gris.

**Comment l'utiliser**

Le menu « Links shown » propose : tous les liens, seulement « une ville suit l'autre », seulement « même jour ». Un clic sur la légende masque ou montre un groupe. Survolez le petit point au milieu d'une ligne : paire, corrélation et ville qui réagit en premier, avec le décalage en jours. Zoom et déplacement par la barre Plotly.

**Ce qu'on peut y chercher**

Des faisceaux de lignes entre villes proches (même région) ou lointaines, des villes-pivots très reliées, et la proportion d'orange (décalages) par rapport au bleu (même jour). Les valeurs précises dépendent des données.

**Précautions d'interprétation**

Une corrélation d'anomalies ne prouve pas qu'une ville influence l'autre : un événement commun, une lacune de collecte ou un pic « global » peuvent lier beaucoup de villes. La ville est déduite indirectement (pas de coordonnées dans les métadonnées) ; les jours sont en UTC, donc un décalage d'un jour peut être un effet de fuseau (heure standard, ±1 h de bruit). Comportement observé ≠ cause.

Tables sources : `city_pair_correlation` (city_a, city_b, corr_lag0, best_lag_days, best_corr), `anomaly_episodes`, `city_coordinates`.""",
        "en": """**What the map shows**

An interactive map of the city pairs whose anomalies are most correlated. Dark gray points: the cities (size by number of episodes). Lines: one per retained pair (correlation of at least 0.35 by default, at most 80 pairs, at most 4 links per city). Line width: strength of the correlation, in three classes (thin, medium, thick) by terciles. Color: orange = one city follows the other by 1 to 3 days; blue = same day. The correlation is computed on positive anomaly scores, for the 40 most active cities, with lags from −3 to +3 days. Background: Natural Earth, countries in gray.

**How to use it**

The "Links shown" menu offers: all links, only "one city follows the other", only "same day". Clicking the legend hides or shows a group. Hover over the small dot in the middle of a line: pair, correlation and the city that reacts first, with the lag in days. Zoom and pan with the Plotly toolbar.

**What to look for**

Bundles of lines between nearby cities (same region) or distant ones, highly connected hub cities, and the proportion of orange (lags) versus blue (same day). Precise values depend on the data.

**Interpretation caveats**

A correlation of anomalies does not prove that one city influences another: a common event, a collection gap or a "global" peak can link many cities. The city is deduced indirectly (no coordinates in the metadata); days are in UTC, so a one-day lag may be a time-zone effect (standard time, ±1 h of noise). Observed behavior ≠ cause.

Source tables: `city_pair_correlation` (city_a, city_b, corr_lag0, best_lag_days, best_corr), `anomaly_episodes`, `city_coordinates`.""",
        "ru": """**Что показывает карта**

Интерактивная карта пар городов с наиболее коррелированными аномалиями. Тёмно-серые точки — города (размер по числу эпизодов). Линии — по одной на отобранную пару (корреляция не ниже 0,35 по умолчанию, не более 80 пар, не более 4 связей на город). Толщина линии — сила корреляции, три класса (тонкая, средняя, толстая) по терцилям. Цвет: оранжевый — один город следует за другим на 1–3 дня; синий — в тот же день. Корреляция считается по положительным оценкам аномалий для 40 самых активных городов со сдвигами от −3 до +3 дней. Подложка: Natural Earth, страны серым.

**Как использовать**

Меню «Links shown» предлагает: все связи, только «один город следует за другим», только «в тот же день». Щелчок по легенде скрывает или показывает группу. Наведите курсор на маленькую точку в середине линии: пара, корреляция и город, отреагировавший первым, со сдвигом в днях. Масштаб и перемещение — панелью Plotly.

**Что можно искать**

Пучки линий между близкими (одного региона) или далёкими городами, города-узлы с множеством связей и соотношение оранжевых (сдвиг) и синих (в тот же день) линий. Точные значения зависят от данных.

**Оговорки при интерпретации**

Корреляция аномалий не доказывает, что один город влияет на другой: общее событие, пропуск в сборе данных или «глобальный» пик могут связать много городов. Город определён косвенно (координат в метаданных нет); дни считаются по UTC, поэтому сдвиг в один день может быть эффектом часового пояса (стандартное время, шум ±1 ч). Наблюдаемое поведение ≠ причина.

Исходные таблицы: `city_pair_correlation` (city_a, city_b, corr_lag0, best_lag_days, best_corr), `anomaly_episodes`, `city_coordinates`.""",
    },
    "map_city_links": {
        "fr": """**Ce que montre la carte**

Les mêmes corrélations que la carte précédente, mais une ville à la fois, en étoile. Le menu « City » choisit la ville centrale, marquée d'une étoile à contour rouge. Autour d'elle, jusqu'à 8 partenaires dont la corrélation d'anomalies est d'au moins 0,2, reliés par des lignes. Couleur : orange = les deux villes réagissent à 1 à 3 jours d'écart ; bleu = même jour. Taille du point partenaire : 9 + 14 × corrélation. Les autres villes sont de petits points gris. Le menu est trié par nombre de partenaires décroissant. Fond : Natural Earth ; le titre et la vue s'adaptent à la ville choisie.

**Comment l'utiliser**

Ouvrez le menu, choisissez une ville, puis survolez un partenaire : l'infobulle donne la corrélation avec la ville centrale et qui réagit en premier, avec le décalage en jours. Zoom et déplacement par la barre Plotly.

**Ce qu'on peut y chercher**

Les partenaires les plus proches géographiquement ou non, les villes qui précèdent leurs partenaires (orange, « X first ») ou les suivent, et la différence entre villes très connectées et villes isolées. Les valeurs précises dépendent des données.

**Précautions d'interprétation**

La carte est plus lisible que la précédente mais elle montre les mêmes limites : une corrélation d'anomalies n'est pas une causalité ; un événement commun ou une lacune de collecte peut créer des liens. La ville d'un canal est déduite indirectement (pas de coordonnées dans les métadonnées) ; les jours sont en UTC, fuseaux en heure standard (±1 h de bruit). Seules les villes parmi les 40 plus actives peuvent apparaître. Comportement observé ≠ cause.

Tables sources : `city_pair_correlation`, `anomaly_episodes`, `city_coordinates`.""",
        "en": """**What the map shows**

The same correlations as the previous map, but one city at a time, in a star layout. The "City" menu chooses the central city, marked with a star with a red outline. Around it, up to 8 partners whose anomaly correlation is at least 0.2, connected by lines. Color: orange = the two cities react 1 to 3 days apart; blue = same day. Partner point size: 9 + 14 × correlation. The other cities are small gray dots. The menu is sorted by decreasing number of partners. Background: Natural Earth; the title and view adapt to the chosen city.

**How to use it**

Open the menu, choose a city, then hover over a partner: the tooltip gives the correlation with the central city and who reacts first, with the lag in days. Zoom and pan with the Plotly toolbar.

**What to look for**

The partners closest geographically or not, the cities that precede their partners (orange, "X first") or follow them, and the difference between highly connected cities and isolated ones. Precise values depend on the data.

**Interpretation caveats**

The map is more readable than the previous one but shows the same limits: a correlation of anomalies is not causation; a common event or a collection gap can create links. A channel's city is deduced indirectly (no coordinates in the metadata); days are in UTC, time zones in standard time (±1 h of noise). Only cities among the 40 most active can appear. Observed behavior ≠ cause.

Source tables: `city_pair_correlation`, `anomaly_episodes`, `city_coordinates`.""",
        "ru": """**Что показывает карта**

Те же корреляции, что на предыдущей карте, но по одному городу за раз, в виде звезды. Меню «City» выбирает центральный город, отмеченный звездой с красным контуром. Вокруг него — до 8 партнёров, корреляция аномалий с которыми не ниже 0,2, соединённых линиями. Цвет: оранжевый — города реагируют с разницей 1–3 дня; синий — в тот же день. Размер точки партнёра: 9 + 14 × корреляция. Остальные города — мелкие серые точки. Меню отсортировано по убыванию числа партнёров. Подложка: Natural Earth; заголовок и вид подстраиваются под выбранный город.

**Как использовать**

Откройте меню, выберите город, затем наведите курсор на партнёра: подсказка покажет корреляцию с центральным городом и кто отреагировал первым, со сдвигом в днях. Масштаб и перемещение — панелью Plotly.

**Что можно искать**

Какие партнёры ближе или дальше географически, какие города опережают партнёров (оранжевые, «X first») или следуют за ними, и чем отличаются сильно связанные города от изолированных. Точные значения зависят от данных.

**Оговорки при интерпретации**

Карта читается проще предыдущей, но ограничения те же: корреляция аномалий — не причинность; общее событие или пропуск в сборе данных могут создавать связи. Город канала определяется косвенно (координат в метаданных нет); дни считаются по UTC, часовые пояса в стандартном времени (шум ±1 ч). Могут появляться только города из числа 40 самых активных. Наблюдаемое поведение ≠ причина.

Исходные таблицы: `city_pair_correlation`, `anomaly_episodes`, `city_coordinates`.""",
    },
    "map_synchronized_peaks": {
        "fr": """**Ce que montre la carte**

La propagation d'un pic synchronisé (période où au moins trois villes sont en anomalie ensemble). Le menu « Synchronized peak » propose les plus grands pics (12 par défaut), classés par nombre de villes puis par messages en excès ; chaque entrée donne le numéro, les dates et le nombre de villes. Pour le pic choisi, chaque ville est un rond de taille fixe, coloré par le nombre d'heures écoulées après la première ville à réagir (échelle Viridis inversée : jaune = première, bleu-violet sombre = dernière ; barre « hours after first city »). Une étoile rouge entourée marque la première ville. Les autres villes sont des points gris clair. Fond : Natural Earth, pays en gris ; le titre et la vue s'adaptent.

**Comment l'utiliser**

Choisissez un pic dans le menu, puis survolez une ville : l'infobulle donne l'heure de début (UTC) et les heures écoulées depuis la première ville. Zoom et déplacement par la barre Plotly. Le titre indique combien de villes du pic ont un début mesurable.

**Ce qu'on peut y chercher**

Si la réaction part d'une région et se propage, si les villes proches réagissent ensemble, l'écart total (de quelques heures à plusieurs jours d'après le rapport) et si la première ville est nette ou presque simultanée avec d'autres. Les valeurs précises dépendent des données.

**Précautions d'interprétation**

Le début d'une ville est la première heure où elle dépasse au moins trois fois son niveau habituel pendant deux heures de suite : résolution d'une heure, donc ±1 h de bruit, et fuseaux en heure standard. La ville est déduite indirectement (pas de coordonnées dans les métadonnées). La première ville peut changer selon le seuil. Un pic « global » peut venir d'une lacune de collecte. Certaines villes n'ont pas de début mesurable et ne sont pas dessinées. Comportement observé ≠ cause.

:red[À préciser : le nombre d'entrées du menu (12 par défaut) peut avoir été modifié à la génération.]

Tables sources : `synchronized_peaks`, `sync_onsets` (sync_id, city_key, onset_utc, hours_after_first), `anomaly_episodes`, `city_coordinates` ; `lead_sensitivity` pour la stabilité de la première ville.""",
        "en": """**What the map shows**

The propagation of a synchronized peak (a period when at least three cities are in anomaly together). The "Synchronized peak" menu offers the largest peaks (12 by default), ranked by number of cities then by excess messages; each entry gives the number, the dates and the number of cities. For the chosen peak, each city is a fixed-size circle, colored by the number of hours elapsed after the first city to react (reversed Viridis scale: yellow = first, dark blue-violet = last; "hours after first city" bar). A circled red star marks the first city. The other cities are light gray dots. Background: Natural Earth, countries in gray; the title and view adapt.

**How to use it**

Choose a peak in the menu, then hover over a city: the tooltip gives the onset time (UTC) and the hours elapsed since the first city. Zoom and pan with the Plotly toolbar. The title indicates how many cities of the peak have a measurable onset.

**What to look for**

Whether the reaction starts from one region and spreads, whether nearby cities react together, the total spread (from a few hours to several days according to the report) and whether the first city is clear-cut or nearly simultaneous with others. Precise values depend on the data.

**Interpretation caveats**

A city's onset is the first hour when it exceeds at least three times its usual level for two consecutive hours: one-hour resolution, hence ±1 h of noise, and time zones in standard time. The city is deduced indirectly (no coordinates in the metadata). The first city can change depending on the threshold. A "global" peak may come from a collection gap. Some cities have no measurable onset and are not drawn. Observed behavior ≠ cause.

:red[To be clarified: the number of menu entries (12 by default) may have been changed at generation.]

Source tables: `synchronized_peaks`, `sync_onsets` (sync_id, city_key, onset_utc, hours_after_first), `anomaly_episodes`, `city_coordinates`; `lead_sensitivity` for the stability of the first city.""",
        "ru": """**Что показывает карта**

Распространение синхронного пика (период, когда не менее трёх городов одновременно аномальны). Меню «Synchronized peak» предлагает крупнейшие пики (по умолчанию 12), отсортированные по числу городов, затем по избытку сообщений; в каждом пункте указаны номер, даты и число городов. Для выбранного пика каждый город — круг фиксированного размера, цвет которого зависит от числа часов после первого отреагировавшего города (шкала Viridis в обратном порядке: жёлтый — первый, тёмный сине-фиолетовый — последний; шкала «hours after first city»). Красная звезда с контуром отмечает первый город. Остальные города — светло-серые точки. Подложка: Natural Earth, страны серым; заголовок и вид подстраиваются.

**Как использовать**

Выберите пик в меню, затем наведите курсор на город: подсказка покажет время начала (UTC) и число часов после первого города. Масштаб и перемещение — панелью Plotly. В заголовке указано, у скольких городов пика удалось измерить начало.

**Что можно искать**

Идёт ли реакция из одного региона и распространяется ли дальше, реагируют ли близкие города вместе, общий разрыв (от нескольких часов до нескольких суток, по данным отчёта) и чётко ли выделяется первый город или он почти одновременен с другими. Точные значения зависят от данных.

**Оговорки при интерпретации**

Начало города — первый час, когда он минимум втрое превышает обычный уровень два часа подряд: разрешение один час, то есть шум ±1 ч, а часовые пояса в стандартном времени. Город определён косвенно (координат в метаданных нет). Первый город может меняться в зависимости от порога. «Глобальный» пик может быть результатом пропуска в сборе данных. У части городов начало не измеряется, и они не нарисованы. Наблюдаемое поведение ≠ причина.

:red[Уточнить: число пунктов меню (по умолчанию 12) могло быть изменено при генерации.]

Исходные таблицы: `synchronized_peaks`, `sync_onsets` (sync_id, city_key, onset_utc, hours_after_first), `anomaly_episodes`, `city_coordinates`; `lead_sensitivity` — устойчивость первого города.""",
    },
}