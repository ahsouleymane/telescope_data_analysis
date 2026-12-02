"""First page of the app: overview of the project (origin, goal, keywords, analyses, method, technologies, team)."""
from __future__ import annotations

import streamlit as st

from project_info import PROJECT

T = {   # all texts of the page: key -> {fr, en, ru}
    "title": {"fr": "Vue d'ensemble du projet", "en": "Project overview", "ru": "Обзор проекта"},
    "lead": {
        "fr": "TeleScope Data Analysis est un pipeline de traitement de données massives (PySpark) qui étudie comment "
              "l'information circule entre les canaux publics de Telegram : qui retransmet quoi, à qui, à quelle vitesse, "
              "et quels comportements sortent de l'ordinaire.",
        "en": "TeleScope Data Analysis is a big-data processing pipeline (PySpark) that studies how information moves between "
              "public Telegram channels: who forwards what, to whom, how fast, and which behaviours are out of the ordinary.",
        "ru": "TeleScope Data Analysis — конвейер обработки больших данных (PySpark), изучающий, как информация "
              "распространяется между публичными каналами Telegram: кто что пересылает, кому, как быстро и какое поведение "
              "выходит за рамки обычного."},
    "origin_h": {"fr": "D'où vient le projet", "en": "Where the project comes from", "ru": "Откуда проект"},
    "origin": {
        "fr": "- **Les données :** le jeu TeleScope [1] (GESIS – Leibniz Institute for the Social Sciences, DOI 10.7802/2825) rassemble "
              "des messages de canaux publics Telegram, livrés en 25 lots de fichiers bruts.\n"
              "- **Le problème :** à cette échelle (centaines de millions de messages, centaines de Go), les outils d'analyse en mémoire "
              "ne suffisent plus, et les travaux existants fournissent des jeux de données mais peu de chaînes de traitement reproductibles "
              "qui vont de la donnée brute à des résultats vérifiables.\n"
              "- **Le cadre :** ce travail est un projet universitaire de traitement de données massives (voir l'équipe ci-dessous).",
        "en": "- **The data:** the TeleScope dataset [1] (GESIS – Leibniz Institute for the Social Sciences, DOI 10.7802/2825) gathers "
              "messages from public Telegram channels, delivered as 25 batches of raw files.\n"
              "- **The problem:** at this scale (hundreds of millions of messages, hundreds of GB) in-memory analysis tools are not enough, "
              "and existing work provides datasets but few reproducible processing chains going from raw data to verifiable results.\n"
              "- **The setting:** this work is a university big-data project (see the team below).",
        "ru": "- **Данные:** набор TeleScope [1] (GESIS – Leibniz Institute for the Social Sciences, DOI 10.7802/2825) содержит "
              "сообщения публичных каналов Telegram в 25 пакетах необработанных файлов.\n"
              "- **Проблема:** при таком масштабе (сотни миллионов сообщений, сотни ГБ) инструментов анализа в памяти недостаточно, "
              "а существующие работы дают наборы данных, но мало воспроизводимых цепочек обработки от сырых данных до проверяемых результатов.\n"
              "- **Рамки:** работа — университетский проект по обработке больших данных (команда ниже)."},
    "goal_h": {"fr": "Où il va", "en": "Where it is going", "ru": "К чему он ведёт"},
    "goal": {
        "fr": "Construire, sur une seule machine modeste, une chaîne de traitement **reproductible** : données brutes → tables propres "
              "→ cinq analyses → application de consultation. Chaque résultat doit pouvoir être retrouvé et vérifié (commande par étape "
              "dans Docker, empreintes de tables) et chaque limite doit être dite : les résultats décrivent des **comportements observables**, "
              "pas des intentions ni des causes.",
        "en": "Build, on a single modest machine, a **reproducible** processing chain: raw data → clean tables → five analyses → "
              "a browsing application. Every result must be retrievable and verifiable (one command per step in Docker, table "
              "fingerprints) and every limit must be stated: results describe **observable behaviour**, not intentions or causes.",
        "ru": "Построить на одной скромной машине **воспроизводимую** цепочку обработки: сырые данные → чистые таблицы → пять анализов → "
              "приложение для просмотра. Каждый результат можно повторить и проверить (одна команда на этап в Docker, отпечатки таблиц), "
              "а каждое ограничение названо: результаты описывают **наблюдаемое поведение**, а не намерения или причины."},
    "kw_h": {"fr": "Mots-clés", "en": "Keywords", "ru": "Ключевые слова"},
    "kw": {
        "fr": ["données massives", "PySpark", "Telegram", "transferts de messages", "détection de communautés", "traçabilité",
               "anomalies", "reproductibilité"],
        "en": ["big data", "PySpark", "Telegram", "message forwarding", "community detection", "traceability", "anomalies",
               "reproducibility"],
        "ru": ["большие данные", "PySpark", "Telegram", "пересылки сообщений", "обнаружение сообществ", "прослеживаемость",
               "аномалии", "воспроизводимость"]},
    "tasks_h": {"fr": "Les cinq analyses", "en": "The five analyses", "ru": "Пять анализов"},
    "tasks_cols": {"fr": ["Thème", "Question posée", "Page"], "en": ["Theme", "Question asked", "Page"],
                   "ru": ["Тема", "Вопрос", "Страница"]},
    "tasks": {
        "fr": [("1 — Communautés", "Quels groupes de canaux se retransmettent surtout entre eux, et comment évoluent-ils dans le temps ?", "theme1"),
               ("2 — Langues", "Les communautés suivent-elles les langues ? Peut-on déduire la langue d'un canal par ses voisins ?", "theme2"),
               ("3 — Traçabilité", "Jusqu'où remonte-t-on la source d'un transfert, quel est le délai et quelles sources dominent ?", "theme3"),
               ("4 — Pics par ville", "Quand l'activité d'une ville s'emballe-t-elle, et les villes réagissent-elles ensemble ?", "theme4"),
               ("5 — Tendances atypiques", "Quels canaux se comportent de façon inhabituelle (relais instantanés, source unique, groupes coordonnés) ?", "theme5")],
        "en": [("1 — Communities", "Which groups of channels mostly forward to each other, and how do they evolve over time?", "theme1"),
               ("2 — Languages", "Do communities follow languages? Can a channel's language be inferred from its neighbours?", "theme2"),
               ("3 — Traceability", "How far back can a forward be traced, what is the delay and which sources dominate?", "theme3"),
               ("4 — City peaks", "When does a city's activity surge, and do cities react together?", "theme4"),
               ("5 — Atypical trends", "Which channels behave unusually (instant relays, single source, coordinated groups)?", "theme5")],
        "ru": [("1 — Сообщества", "Какие группы каналов в основном пересылают друг другу и как они меняются со временем?", "theme1"),
               ("2 — Языки", "Совпадают ли сообщества с языками? Можно ли вывести язык канала по соседям?", "theme2"),
               ("3 — Прослеживаемость", "Как далеко прослеживается источник пересылки, какова задержка и какие источники доминируют?", "theme3"),
               ("4 — Пики по городам", "Когда активность города резко растёт и реагируют ли города вместе?", "theme4"),
               ("5 — Нетипичные тенденции", "Какие каналы ведут себя необычно (мгновенные пересылки, один источник, координированные группы)?", "theme5")]},
    "method_h": {"fr": "Méthodologie", "en": "Methodology", "ru": "Методология"},
    "method": {
        "fr": "1. **Nettoyage** : messages bruts → table typée (job 1), suppression des copies de collecte (job 1b).\n"
              "2. **Tables dérivées** : chaînes de transferts (job 2), arêtes mensuelles entre canaux (job 3), statistiques par canal (job 4), "
              "activité par ville (job 5), indicateurs de comportement (job 6) — toutes en Parquet.\n"
              "3. **Analyses** : communautés par la méthode de Leiden et modularité ; langue par vote des voisins ; niveaux de traçabilité A–D ; "
              "score d'anomalie robuste (médiane et MAD) par ville ; douze indicateurs de comportement par canal.\n"
              "4. **Vérification** : chaque limite est explicitée et les résultats sont recoupés (précision par masquage, comparaisons d'échelle, empreintes de tables).\n"
              "5. **Reproductibilité** : une commande par étape dans Docker, partant des données déjà nettoyées.",
        "en": "1. **Cleaning**: raw messages → typed table (job 1), removal of collection duplicates (job 1b).\n"
              "2. **Derived tables**: forwarding chains (job 2), monthly edges between channels (job 3), per-channel statistics (job 4), "
              "city activity (job 5), behaviour indicators (job 6) — all in Parquet.\n"
              "3. **Analyses**: communities with the Leiden method and modularity; language by neighbour vote; traceability levels A–D; "
              "robust anomaly score (median and MAD) per city; twelve behaviour indicators per channel.\n"
              "4. **Verification**: every limit is stated and results are cross-checked (accuracy by masking, scale comparisons, table fingerprints).\n"
              "5. **Reproducibility**: one command per step in Docker, starting from the already cleaned data.",
        "ru": "1. **Очистка**: сырые сообщения → типизированная таблица (job 1), удаление дублей сбора (job 1b).\n"
              "2. **Производные таблицы**: цепочки пересылок (job 2), помесячные рёбра между каналами (job 3), статистика по каналам (job 4), "
              "активность по городам (job 5), индикаторы поведения (job 6) — всё в Parquet.\n"
              "3. **Анализы**: сообщества методом Leiden и модулярность; язык по голосованию соседей; уровни прослеживаемости A–D; "
              "устойчивая оценка аномальности (медиана и MAD) по городам; двенадцать индикаторов поведения канала.\n"
              "4. **Проверка**: каждое ограничение названо, результаты перепроверяются (точность по маскированию, сравнение масштабов, отпечатки таблиц).\n"
              "5. **Воспроизводимость**: одна команда на этап в Docker, начиная с уже очищенных данных."},
    "tech_h": {"fr": "Technologies utilisées", "en": "Technologies used", "ru": "Используемые технологии"},
    "tech_cols": {"fr": ["Technologie", "Rôle"], "en": ["Technology", "Role"], "ru": ["Технология", "Роль"]},
    "tech": {
        "fr": [("PySpark (mode local, 3 cœurs)", "traitement distribué des 570 Go de données sur une seule machine"),
               ("Parquet", "stockage en colonnes compressé : 12 tables, 0,42 % du volume lu"),
               ("Docker Compose + Makefile", "exécution par étape, environnement identique d'une machine à l'autre"),
               ("Python (pandas, pyarrow)", "analyses sur les tables dérivées et lecture des Parquet"),
               ("Méthode de Leiden", "détection de communautés dans le graphe de transferts"),
               ("Streamlit", "cette application : consultation en lecture seule des résultats en trois langues")],
        "en": [("PySpark (local mode, 3 cores)", "distributed processing of the 570 GB of data on a single machine"),
               ("Parquet", "compressed columnar storage: 12 tables, 0.42% of the volume read"),
               ("Docker Compose + Makefile", "step-by-step execution, identical environment from one machine to another"),
               ("Python (pandas, pyarrow)", "analyses on the derived tables and Parquet reading"),
               ("Leiden method", "community detection in the forwarding graph"),
               ("Streamlit", "this application: read-only browsing of the results in three languages")],
        "ru": [("PySpark (локальный режим, 3 ядра)", "распределённая обработка 570 ГБ данных на одной машине"),
               ("Parquet", "сжатое колоночное хранение: 12 таблиц, 0,42 % от прочитанного объёма"),
               ("Docker Compose + Makefile", "выполнение по этапам, одинаковая среда на разных машинах"),
               ("Python (pandas, pyarrow)", "анализ производных таблиц и чтение Parquet"),
               ("Метод Leiden", "обнаружение сообществ в графе пересылок"),
               ("Streamlit", "это приложение: просмотр результатов на трёх языках (только чтение)")]},
    "team_h": {"fr": "Équipe et cadre universitaire", "en": "Team and university setting", "ru": "Команда и университет"},
    "team_labels": {
        "fr": {"university": "Université", "institute": "École / institut", "course": "Discipline", "year": "Année universitaire",
               "supervisor": "Superviseur", "project_lead": "Chef de projet", "collaborator": "Collaborateur"},
        "en": {"university": "University", "institute": "School / institute", "course": "Course", "year": "Academic year",
               "supervisor": "Supervisor", "project_lead": "Project lead", "collaborator": "Collaborator"},
        "ru": {"university": "Университет", "institute": "Школа / институт", "course": "Дисциплина", "year": "Учебный год",
               "supervisor": "Научный руководитель", "project_lead": "Руководитель проекта", "collaborator": "Соисполнитель"}},
    "missing": {"fr": "À compléter dans project_info.py", "en": "To be filled in project_info.py",
                "ru": "Заполнить в project_info.py"},
    "guide_h": {"fr": "Comment lire cette application", "en": "How to read this application", "ru": "Как читать приложение"},
    "guide": {
        "fr": "- **Pipeline** : les tables produites, leur taille et les temps d'exécution mesurés.\n"
              "- **Thèmes 1 à 5** : synthèse, graphes et cartes expliqués en détail, tableaux et fichiers de chaque analyse.\n"
              "- **Catalogue des fichiers** : tous les CSV et Parquet, avec leur raison d'être.\n"
              "- **Rapport général** (dernière page) : le rapport complet du projet, section par section.",
        "en": "- **Pipeline**: the tables produced, their size and the measured execution times.\n"
              "- **Themes 1 to 5**: summary, charts and maps explained in detail, tables and files of each analysis.\n"
              "- **File catalogue**: all CSV and Parquet files, with their purpose.\n"
              "- **General report** (last page): the full project report, section by section.",
        "ru": "- **Конвейер**: созданные таблицы, их размер и измеренное время выполнения.\n"
              "- **Темы 1–5**: сводка, подробно объяснённые графики и карты, таблицы и файлы каждого анализа.\n"
              "- **Каталог файлов**: все CSV и Parquet с их назначением.\n"
              "- **Общий отчёт** (последняя страница): полный отчёт по проекту по разделам."},
    "limits_h": {"fr": "À garder en tête", "en": "Keep in mind", "ru": "Что важно помнить"},
    "limits": {
        "fr": "Le jeu ne contient pas le texte des messages : on mesure le comportement et le temps, pas le contenu. Seul l'auteur d'origine "
              "est conservé dans un transfert, la ville des canaux est déterminée indirectement et les niveaux de suspicion sont un moyen de tri, "
              "non une preuve.",
        "en": "The dataset has no message text: behaviour and timing are measured, not content. Only the original author is kept in a forward, "
              "channel cities are determined indirectly, and suspicion levels are a sorting aid, not proof.",
        "ru": "В данных нет текста сообщений: измеряются поведение и время, а не содержание. В пересылке сохраняется только исходный автор, "
              "город канала определяется косвенно, а уровни подозрительности — средство сортировки, а не доказательство."},
    "refs_h": {"fr": "Référence", "en": "Reference", "ru": "Источник"},
    "ref1": {"fr": "[1] Gangopadhyay S., Dessi D., Dimitrov D., Dietze S. TeleScope: A longitudinal dataset for aggregated user interactions "
                   "and information dissemination on Telegram. GESIS – Leibniz Institute for the Social Sciences. DOI : 10.7802/2825.",
             "en": "[1] Gangopadhyay S., Dessi D., Dimitrov D., Dietze S. TeleScope: A longitudinal dataset for aggregated user interactions "
                   "and information dissemination on Telegram. GESIS – Leibniz Institute for the Social Sciences. DOI: 10.7802/2825.",
             "ru": "[1] Gangopadhyay S., Dessi D., Dimitrov D., Dietze S. TeleScope: A longitudinal dataset for aggregated user interactions "
                   "and information dissemination on Telegram. GESIS – Leibniz Institute for the Social Sciences. DOI: 10.7802/2825."},
}


