<div align="center">

<img src="./assets/readme-header.svg" alt="Docker Learning Course — Developer Learning Series, Volume 11; 100 exercises, 13 modules, 10 full projects, 103 PDF pages" width="1080">

[**Practice workbook (PDF)**](./Docker_Practice_Workbook.pdf) &nbsp;·&nbsp; [Course roadmap](#02--course-roadmap) &nbsp;·&nbsp; [Getting started](#03--getting-started) &nbsp;·&nbsp; [Exercise index](#06--exercise-index) &nbsp;·&nbsp; [Resources](./resources/)

</div>

---

## 01 / Overview

Explore reproducible container workflows, image builds, persistence, networking, Compose, reliability and local deployment projects.

This repository is part of my personal learning portfolio. The aim is to build, test and refine independent solutions, using fictional engineering examples rather than production systems.

| Study format | Environment | Workbook |
| :--- | :--- | :--- |
| Self-paced · English | Docker / Compose | [103-page PDF](./Docker_Practice_Workbook.pdf) |

### Practice workbook

The offline edition contains all 100 exercises, a clickable module index, hints and expected results where provided, space for notes and test evidence, and a resource guide.

**[Open the workbook](./Docker_Practice_Workbook.pdf)** · [Download PDF](https://github.com/brunobraga66/docker-learning-course/raw/main/Docker_Practice_Workbook.pdf) · [Download course ZIP](https://github.com/brunobraga66/docker-learning-course/archive/refs/heads/main.zip)

## 02 / Course roadmap

| No. | Module | Exercises | Stage |
| :---: | :--- | :---: | :--- |
| 01 | [Fundamentals](./exercises/01_Fundamentals/) | 01–06 | Foundation |
| 02 | [Images and Dockerfiles](./exercises/02_Images_and_Dockerfiles/) | 07–11 | Foundation |
| 03 | [Containers and Configuration](./exercises/03_Containers_and_Configuration/) | 12–16 | Foundation |
| 04 | [Storage](./exercises/04_Storage/) | 17–21 | Core practice |
| 05 | [Networking](./exercises/05_Networking/) | 22–26 | Core practice |
| 06 | [Compose](./exercises/06_Compose/) | 27–31 | Core practice |
| 07 | [Build and Security](./exercises/07_Build_and_Security/) | 32–36 | Core practice |
| 08 | [Operations](./exercises/08_Operations/) | 37–40 | Core practice |
| 09 | [Projects](./exercises/09_Projects/) | 41–44 | Core practice |
| 10 | [Advanced Container Workflows](./exercises/10_Advanced_Container_Workflows/) | 45–60 | Advanced practice |
| 11 | [Compose and Reliability](./exercises/11_Compose_and_Reliability/) | 61–75 | Advanced practice |
| 12 | [Resources and Deployment Labs](./exercises/12_Resources_and_Deployment_Labs/) | 76–90 | Advanced practice |
| 13 | [Full Projects](./exercises/13_Full_Projects/) | 91–100 | Capstone |

## 03 / Getting started

```bash
git clone https://github.com/brunobraga66/docker-learning-course.git
cd docker-learning-course
```

Install Docker Engine or Docker Desktop with Compose. Use a disposable local lab, official images, localhost-only ports and dummy credentials. Record commands and configuration in the matching Markdown solution file.

## 04 / Study workflow

| Step | Practice |
| :---: | :--- |
| 01 | Read the task in `exercises/` and identify the expected result. |
| 02 | Write an independent implementation in the matching `solutions/` file. |
| 03 | Use `resources/` where the exercise specifies an input. |
| 04 | Test normal, boundary and invalid cases; record the results. |
| 05 | Refactor for clarity and commit the improvement. |

```text
docker-learning-course/
├── assets/       # README visual identity
├── exercises/    # Original task statements and hints
├── solutions/    # Independent implementations and working copies
├── resources/    # Fictional datasets and practice assets
├── Docker_Practice_Workbook.pdf
└── README.md
```

[Browse solutions](./solutions/) · [Resource guide](./resources/README.md)

## 05 / Full projects

Exercises 91–100 combine multiple skills into larger practical deliverables with acceptance criteria. Selected projects:

| No. | Project |
| :---: | :--- |
| 91 | [Static monitoring dashboard](./exercises/13_Full_Projects/ex91.md) |
| 94 | [Database lab](./exercises/13_Full_Projects/ex94.md) |
| 100 | [Engineering deployment suite](./exercises/13_Full_Projects/ex100.md) |

[Browse all ten full projects](./exercises/13_Full_Projects/)

## 06 / Exercise index

Expand a module to browse every exercise. The original task files remain the reference.

<details>
<summary><strong>01 / Fundamentals</strong> · 6 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 01 | [Version](./exercises/01_Fundamentals/ex01.md) |
| 02 | [Hello](./exercises/01_Fundamentals/ex02.md) |
| 03 | [Images](./exercises/01_Fundamentals/ex03.md) |
| 04 | [Lifecycle](./exercises/01_Fundamentals/ex04.md) |
| 05 | [Logs](./exercises/01_Fundamentals/ex05.md) |
| 06 | [Cleanup](./exercises/01_Fundamentals/ex06.md) |

</details>

<details>
<summary><strong>02 / Images and Dockerfiles</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 07 | [Base image](./exercises/02_Images_and_Dockerfiles/ex07.md) |
| 08 | [Dockerfile](./exercises/02_Images_and_Dockerfiles/ex08.md) |
| 09 | [Copy](./exercises/02_Images_and_Dockerfiles/ex09.md) |
| 10 | [Directory](./exercises/02_Images_and_Dockerfiles/ex10.md) |
| 11 | [Build argument](./exercises/02_Images_and_Dockerfiles/ex11.md) |

</details>

<details>
<summary><strong>03 / Containers and Configuration</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 12 | [Environment](./exercises/03_Containers_and_Configuration/ex12.md) |
| 13 | [Exit codes](./exercises/03_Containers_and_Configuration/ex13.md) |
| 14 | [Limits](./exercises/03_Containers_and_Configuration/ex14.md) |
| 15 | [Read only](./exercises/03_Containers_and_Configuration/ex15.md) |
| 16 | [Non-root](./exercises/03_Containers_and_Configuration/ex16.md) |

</details>

<details>
<summary><strong>04 / Storage</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 17 | [Volume](./exercises/04_Storage/ex17.md) |
| 18 | [Bind](./exercises/04_Storage/ex18.md) |
| 19 | [Persistence](./exercises/04_Storage/ex19.md) |
| 20 | [Tmpfs](./exercises/04_Storage/ex20.md) |
| 21 | [Cleanup](./exercises/04_Storage/ex21.md) |

</details>

<details>
<summary><strong>05 / Networking</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 22 | [Bridge](./exercises/05_Networking/ex22.md) |
| 23 | [DNS](./exercises/05_Networking/ex23.md) |
| 24 | [Ports](./exercises/05_Networking/ex24.md) |
| 25 | [Isolation](./exercises/05_Networking/ex25.md) |
| 26 | [Cleanup](./exercises/05_Networking/ex26.md) |

</details>

<details>
<summary><strong>06 / Compose</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 27 | [First Compose](./exercises/06_Compose/ex27.md) |
| 28 | [Two services](./exercises/06_Compose/ex28.md) |
| 29 | [Volume](./exercises/06_Compose/ex29.md) |
| 30 | [Healthcheck](./exercises/06_Compose/ex30.md) |
| 31 | [Cleanup](./exercises/06_Compose/ex31.md) |

</details>

<details>
<summary><strong>07 / Build and Security</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 32 | [Ignore](./exercises/07_Build_and_Security/ex32.md) |
| 33 | [Multi-stage](./exercises/07_Build_and_Security/ex33.md) |
| 34 | [Cache](./exercises/07_Build_and_Security/ex34.md) |
| 35 | [Secrets](./exercises/07_Build_and_Security/ex35.md) |
| 36 | [Least privilege](./exercises/07_Build_and_Security/ex36.md) |

</details>

<details>
<summary><strong>08 / Operations</strong> · 4 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 37 | [Inspect](./exercises/08_Operations/ex37.md) |
| 38 | [Stats](./exercises/08_Operations/ex38.md) |
| 39 | [Export](./exercises/08_Operations/ex39.md) |
| 40 | [Troubleshoot](./exercises/08_Operations/ex40.md) |

</details>

<details>
<summary><strong>09 / Projects</strong> · 4 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 41 | [Dashboard](./exercises/09_Projects/ex41.md) |
| 42 | [Python report](./exercises/09_Projects/ex42.md) |
| 43 | [Database lab](./exercises/09_Projects/ex43.md) |
| 44 | [Deployment](./exercises/09_Projects/ex44.md) |

</details>

<details>
<summary><strong>10 / Advanced Container Workflows</strong> · 16 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 45 | [Inspect image history](./exercises/10_Advanced_Container_Workflows/ex45.md) |
| 46 | [Image tags](./exercises/10_Advanced_Container_Workflows/ex46.md) |
| 47 | [Digest inspection](./exercises/10_Advanced_Container_Workflows/ex47.md) |
| 48 | [Build cache](./exercises/10_Advanced_Container_Workflows/ex48.md) |
| 49 | [Build context](./exercises/10_Advanced_Container_Workflows/ex49.md) |
| 50 | [Multi-stage assets](./exercises/10_Advanced_Container_Workflows/ex50.md) |
| 51 | [Entrypoint arguments](./exercises/10_Advanced_Container_Workflows/ex51.md) |
| 52 | [Environment precedence](./exercises/10_Advanced_Container_Workflows/ex52.md) |
| 53 | [Stop behavior](./exercises/10_Advanced_Container_Workflows/ex53.md) |
| 54 | [Init process](./exercises/10_Advanced_Container_Workflows/ex54.md) |
| 55 | [Restart policy](./exercises/10_Advanced_Container_Workflows/ex55.md) |
| 56 | [Named volumes](./exercises/10_Advanced_Container_Workflows/ex56.md) |
| 57 | [Read-only app](./exercises/10_Advanced_Container_Workflows/ex57.md) |
| 58 | [User IDs](./exercises/10_Advanced_Container_Workflows/ex58.md) |
| 59 | [Platform inspection](./exercises/10_Advanced_Container_Workflows/ex59.md) |
| 60 | [Resource observation](./exercises/10_Advanced_Container_Workflows/ex60.md) |

</details>

<details>
<summary><strong>11 / Compose and Reliability</strong> · 15 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 61 | [Compose validation](./exercises/11_Compose_and_Reliability/ex61.md) |
| 62 | [Profiles](./exercises/11_Compose_and_Reliability/ex62.md) |
| 63 | [Environment file](./exercises/11_Compose_and_Reliability/ex63.md) |
| 64 | [Dependency health](./exercises/11_Compose_and_Reliability/ex64.md) |
| 65 | [One-off task](./exercises/11_Compose_and_Reliability/ex65.md) |
| 66 | [Service scaling](./exercises/11_Compose_and_Reliability/ex66.md) |
| 67 | [Service logs](./exercises/11_Compose_and_Reliability/ex67.md) |
| 68 | [Recreation](./exercises/11_Compose_and_Reliability/ex68.md) |
| 69 | [Volume persistence](./exercises/11_Compose_and_Reliability/ex69.md) |
| 70 | [Backup fixture](./exercises/11_Compose_and_Reliability/ex70.md) |
| 71 | [Restore fixture](./exercises/11_Compose_and_Reliability/ex71.md) |
| 72 | [Network isolation](./exercises/11_Compose_and_Reliability/ex72.md) |
| 73 | [Configuration checks](./exercises/11_Compose_and_Reliability/ex73.md) |
| 74 | [Health failure](./exercises/11_Compose_and_Reliability/ex74.md) |
| 75 | [Test checklist](./exercises/11_Compose_and_Reliability/ex75.md) |

</details>

<details>
<summary><strong>12 / Resources and Deployment Labs</strong> · 15 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 76 | [Static asset](./exercises/12_Resources_and_Deployment_Labs/ex76.md) |
| 77 | [Config mount](./exercises/12_Resources_and_Deployment_Labs/ex77.md) |
| 78 | [CSV report](./exercises/12_Resources_and_Deployment_Labs/ex78.md) |
| 79 | [Alarm report](./exercises/12_Resources_and_Deployment_Labs/ex79.md) |
| 80 | [Invalid data](./exercises/12_Resources_and_Deployment_Labs/ex80.md) |
| 81 | [App dependencies](./exercises/12_Resources_and_Deployment_Labs/ex81.md) |
| 82 | [App arguments](./exercises/12_Resources_and_Deployment_Labs/ex82.md) |
| 83 | [Image optimization](./exercises/12_Resources_and_Deployment_Labs/ex83.md) |
| 84 | [Non-root app](./exercises/12_Resources_and_Deployment_Labs/ex84.md) |
| 85 | [Compose report](./exercises/12_Resources_and_Deployment_Labs/ex85.md) |
| 86 | [Database fixture](./exercises/12_Resources_and_Deployment_Labs/ex86.md) |
| 87 | [Database persistence](./exercises/12_Resources_and_Deployment_Labs/ex87.md) |
| 88 | [Local web health](./exercises/12_Resources_and_Deployment_Labs/ex88.md) |
| 89 | [Export output](./exercises/12_Resources_and_Deployment_Labs/ex89.md) |
| 90 | [Deployment runbook](./exercises/12_Resources_and_Deployment_Labs/ex90.md) |

</details>

<details>
<summary><strong>13 / Full Projects</strong> · 10 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 91 | [Static monitoring dashboard](./exercises/13_Full_Projects/ex91.md) |
| 92 | [Production report image](./exercises/13_Full_Projects/ex92.md) |
| 93 | [Alarm analytics service](./exercises/13_Full_Projects/ex93.md) |
| 94 | [Database lab](./exercises/13_Full_Projects/ex94.md) |
| 95 | [Two-service stack](./exercises/13_Full_Projects/ex95.md) |
| 96 | [Backup and restore lab](./exercises/13_Full_Projects/ex96.md) |
| 97 | [Secure runtime lab](./exercises/13_Full_Projects/ex97.md) |
| 98 | [Build optimization project](./exercises/13_Full_Projects/ex98.md) |
| 99 | [Operational troubleshooting](./exercises/13_Full_Projects/ex99.md) |
| 100 | [Engineering deployment suite](./exercises/13_Full_Projects/ex100.md) |

</details>

## 07 / Developer Learning Series

Independent software development courses in my learning portfolio. Volume numbers follow the published workbooks.

| Vol. | Course | Environment |
| :---: | :--- | :--- |
| 01 | [Python](https://github.com/brunobraga66/python-learning-course) | Python 3 |
| 02 | [C#](https://github.com/brunobraga66/csharp-learning-course) | .NET 10 |
| 06 | [SQL](https://github.com/brunobraga66/sql-learning-course) | PostgreSQL 15+ |
| 08 | [Algorithms & Data Structures](https://github.com/brunobraga66/algorithms-and-data-structures-learning-course) | Python 3 |
| 09 | [Structured Text](https://github.com/brunobraga66/structured-text-learning-course) | IEC 61131-3 |
| 10 | [Linux & Bash](https://github.com/brunobraga66/linux-bash-learning-course) | Bash / Linux |
| 11 | **Docker** · Current course | Docker / Compose |
| 12 | [Git & GitHub](https://github.com/brunobraga66/git-learning-course) | Git |

---

<div align="center">

**Learn. Build. Test. Improve.**

Personal learning portfolio · [@brunobraga66](https://github.com/brunobraga66)

</div>
