# Abstract
This work describes a big-data processing pipeline built with PySpark to analyze the spread of information in public Telegram channels, based on the TeleScope dataset \[1\]. Starting from 208.6 M messages (25 batches, 569.8 GB of data read), the pipeline builds typed tables of messages, forwarding chains back to the original message, the monthly graph of forwards between channels, and channel statistics. On these tables, five analysis tasks are solved: detection of channel communities, analysis of the linguistic structure, tracing of flows back to the source, search for synchronous activity peaks by city, and detection of atypical (suspicious) dissemination patterns. The solution is launched with a single command on any machine with Docker and reproduces the results from the cleaned data.

**Keywords:** big data, PySpark, Telegram, message forwarding, community detection, traceability, anomalies, reproducibility.

# 1. Introduction
## 1.1. Domain and relevance
Telegram is one of the largest platforms on which public channels function as mass media: the administrator publishes messages, and subscribers read and forward them. Forwarding is the main mechanism by which information spreads between channels. The header of a forwarded message preserves the original author and the date of the initial publication; forwards therefore make it possible to reconstruct where information came from and how fast it reached a channel.

The analysis of forwards has practical value: for researchers, it makes it possible to describe the structure of the information space (which groups of channels are closely linked, how language and geography influence the links); for analysts, to find the source of a message and its speed of dissemination; for platform administrators, to spot atypical channel behavior that deserves verification. The theoretical interest lies in network analysis and big-data methods: the volume of messages (hundreds of millions of records) does not allow processing by simple means on a single computer, hence the use of distributed pipelines.

State of the art. Public Telegram data have been studied: datasets of messages from channels and groups are known \[2\], as are community detection methods \[3–5\] and methods for finding coordinated behavior based on actions close in time \[7, 8\]. The TeleScope dataset \[1\] provides the metadata of about 500,000 channels and the messages of 71,000 public channels. To the author's knowledge, no reproducible pipeline that builds forwarding chains from messages and solves the listed tasks on this basis is described in open sources; this defines the contribution of this work.

## 1.2. Objective and structure of the work
**Objective** — to develop a reproducible pipeline for processing Telegram messages with PySpark and, with its help, to solve five tasks analyzing the spread of information. The report is structured as follows: Chapter 2 formulates the tasks and use cases, Chapter 3 gives an overview of comparable work, Chapters 4–5 describe the data and their limitations, Chapter 6 the methods, Chapters 7–11 the implementation, scaling, execution times, infrastructure and distribution, and Chapter 12 the results, followed by the conclusion.

# 2. Domain and task formulation
## 2.1. Analysis tasks
The work solves five tasks that form a sequence: from the structure of the network (tasks 1–2) to information flows (3), and then to their particularities in time, space and channel behavior (4–5). For each task, a measurable indicator makes it possible to judge success (Table 1).

*Table 1 — Analysis tasks and measurable indicators*

| **№** | **Analysis task**                                       | **Measurable result**                                                                                |
|-------|---------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| 1     | Channel communities and dissemination among them        | number of communities, modularity of the partition, share of forwards within communities             |
| 2     | Linguistic structure and its role in communities        | share of channels with a known language, community purity by language, homophily                     |
| 3     | Traceability of flows back to the source                | shares of forwards by levels A–D, forwarding delay, concentration of sources                         |
| 4     | Synchronous activity peaks by city                      | number of cities, episodes and synchronous peaks, order of reaction of cities by hour                |
| 5     | Atypical (suspicious) dissemination patterns            | number of channels with indicators, suspicion levels, groups of coordinated channels                 |

Task 5 is understood as the search for *atypical* patterns: a channel is deemed suspicious if its behavior differs significantly from that of the vast majority. This does not imply malicious intent: the data do not contain the text of the messages and do not allow one to judge intentions.

## 2.2. Use cases
*Table 2 — Use cases*

| **Actor**    | **Scenario**                                                                                                                      | **Result**                                                                 |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| Researcher   | Runs the pipeline on the cleaned data and compares the results on two machines                                                    | Confirmation of reproducibility: the table fingerprints coincide           |
| Analyst      | Opens the report application and chooses an analysis topic                                                                        | Charts, figures, formulas and a list of commented files                    |
| Analyst      | Consults the traceability results: levels A–D, sources, delays                                                                    | Tables and charts for topic 3 in the application                           |
| Verifier     | Opens the review list (flagged channels with their indicators and the main source) and manually checks the selected channels      | Review file ready for checking                                             |
| Developer    | Runs an isolated step with the make command                                                                                       | Tables and figures updated for this step                                   |

# 3. Overview of comparable work
The comparison relies on three groups of work: data on Telegram, network analysis methods, and methods for finding coordinated behavior (Table 3).

*Table 3 — Comparable work*

| **Work**                      | **Contribution**                                                                               | **Difference from this work**                                                                                               |
|-------------------------------|------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| TeleScope \[1\]               | metadata of about 500,000 channels, messages of 71,000 public channels, forwarding graphs      | this work builds forwarding chains, peaks by city and behavior indicators from the messages                                 |
| Pushshift Telegram \[2\]      | large collection of messages from public channels and groups; description of the structure     | emphasis on the pipeline and reproducibility, not on data collection                                                        |
| Louvain \[4\], Leiden \[3\]   | algorithms for partitioning a network into communities                                         | Leiden applied to the weighted forwarding graph of 267,000 channels                                                         |
| Coordination \[7, 8\]         | search for channels or accounts acting synchronously, by temporal proximity                    | proximity threshold adapted to forwards; groups found are verified by link density                                          |
| Spark \[9\], MapReduce \[10\] | models of distributed data processing                                                          | Spark chosen: same principle, but in memory and with the DataFrame API                                                      |