def page_overview(lang: str, kpis: list[tuple[str, str]], tr) -> None:
    """Render the overview page. `kpis` = (label key, value) pairs; `tr` translates the label keys."""
    g = lambda k: T[k][lang]
    st.title(tr("report_title"))
    st.subheader(g("title"))
    st.write(g("lead"))
    cols = st.columns(4)
    for col, (label_key, value) in zip(cols * 2, kpis[:8]):
        col.metric(tr(label_key), value)
    st.markdown(f"#### {g('origin_h')}")
    st.markdown(g("origin"))
    st.markdown(f"#### {g('goal_h')}")
    st.markdown(g("goal"))
    st.markdown(f"#### {g('kw_h')}")
    st.markdown(" ".join(f"`{k}`" for k in g("kw")))
    st.markdown(f"#### {g('tasks_h')}")
    c = g("tasks_cols")
    st.table({c[0]: [t[0] for t in g("tasks")], c[1]: [t[1] for t in g("tasks")]})
    st.markdown(f"#### {g('method_h')}")
    st.markdown(g("method"))
    st.markdown(f"#### {g('tech_h')}")
    c = g("tech_cols")
    st.table({c[0]: [t[0] for t in g("tech")], c[1]: [t[1] for t in g("tech")]})
    st.markdown(f"#### {g('team_h')}")
    labels = g("team_labels")
    for key, label in labels.items():
        value = (PROJECT.get(key) or "").strip()
        if value:
            st.markdown(f"- **{label} :** {value}" if lang == "fr" else f"- **{label}:** {value}")
        else:
            st.markdown(f"- **{label}:** :red[**{g('missing')}**]")
    st.markdown(f"#### {g('guide_h')}")
    st.markdown(g("guide"))
    st.markdown(f"#### {g('limits_h')}")
    st.markdown(g("limits"))
    st.caption(g("ref1"))