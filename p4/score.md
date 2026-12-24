# Part A1, scored by a1/score.py, for commit 5422f5aea67beedd2eed2ed57b125a731a16e5bf

P0: 60 projects, 56 complete, 3 incomplete, 1 without a result, 0 lost by the runner: pass

Not complete: duckdb (incomplete), google-cloud-aiplatform (incomplete), hypothesis (incomplete), psycopg-pool (no result)

Modules that the command could not import: 2060

Source files that ast could not read: 0

Classes whose bases are unknown: 1

## All classes (1519)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 360 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 360 (0.0%) | pass |
|  | alarms of the command the pool could answer | 360 of 361 (99.7%) |  |
|  | alarms of the check the pool could answer | 360 of 361 (99.7%) |  |
| P2 | missed real faults | 29 of 389 (7.5%) | FAIL |
| P3 | crashes with a fix offered | 306 of 319 (95.9%) | pass |
| P3 | offered fixes that work | 307 of 307 (100.0%) | pass |
| P4 | classes not checked | 52 of 1519 (3.4%) | pass |
| P6 | classes with something they carry | 42 of 1519 (2.8%) | pass |
|  | only `unsure`, not shown by the command | 63 of 1519 (4.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 73 |
| changed | replaced | 9 |
| crash | breaks | 319 |
| depends | equal | 40 |
| not checked | not built | 20 |
| not listed | breaks | 20 |
| not listed | changed | 1 |
| not listed | equal | 10 |
| not listed | no answer | 1 |
| ok | equal | 982 |
| ok | no answer | 2 |
| replaced | replaced | 1 |
| unsendable | no answer | 1 |
| unsendable | replaced | 40 |

## Without the related ones (1451)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 308 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 308 (0.0%) | pass |
|  | alarms of the command the pool could answer | 308 of 309 (99.7%) |  |
|  | alarms of the check the pool could answer | 308 of 309 (99.7%) |  |
| P2 | missed real faults | 29 of 337 (8.6%) | FAIL |
| P3 | crashes with a fix offered | 254 of 267 (95.1%) | pass |
| P3 | offered fixes that work | 255 of 255 (100.0%) | pass |
| P4 | classes not checked | 50 of 1451 (3.4%) | pass |
| P6 | classes with something they carry | 42 of 1451 (2.9%) | pass |
|  | only `unsure`, not shown by the command | 61 of 1451 (4.2%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 70 |
| changed | replaced | 9 |
| crash | breaks | 267 |
| depends | equal | 40 |
| not checked | not built | 18 |
| not listed | breaks | 20 |
| not listed | changed | 1 |
| not listed | equal | 10 |
| not listed | no answer | 1 |
| ok | equal | 971 |
| ok | no answer | 2 |
| replaced | replaced | 1 |
| unsendable | no answer | 1 |
| unsendable | replaced | 40 |

## Related: a base class from one of the 51 packages (68)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 52 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 52 (0.0%) | pass |
|  | alarms of the command the pool could answer | 52 of 52 (100.0%) |  |
|  | alarms of the check the pool could answer | 52 of 52 (100.0%) |  |
| P2 | missed real faults | 0 of 52 (0.0%) | pass |
| P3 | crashes with a fix offered | 52 of 52 (100.0%) | pass |
| P3 | offered fixes that work | 52 of 52 (100.0%) | pass |
| P4 | classes not checked | 2 of 68 (2.9%) | pass |
| P6 | classes with something they carry | 0 of 68 (0.0%) | pass |
|  | only `unsure`, not shown by the command | 2 of 68 (2.9%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 3 |
| crash | breaks | 52 |
| not checked | not built | 2 |
| ok | equal | 11 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 152 |
| made inside a function | 5 |
| missed | 32 |
| module not imported | 150 |
| not a real exception | 1 |
| skipped by name | 92 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 18 |
| of these, with a warning | 18 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 47 of 407 (11.5%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 3 of 360 (0.8%) | FAIL |
| P1b | false alarms of the check alone | 3 of 360 (0.8%) | pass |
|  | alarms of the command the pool could answer | 360 of 361 (99.7%) |  |
|  | alarms of the check the pool could answer | 360 of 361 (99.7%) |  |
| P2 | missed real faults | 29 of 386 (7.5%) | FAIL |
| P3 | crashes with a fix offered | 306 of 319 (95.9%) | pass |
| P3 | offered fixes that work | 307 of 307 (100.0%) | pass |
| P4 | classes not checked | 52 of 1519 (3.4%) | pass |
| P6 | classes with something they carry | 42 of 1519 (2.8%) | pass |
|  | only `unsure`, not shown by the command | 63 of 1519 (4.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