This overview leads to the following technical choices: for communities, the Leiden method, which guarantees the connectedness of communities \[3\] and improves on the Louvain method \[4\] on which most earlier work is based; for coordination, the criterion of temporal proximity of forwards of the same original message, by analogy with work on coordinated link sharing \[7, 8\].

# 4. Data and data model
## 4.1. Characteristics of the dataset
The source is the TeleScope dataset \[1\], licensed CC BY-NC-SA 4.0 (scientific use, DOI 10.7802/2825). It contains the channel metadata and one message file per channel. The work uses 25 batches of messages (569.8 GB read in total, about 23 GB per batch).

*Table 4 — Quantitative characteristics of the data*

| **Indicator**                                                        | **Value**                        |
|----------------------------------------------------------------------|----------------------------------|
| Messages read                                                        | 208,571,890                      |
| Invalid JSON lines                                                   | 0                                |
| Message copies removed                                               | 22,602,242 (10.8%)               |
| Unique messages                                                      | 185,969,648                      |
| Channels in the statistics table                                     | 70,965                           |
| Forwards from public channels (before copy removal)                  | 35,277,829 (16.9% of messages)   |
| Graph edges (source channel, destination channel, month)             | 6,880,522                        |
| Forwards after copy removal (levels A–D)                             | 33,010,845 (17.8% of messages)   |
| Chains: forwards back to the original message / original messages   | 31,705,915 / 20,560,928          |
| Channel metadata rows                                                | 534,136                          |
| Period (series by city)                                              | 22.09.2015 – 28.09.2024          |

![Data volume before and after copy removal](report_assets/72fab1dd20d244f290c8b8d621ff28cccf3610f3.png)

*Figure 1 — Data volume before and after copy removal*

The metadata do not concern only channels: 81% of the rows are user profiles, with no name, no activity hours and no forwards (Figure 2). These rows do not enter the analysis of peaks or of behavior.

![Composition of the channel metadata](report_assets/79d5bac245cd7fc1d87e812a174ab9a916f93d13.png)

*Figure 2 — Composition of the channel metadata*

## 4.2. Data model
The data are organized in Parquet tables produced by the PySpark jobs (Figure 3). The raw messages become a typed table of nine columns (clean), from which copies are removed (clean_dedup). All the other tables are derived from it: jobs 2 to 4 build the forwarding chains, the monthly edges and the per-channel statistics; job 5 aggregates activity by city, by day and by hour (using the city of each channel, obtained from topic 4); job 6 computes the channel behavior indicators used by topic 5. The model is relational and event-based: the message is an event, and the forward is a link between the original channel and the destination channel.

*Table 5 — Parquet tables of the pipeline*

| **Table**             | **Job** | **Content**                                                                         | **Rows**    |
|-----------------------|---------|-------------------------------------------------------------------------------------|-------------|
| clean                 | 1       | one message per row (channel, number, date, views, forwards, type, origin)          | 208,571,890 |
| clean_dedup           | 1b      | same columns, copies removed                                                        | 185,969,648 |
| chains                | 2       | one forward per row, with its rank and its delay relative to the original message   | 31,705,915  |
| edges_monthly         | 3       | number of forwards per pair of channels and per month                               | 6,880,522   |
| channel_stats         | 4       | totals per channel: messages, forwards received, views                              | 70,965      |
| city_daily            | 5       | messages per city and per day                                                       | 123,077     |
| city_hourly           | 5       | messages per city and per UTC hour                                                  | 1,776,492   |
| channel_behavior      | 6       | behavior indicators per channel                                                     | 69,909      |
| channel_hours         | 6       | messages per channel and per hour                                                   | 1,361,450   |
| coordinated_pairs     | 6       | pairs of channels relaying the same message a few seconds apart                     | 62,989      |
| cascades              | 6       | one row per heavily forwarded original message                                      | 157,483     |
| forward_speed_monthly | 6       | forwarding speed per month                                                          | 110         |

![Data model: the Parquet tables produced by the PySpark jobs](report_assets/3b7a88db81245a40ef297e4425fff82d45b1aa85.png)

*Figure 3 — Data model: the Parquet tables produced by the PySpark jobs*

The choice of Parquet is justified by the volume: the cleaned data occupy 2.4 GB for 569.8 GB read (0.42%) — the format is columnar and compressed, and Spark reads only the necessary columns.

# 5. Limitations of the data source
- The dataset does not contain the text of the messages: behavior and timing are therefore measured, not content.

- Telegram keeps only the original author in a forward: the intermediate links of the chain are not observed, and the order and delays are inferred from the dates.

- Forwards from a user or from a hidden author remain in the data but form neither an edge nor a chain; a forward from a channel without an original message number forms an edge but does not enter a chain (0.34% of forwards from channels).

- 81% of the metadata are user profiles; there are no coordinates (the geolocation field is filled for 9 rows out of 534,136), so the city is determined indirectly.

- Messages are collected only for public channels; a forward from a channel outside the dataset loses the original message.

- One archive (channel 1882152214) was corrupted and was restored by a script: the data of this channel may be incomplete.

- 10.8% of the messages were copies (collection duplicates), which had to be removed in a dedicated step.

These limitations were taken into account in the interpretation: the results describe the observable behavior of channels and prove neither intentions nor causes.

# 6. Algorithms and methods used
## 6.1. Channel communities (task 1)
The network is a weighted directed graph: the vertices are channels, and the weight of an edge is the number of forwards from channel A to channel B over the whole period. The quality of a partition into communities is measured by modularity \[5\]:

Q = (1 / 2m) · Σ_ij \[ A_ij − k_i·k_j / 2m \] · δ(c_i, c_j) (1)

where A_ij is the weight of the edge between i and j, k_i the weighted degree of vertex i, m the sum of the edge weights, c_i the community of vertex i and δ the Kronecker symbol. Q is higher the more forwards there are inside the communities than in a random graph with the same degrees. The partition is sought with the Leiden method \[3\], with a resolution parameter of 1.0 and a fixed random generator seed (42). To evaluate the agreement between two partitions (communities and languages, or neighboring years), the normalized mutual information \[6\] is used:

NMI(U, V) = I(U; V) / √( H(U) · H(V) ) (2)

where I is the mutual information and H the entropy of the partitions U and V. A value of 1 means that the partitions coincide. The sensitivity of the result to scale is checked with the "number of communities — resolution parameter" curve (values 0.5–2.0).

## 6.2. Languages (task 2)
The language of a channel is taken from the language detection file; for channels without a language, it is inferred by a vote of the forwarding neighbors — the language of the majority of the channels with which the channel exchanges messages. The structure of links by language is measured by homophily — the share of forwards within a single language compared with that expected under random mixing — and by community purity — the share of its most frequent language.

Voting rule: a channel receives the language that accounts for at least 80% of the weighted votes of its neighbors (both forwarding directions are taken into account; a language is retained if at least 50 channels have it). Accuracy is verified by masking 10% of the channels of known language and comparing the result of the inference with the original label; the baseline is the share of the most frequent language. The agreement of the partition into communities with the languages is measured by the NMI (2), the ARI, homogeneity and completeness.

## 6.3. Traceability (task 3)
Each forward belongs to one of four levels: **A** — from a channel, original message known (traceable to the message); **B** — from a channel, original message number absent (traceable to the channel); **C** — from a user; **D** — author hidden by privacy settings. For level A, it is checked whether the original channel and message are present in the dataset and whether the date in the header coincides with that of the message found. All the forwards of the same original message are ordered in time (rank r), and the delay is computed as

d = t_relay − t_origin (3)

and the share of fast forwards in a month as N(d \< 10 s) / N, where N is the number of forwards in the month.

## 6.4. Activity peaks by city (task 4)
The city of a channel is determined from the text of its name and from neighboring channels (the most frequent city among the channels with which there is an exchange; a vote of at least 60% is retained), and verified by the time zone estimated from the activity hours. For each city, a "messages per day" series is built. A day is judged anomalous if the number of messages is clearly above the usual level of the city over the preceding 56 days, taking the day of the week into account, and is at least 20. Consecutive anomalous days form an episode. A synchronous peak is a period in which at least three cities are simultaneously in anomaly; the order of reaction of the cities is determined from the hourly data.

The anomaly score of day t for a city is a robust z-score:

z_t = ( ln(1 + n_t) − w_d(t) − med_56 ) / max( 1.4826 · MAD_56 , 0.15 ) (4)

where n_t is the number of messages of the city during the day, w_d(t) the day-of-week correction (median of the series on that day minus the global median), med_56 the median of the preceding 56 days (at least 28 observations), MAD_56 the median absolute deviation over the same 56 days; the lower bound on dispersion 0.15 protects against zero variance. A day is anomalous if z_t ≥ 4 and n_t ≥ 20; only cities with at least 90 days with messages and at least 500 messages are retained. The order of reaction in a synchronous peak is determined by the hours: the first hour at which the city exceeds its usual level (median of the same day of the week and the same hour over the preceding 4 weeks) by at least a factor of three for two consecutive hours.

## 6.5. Atypical patterns (task 5)
For each of the 69,909 evaluated channels, 12 indicators are computed: 11 characterize the behavior of the channel itself (forwarding speed, dependence on a single source, daytime and nighttime publishing, fixed publication second, daily peaks, view gap, pure forwarding, fast forwarding from many sources, constant delay, high throughput, sudden volume growth) and one — membership in a dense group of coordinated channels. For continuous measures, the threshold is defined by

θ_k = max( q_0.99(x_k), f_k ) (5)

where q_0.99 is the 99th percentile of the measure over all channels and f_k a lower bound; the other thresholds are fixed. The suspicion level is the number of triggered indicators:

s = Σ_k 1\[ x_k \> θ_k \] (6)

levels: low (s = 1), medium (s = 2), high (s ≥ 3). This is a triage tool, not independently verified: the indicators overlap, and a high level proves nothing about intentions. Two channels form a pair if they forward the same original message at most 60 s apart and share at least 5 messages. The pairs are merged into groups by connected components; a group is dense when its density

ρ = 2e / ( n · (n − 1) ) (7)

is at least 0.5 with a number of channels n ≥ 5 (e is the number of pairs inside the group). Linked Telegram discussion groups (the chat of a channel that copies each publication within a few seconds) resemble instant forwarding in their operation and are distinguished separately.

# 7. Software Implementation
## 7.1. Architecture
The solution comprises four layers (Figure 4): raw data input, Spark processing (jobs 1–6), analysis with pandas and igraph (themes 1–5), and a report application built with Streamlit. Each stage reads the tables of the previous one and writes its own; the stages can therefore be run one at a time and interrupted at any moment.

![Pipeline architecture: from raw data to the report application](report_assets/24973debd559c03627fb09b5856f7fd8058e529c.png)

*Figure 4 — Pipeline architecture: from raw data to the report application*

The five analysis themes read the Parquet tables produced by Spark and a few source files; each writes its own tables, which the report application displays (Figure 5). Theme 2 reuses the communities from theme 1.

![Inputs and outputs of the five analysis themes](report_assets/e95467448d7083fbd615f748a3ce19407a895cda.png)

*Figure 5 — Inputs and outputs of the five analysis themes*

*Table 6 — Spark jobs*

| **Job**           | **What it computes**                                                                              | **Result**                          |
|-------------------|---------------------------------------------------------------------------------------------------|---------------------------------------|
| 1 cleaning        | one typed row per message (9 columns); service messages are ignored; Parquet per batch            | 208.6 M messages                      |
| 1b deduplication  | removes duplicate messages, writes a removal report                                               | 185.97 M unique                       |
| 2 chains          | all forwards of a single original message, ordered in time; delays                                | 31.7 M forwards in chains             |
| 3 edges           | graph of forwards by month                                                                        | 6.9 M edges                           |
| 4 statistics      | activity of each channel: messages, forwards, views, first and last dates                         | 70,965 channels                       |
| 5 cities per day  | number of messages per city and per day (and per hour)                                            | series for 75 cities                  |
| 6 indicators      | measures of channel behavior and pairs of coordinated channels                                    | 69,909 channels                       |

The row counts for jobs 1–4 refer to the data before duplicate removal; the tables after duplicate removal are given in Chapter 4.

## 7.2. Technologies and Justification of Choices
- **PySpark in local mode.** The same "process in parallel, then merge" principle as MapReduce \[10\], but in memory and with the DataFrame API that is convenient in Python \[9\]; simpler to test. A single JVM on 3 cores: the machine is a single one.

- **Parquet rather than HDFS.** The data do not fit on the internal disk with replication; reading the archives directly solves the problem, and the columnar format reduces the cleaned data to 0.44% of the original size.

- **Reading ZIP files without decompression.** Spark has no ZIP reader: job 1 passes it the list of files and parses them in Python (the zipfile module); Spark builds the typed DataFrame and writes the Parquet.

- **pandas and igraph for analysis.** After Spark, there remain tables of several million rows (6.9 M edges, 71,000 channels) that fit in memory.

- **Streamlit** for the report: all figures and charts are read from files; the application therefore shows the result of the last run and contains no hard-coded values.

## 7.3. Reliability and Quality
- Job 1 is resumable: a completed batch is skipped, and after a stop the computation resumes where it was interrupted.

- Archive integrity check: a corrupted ZIP is detected and restored by a script (one archive was restored).

- No invalid JSON lines; parsing errors and service messages are recorded in the cleaning log.

- 16 unit tests of the cleaning (without Spark) and an end-to-end check of jobs 1–4 on a single channel; each analysis script includes a self-check on synthetic data.

- Cross-checks: the number of messages and forwards matches across the log, the statistics, and the edges.

## 7.4. Features and Capabilities of the System
- One command per stage (make): jobs, themes, application, tests.

- Launch from the cleaned data, without the 570 GB of raw data.

- Report application: pages per theme, formulas, comments on each CSV and Parquet file, a description of the origin of each table.

- Reproducibility check: a fingerprint of each final table and a comparison of two runs.

- List of channels for manual verification with empty columns for labels.

# 8. Horizontal Scaling
Spark divides the work into tasks (partitions): the data are split into 48 shuffle partitions, each processed independently, and then the results are merged. In local mode, the tasks run on three cores of a single machine — this is vertical scaling within one machine, not scaling across nodes. The job code does not depend on the launch mode: for a cluster, only the address of the Spark master changes in the session configuration, while the number of partitions and the memory are set by environment variables (TELESCOPE_CORES, TELESCOPE_SPARK_MEMORY, TELESCOPE_SHUFFLE_PARTITIONS).

Justification of local mode: the volume of cleaned data is small (2.4 GB for 569.8 GB of input), and the bottleneck is reading the source files from an external disk (16–47 MB/s), which adding nodes does not speed up if the disk remains single. The network and shuffle cost on a cluster may, for tables of this size, exceed the gain.

**\[WARNING\] No experiment with multiple nodes or with a different number of cores was carried out; if a comparison of times as a function of resources is required, measurements are needed (please provide them if they exist).**

# 9. Timing Characteristics
The measurements were performed on the machine described in Chapter 10 with the following settings: 3 cores, 4 GB of JVM memory, 48 shuffle partitions, raw data on an external disk (NTFS).

*Table 7 — Execution times of the stages*

| **Stage**                    | **Conditions**                                                       | **Time**                                                                                         |
|------------------------------|----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| Job 1, one batch             | about 23 GB, 6.9–10.6 M messages                                     | 6.5–23 minutes (16–47 MB/s)                                                                      |
| Job 1, all 25 batches        | 569.8 GB, 208.6 M messages                                           | 24,428 s (6 h 47 min), 23 MB/s on average                                                        |
| Job 1b                       | duplicate removal (208.6 M to 186.0 M messages)                      | 3,862 s (1 h 04 min)                                                                             |
| Job 2                        | forward chains                                                       | 226 s (3 min 46 s)                                                                               |
| Job 3                        | monthly edges                                                        | 102 s (1 min 42 s)                                                                               |
| Job 4                        | statistics per channel                                               | 73 s (1 min 13 s)                                                                                |
| Job 5                        | messages per city, per day and per hour                              | 258 s (4 min 18 s)                                                                               |
| Job 6                        | channel behavior indicators                                          | 2,008 s (33 min 28 s)                                                                            |
| Jobs 1b to 6, total          | from the cleaned data                                                | 6,529 s (1 h 48 min 49 s)                                                                        |
| Theme 1, communities         | Leiden 102 s; full script with resolution curve and per year         | 1,066 s (17.8 min) on the first run; 268 s (4 min 28 s) on the following measurement             |
| Theme 2, languages           | language inference, homophily, flows                                 | 41 s                                                                                             |
| Theme 3, traceability        | levels A to D, source verification, delays                           | 177 s (2 min 57 s)                                                                               |
| Theme 4, cities and peaks    | target theme4: th4-1 to th4-5, including job 5                       | 468 s (7 min 48 s)                                                                               |
| Theme 5, atypical trends     | target theme5: job 6, then th5-1 to th5-5                            | 27,308 s (7 h 35 min 08 s)                                                                       |

Measurements of November 30, 2026 on the host machine, from the cleaned data, stage by stage. The total for jobs 1b to 6 is the sum of the measured durations. The targets for themes 4 and 5 rerun job 5 and job 6, whose duration is therefore included in those of the themes.

**\[WARNING\] The durations of stages th5-1 to th5-5 were not measured separately: theme 5 takes 7 h 35 min, far longer than the other stages, and the responsible stage has not been identified. Measure them one by one (make timed STEP=th5-1, etc.).**

**\[WARNING\] The gap between the 1,066 s of theme 1 (log of the first run) and the 268 s of the following measurement is unexplained: indicate whether the resolution curve, already computed, was reused.**

# 10. Development Infrastructure
*Table 8 — Infrastructure*

| **Component**          | **Configuration and role**                                                                                        |
|------------------------|-------------------------------------------------------------------------------------------------------------------|
| Operating system       | Debian 13 (Linux kernel 6.12); the Docker image is compatible with Ubuntu                                         |
| Computing resources    | Intel Core i7-6600U (4 threads, 3 used by Spark), 7.6 GB of RAM, 4 GB of JVM memory                               |
| Storage                | internal disk (about 350 GB) for the tables; external NTFS disk, read-only — raw data                             |
| Data processing        | PySpark 4.3.0 (local mode), Python 3.13, Java 17 in the image (OpenJDK 21 on the host), pandas, pyarrow, igraph   |
| Containerization       | Docker 26.1.5 and docker compose: image with Python, Java, and pinned library versions (requirements.lock)        |
| Launch management      | Makefile: one command per stage; tmux for long computations                                                       |
| Orchestration          | Airflow task graph prepared (the stages follow the order of the numbers), but not used in the computations        |
| Version control        | Git, a branch dedicated to the pipeline                                                                           |
| Report                 | Streamlit, launched with the command make app (port 8501)                                                         |

The configuration is adapted to the constraints of the machine: 7.6 GB of RAM does not allow two Spark jobs to run at the same time; the stages are therefore executed strictly one after another, and Spark's temporary files are placed on the internal disk. The image contains neither code nor data: they are mounted as folders, and the results are written under the user's name.

# 11. Distribution and Reproducibility
The distribution is a repository containing Dockerfile, docker-compose.yml, Makefile, requirements.lock, and launch instructions for Ubuntu, Debian, Fedora, Arch, macOS, and Windows (via WSL2).

**\[WARNING\] Provide the link to the project's open repository (it does not appear in the documents supplied).**

## 11.1. Launch Scenario
1.  Install Docker and add the user to the docker group.

2.  Clone the repository, create the .env file from the .env.example template, and specify the folders for the data and for Spark's temporary files.

3.  Build the image with the command make build (about 10 minutes; the library versions come from requirements.lock).

4.  Check the environment: make test and make selftest (16 tests and the scripts' self-checks).

5.  Run the stages: make from-clean (jobs 1b–4 from the cleaned data), then the themes with the commands make theme1 … theme5.

6.  Open the report: make app, address http://localhost:8501.

## 11.2. Reproducibility Check
The image pins the version of Python and the libraries, the UTC time zone, and the number of cores and shuffle partitions, and the analysis scripts fix the seeds of the random number generator. The check works as follows: on each machine, the fingerprint of the cleaned input data and the fingerprint of each final table are computed (content independent of row order and of Spark file names), and the fingerprints are then compared with the command make compare. Any difference in a table, down to the last digit, will be reported.

**\[WARNING\] The comparison of fingerprints between two machines has not yet been carried out: insert the result (number of identical and different tables) after the run on the second machine.**

Possible causes of differences, to be explained in the report if they appear: order of summation of floating-point numbers in Spark, arbitrary choice between equal records during duplicate removal, different processor architecture.

# 12. Study results
## 12.1. Channel communities (Task 1)
The forwarding graph contains 267,518 channels, 2,733,450 directed edges and 31.5 M forwards. The Leiden method (resolution parameter 1.0, random seed 42) identified **822 communities** with a modularity of **0.69**: **78.1%** of forwards take place within communities. The communities are unequal in size: the largest comprises 55,655 channels (20.8%), and the ten largest account for 66.4% of channels (Figure 6). Most of the large communities are Russian-speaking (share of the main language 94 to 100%), but the ten largest also include an English-speaking community (68%), a Ukrainian-speaking one (83%) and a German-speaking one (91%). The result is stable with respect to the resolution parameter: for values from 0.5 to 2.0, one obtains 732 to 822 communities and a modularity of 0.67 to 0.69. The Leiden computation took 102 seconds.

![The ten largest communities and their main language](report_assets/ddc1520c5bd5d1fe0a5d1bba4687821563618ff8.png)

*Figure 6 — The ten largest communities and their main language*

Over the years, the network grows and fragments: the number of communities rises from 91 (2017) to 1,664 (2024), and modularity from 0.60 to 0.80 (Figure 7). The composition of communities changes markedly: the normalized mutual information between adjacent years is 0.48–0.54, whereas a second computation with a different seed gives 0.85–0.999.

![Number of communities and modularity by year](report_assets/654fedf2f2ab4c33d5cca6f60df49fe2507600e5.png)

*Figure 7 — Number of communities and modularity by year*

## 12.2. Linguistic structure (Task 2)
The language is known for 69,213 of the 267,518 channels in the graph (25.9%); there are 47 languages in total, with Russian accounting for 85% of channels whose language is known. The communities are linguistically homogeneous: weighted purity of 0.952, median of 1.0, and for 92.8% of communities (out of 152 having at least three channels of known language) the main language accounts for at least 80%. However, a single language is spread across many communities (Russian across 582), so the agreement between the partitions is weak: NMI = 0.249, ARI = 0.036, homogeneity 0.694, completeness 0.152. The partition by language is not the same as the partition by topic.

Forwards are closed by language: among channels of known language, 98.1% of forwards stay within the language, versus 85.6% expected (ratio 1.15, assortativity 0.865). For small languages, the ratio to the random expectation is much higher (Ukrainian 33, English 37, Persian 131) (Figure 8). The most pronounced cross-language flows are Ukrainian → Russian (17.6% of forwards from Ukrainian channels) and English → Russian (11.0%). Across years, the share of intra-language forwards remains at 96–99%, while the expected share falls from 95% (2018) to 79% (2024): the network is becoming more diverse, but the closure persists (Figure 9).

![Share of forwards within the language: observed and expected](report_assets/689851771573f976d12f5156ee705c62bf43ab80.png)

*Figure 8 — Share of forwards within the language: observed and expected*

![Linguistic closure of forwards by year](report_assets/0c083e3e14d35b31a1fa9ff98ec36e45313485a4.png)

*Figure 9 — Linguistic closure of forwards by year*

For channels without a language, it is inferred by neighbor voting: the acceptance rule is a vote share of at least 0.8. The table of inferred languages contains 191,621 channels. Accuracy was checked by masking 10% of the known languages: **98.1%** against a baseline of 85.0% (always choosing the most frequent language); for a vote share of 0.9–1.0, accuracy reaches 98.3% (Figure 10).

![Accuracy of language inference by neighbor vote share](report_assets/d36c73ff0b631910d039b06e245ce88ac322ff28.png)

*Figure 10 — Accuracy of language inference by neighbor vote share*

## 12.3. Traceability (Task 3)
Of 33,010,845 forwards after deduplication, **96.05%** belong to level A (from a channel, original message known), 0.32% to level B (from a channel without a message number), 1.66% to level C (from a user) and 1.98% to level D (author hidden by privacy settings) (Figure 11). The chains cover 31.7 M forwards and 20.6 M original messages from 260,256 source channels; they are forwarded by 60,769 channels. On average, there are 1.54 forwards per message (median 1, maximum 4,809), and 77.1% of messages are forwarded only once.

![Traceability levels of forwards](report_assets/0b3ad0062e915355d64dffb7be129f910a3ca21e.png)

*Figure 11 — Traceability levels of forwards*

The median delay of the first forward is 1,676 seconds (about 28 minutes), and 54.0% of forwards occur within the first hour; there are no forwards earlier than the original message (Figure 12). The speed has changed: the median delay went from 102 minutes (2015) to 25 minutes (2018), then rose again to 59 minutes in 2024, and the share of forwards within the first hour fell from 63% (2018) to 50% (2024). Sources are highly concentrated: the 0.1% most-cited channels (260) produce 27.1% of forwards, 1% — 58.5%, 10% — 90.2% (Figure 13).

![Distribution of forwarding delays](report_assets/96f711721763492b26c5bc9af090ae302330b8cd.png)

*Figure 12 — Distribution of forwarding delays*

![Share of forwards attributable to the most-cited source channels](report_assets/72834d615065be683b67a5fe2b62222cf827b6cf.png)

*Figure 13 — Share of forwards attributable to the most-cited source channels*

Source verification shows the limits of the dataset: the original channel appears in the data for 85.0% of forwards, the original message itself is found for 47.1%, and for 38.0% the channel exists but not the message (deleted or outside the collection period). For the messages found, the date in the forward header coincides with that of the original: only 132 forwards show a discrepancy.

## 12.4. City-level activity peaks (Task 4)
Metadata with coordinates is almost nonexistent (9 rows out of 534,136); the city is therefore determined indirectly. A city is found for 36,656 rows (6.9%): from the text for 5,676 (15.5% of the rows found), from neighboring channels for 30,995 (84.6%); among genuine channels, a city exists for 27,604 out of 101,278 (27.3%). The accuracy of the neighbor method on channels whose city is masked is 93.2% (369 channels; "most frequent city" baseline — 15.7%); this estimate is optimistic, because the masked channels are mostly local. The hours in the activity file are confirmed to be in UTC (peak dispersion of 0.45 h in UTC versus 2.03 h in local time).

The analysis covers 75 cities between 22.09.2015 and 28.09.2024 (3,295 days). There are 1,070 anomalous city-days (0.43% out of 247,125), which form **604 episodes**: 538 (89.1%) last 1 to 2 days, 45 (7.5%) 3 to 7 days and 21 (3.5%) more than 7 days (Figure 14). The peaks are mostly brief surges.

![Episodes of anomalous activity by duration](report_assets/642bd8eaca7216704b9147bdc939472bc171d526.png)

*Figure 14 — Episodes of anomalous activity by duration*

**44 synchronized peaks** were found (at least 3 cities simultaneously); no peak shows an anomaly in more than half of the cities (a sign of a collection failure). The largest peak involves 33 cities out of 75 (44%) (Figure 15; full list in Appendix A). The order of reaction is established from hourly data: the gap between the first and the second city ranges from 1 to 15 hours (median about 6), and the gap between the first and the last from 8 to 93 hours (median about 37). At the daily scale, the first city was alone in only 2 peaks out of 10, whereas at the hourly scale the first city is different in 8 peaks out of 10: daily precision is therefore insufficient to establish the order of reaction.

![The 10 largest synchronized peaks by number of cities](report_assets/2d6d81ca3402db7e17f0e6edeed1f0bf68a0befd.png)

*Figure 15 — The 10 largest synchronized peaks by number of cities*

## 12.5. Atypical trends (Task 5)
In total, 69,909 channels were evaluated. At least one indicator fired for **4,322 channels (6.18%)**, at least two for 419, and at least three for 121 (Table 9, Figure 16). Most often, it is the single-source indicator that fires (1,737 channels): many channels forward only a single channel, which is common. The most selective are the rare indicators (views gap, throughput, abrupt volume).

*Table 9 — Indicators and number of flagged channels (out of 69,909)*

| **Indicator**   | **What it detects**                                           | **Channels** | **Share** |
|-----------------|---------------------------------------------------------------|--------------|-----------|
| fast_relay      | more than 44% of forwards within 10 s                         | 394          | 0.56%     |
| single_source   | 90% or more of forwards from a single source                  | 1,737        | 2.49%     |
| round_clock     | posts at every hour of the day without a pause                | 524          | 0.75%     |
| fixed_second    | always the same second of the minute                          | 663          | 0.95%     |
| daily_burst     | busiest day more than 200 times the median                    | 62           | 0.09%     |
| views_gap       | views very different from those expected                      | 13           | 0.02%     |
| pure_relay      | 99% or more of messages are forwards (at least 1000)          | 242          | 0.35%     |
| broad_instant   | fast forwarding from at least 100 sources                     | 44           | 0.06%     |
| steady_delay    | nearly constant delay (range of at most 10 s)                 | 173          | 0.25%     |
| high_throughput | at least 1000 messages per active day                         | 18           | 0.03%     |
| abrupt_volume   | at least 10,000 messages in 30 active days or fewer           | 51           | 0.07%     |
| in_tight_group  | member of a dense group of coordinated channels               | 959          | 1.37%     |

![Number of channels flagged by each indicator](report_assets/cec0b89eff4138103aa88a6e8e7374e4700e81fc.png)

*Figure 16 — Number of channels flagged by each indicator*

Suspicion levels: low (1 indicator) — 3,903 channels (5.58%), medium (2) — 298 (0.43%), high (3 or more) — 121 (0.17%). The two signal sources overlap little: of 959 channels belonging to dense groups, only 83 (8.7%) also show a behavioral indicator. Dense groups are composed mostly of channels that are ordinary when taken individually; it is their simultaneous action that is remarkable.

**Rise in instant forwards.** The share of forwards within 10 seconds is 1.72% in October 2015, about 1.56% in 2016–2019, then 3.67% in 2023 and 5.14% in 2024 (4.18% excluding September); the maximum is 9.71% in September 2024 (Figure 17). Forwards within 60 seconds remain at 10–14% until August 2024 and reach 22.6% in September.

![Share of fast forwards by month (red line — under 10 s, blue line — under 60 s)](report_assets/83ac87c350a0ea024cc7dae810199d21eef4bd19.png)

*Figure 17 — Share of fast forwards by month (red line — under 10 s, blue line — under 60 s)*

**September 2024.** Fast forwards rise from 38,331 (August) to 165,885, an increase of 127,554. The increase is strongly concentrated: the top channel provides 25.4% of the month's fast forwards, the top ten — 42.0%; 20 channels provide half, and 11 provide half of the increase itself (Figure 18). If one excludes 137 channels that forward almost instantly from a single source (including linked discussions), the September share falls from 9.74% to 7.83%; if one excludes only 60 linked or possible discussions — to 8.37%. The increase is therefore not explained by linked discussions alone.

![Share of September 2024 fast forwards attributable to the k most active channels](report_assets/933d902430bf06106ac07c47226a6ca27ede6e03.png)

*Figure 18 — Share of September 2024 fast forwards attributable to the k most active channels*

**Groups of coordinated channels.** 62,989 pairs were found, joined into 808 groups of 4,979 channels; the largest group (278 channels) has a low density (0.019): it is a chain of linked channels. Dense groups (at least 5 channels, density of at least 0.5) number 127 and comprise 959 channels (Figure 19). Coordination only means that the channels forward the same messages simultaneously: the cause may be a shared publishing tool, an editorial network or automation, and the data do not allow them to be distinguished.

![The 15 largest groups of channels forwarding the same messages a few seconds apart](report_assets/e80c651b7b9785725fa4227a4fe91d56b06ace4e.png)

*Figure 19 — The 15 largest groups of channels forwarding the same messages a few seconds apart*

**Flagged channels.** A list of 194 channels was compiled for manual verification: 114 with at least three behavioral indicators and 83 belonging to a dense group with at least one behavioral indicator. By type: 27 linked discussions, 15 possible discussions, 10 instant forwarders, 17 others and 125 outside the selection. The type is inferred from the name and the delay, without checking the content. The channel with the most indicators is Ukraine Reality (6 indicators): it copies more than 490 sources within 5 to 13 seconds, about 3,000 messages per day and 99.8% forwards (Appendix B). The channel list has not been manually verified; the results should therefore be read as atypical behavior, and not as confirmed bots or campaigns.

**\[WARNING\] Manual verification of a sample of channels (for example the first 20 and 20 chosen at random, with a type label) has not been carried out; without it, the precision of the indicators is not assessed.**

# Conclusion
A reproducible PySpark pipeline has been developed: starting from 208.6 M messages from public Telegram channels, it builds the tables of forwarding chains, the forwarding graph and channel statistics, and makes it possible to solve five analysis tasks. Main conclusions:

- in 6 h 47 min, the pipeline processes 570 GB on a single machine with 7.6 GB of RAM; the cleaned data occupy 0.42% of the volume read, and the subsequent analysis works on tables of several million rows;

- the forwarding network is strongly structured: 822 communities, modularity of 0.69, 78% of forwards within communities; forwards are closed by language (98.1% within the language versus 85.6% expected);

- 96.05% of forwards are traceable to the original message; the median delay of the first forward is about 28 minutes, and 0.1% of source channels produce 27% of forwards;

- anomalous activity by city is generally brief (89% of episodes last 1 to 2 days); 44 synchronized peaks were found, the largest affecting 33 cities out of 75;

- atypical trends concern 6.18% of channels; the share of instant forwards rose from 1.56% in 2016–2019 to 9.71% in September 2024, with the increase concentrated in a few dozen channels;

- the solution is launched with one command per stage in Docker, and fingerprint verification makes it possible to confirm the reproducibility of the results.

Limitations: absence of message text, absence of the intermediate links of the chains, city determined indirectly, and suspicion indicators not manually verified. Future work: manual annotation of a sample of channels, scalability measurements on several cores or nodes, comparison of fingerprints on a second machine, and integration of Airflow.

# References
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

# Appendix A. Synchronized peaks
All synchronized peaks in descending order of number of cities (ties — by date). "Cities" — number of cities simultaneously in anomaly (out of 75); "First by hour" — the city where activity rose first; "Gap" — by how many hours it preceded the second city; "Dispersion" — number of hours between the first and the last city; "—" — insufficient hourly data.

*Table 10 — Synchronized peaks*

| **№** | **Period**              | **Cities** | **First by hour**        | **Gap**   | **Dispersion** |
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

# Appendix B. Channels with the highest number of indicators
The names come from public metadata (names in Cyrillic are transliterated). The type is inferred from the name and the delay, without checking the content. The indicators signal atypical behavior, and not confirmed malicious intent.

*Table 11 — Channels with the highest number of indicators*

| **Channel**                             | **Type**            | **Messages** | **Indicators fired**                                                                |
|-----------------------------------------|---------------------|--------------|-------------------------------------------------------------------------------------|
| Ukraine Reality                         | —                   | 60,849       | fast_relay, pure_relay, broad_instant, steady_delay, high_throughput, abrupt_volume |
| Tvoy Melitopol'                         | linked discussion   | 25,234       | fast_relay, single_source, broad_instant, steady_delay, in_tight_group              |
| Lagebericht                             | possible discussion | 1,100        | fast_relay, single_source, pure_relay, steady_delay                                 |
| General McInerne                        | other               | 1,946        | fast_relay, single_source, pure_relay, steady_delay                                 |
| TAKSISTY ROSSII \| CHAT \| VESTI TAKSI  | linked discussion   | 13,225       | fast_relay, single_source, steady_delay, abrupt_volume                              |
| Chat - Informatsionnyy tsentr SK Rossii | linked discussion   | 120,878      | fast_relay, single_source, broad_instant, steady_delay                              |
| Politicheskiy Yumor Chat                | linked discussion   | 21,456       | fast_relay, single_source, steady_delay, abrupt_volume                              |

# Appendix C. Launch commands
*Table 12 — Main commands*

| **Command**                                    | **Purpose**                                                             |
|------------------------------------------------|-------------------------------------------------------------------------|
| make build                                     | build the Docker image                                                  |
| make test / make selftest                      | unit tests and script self-checks                                       |
| make from-clean                                | jobs 1b, 2, 3, 4 from the cleaned data                                  |
| make theme1 theme2 theme3                      | communities, languages, traceability                                    |
| make theme4                                    | cities, peaks, maps (includes job 5)                                    |
| make theme5                                    | job 6, indicators, verification list                                    |
| make app                                       | report application on port 8501                                         |
| make digest-clean / make digest / make compare | fingerprints of data and results, comparison of two runs                |