# Part A1, scored by a1/score.py, for commit 2675a084e7f8c42ef2730878b150e7382685e76e

P0: 60 projects, 58 complete, 1 incomplete, 1 without a result, 0 lost by the runner: pass

Not complete: pyreadline3 (incomplete), django-nested-admin (no result)

Modules that the command could not import: 537

Source files that ast could not read: 1

Classes whose bases are unknown: 1

## All classes (1187)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 308 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 308 (0.0%) | pass |
|  | alarms of the command the pool could answer | 308 of 309 (99.7%) |  |
|  | alarms of the check the pool could answer | 308 of 309 (99.7%) |  |
| P2 | missed real faults | 0 of 308 (0.0%) | pass |
| P3 | crashes with a fix offered | 306 of 308 (99.4%) | pass |
| P3 | offered fixes that work | 306 of 306 (100.0%) | pass |
| P4 | classes not checked | 7 of 1187 (0.6%) | pass |
| P6 | classes with something they carry | 22 of 1187 (1.9%) | pass |
|  | only `unsure`, not shown by the command | 200 of 1187 (16.8%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 68 |
| crash | breaks | 308 |
| depends | equal | 20 |
| not checked | not built | 6 |
| not listed | no answer | 1 |
| ok | equal | 783 |
| unsendable | not built | 1 |

## Without the related ones (961)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 233 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 233 (0.0%) | pass |
|  | alarms of the command the pool could answer | 233 of 234 (99.6%) |  |
|  | alarms of the check the pool could answer | 233 of 234 (99.6%) |  |
| P2 | missed real faults | 0 of 233 (0.0%) | pass |
| P3 | crashes with a fix offered | 231 of 233 (99.1%) | pass |
| P3 | offered fixes that work | 231 of 231 (100.0%) | pass |
| P4 | classes not checked | 7 of 961 (0.7%) | pass |
| P6 | classes with something they carry | 21 of 961 (2.2%) | pass |
|  | only `unsure`, not shown by the command | 88 of 961 (9.2%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 52 |
| crash | breaks | 233 |
| depends | equal | 19 |
| not checked | not built | 6 |
| not listed | no answer | 1 |
| ok | equal | 649 |
| unsendable | not built | 1 |

## Related: a base class from one of the 51 packages (226)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 75 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 75 (0.0%) | pass |
|  | alarms of the command the pool could answer | 75 of 75 (100.0%) |  |
|  | alarms of the check the pool could answer | 75 of 75 (100.0%) |  |
| P2 | missed real faults | 0 of 75 (0.0%) | pass |
| P3 | crashes with a fix offered | 75 of 75 (100.0%) | pass |
| P3 | offered fixes that work | 75 of 75 (100.0%) | pass |
| P4 | classes not checked | 0 of 226 (0.0%) | pass |
| P6 | classes with something they carry | 1 of 226 (0.4%) | pass |
|  | only `unsure`, not shown by the command | 112 of 226 (49.6%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 16 |
| crash | breaks | 75 |
| depends | equal | 1 |
| ok | equal | 134 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 51 |
| made inside a function | 0 |
| missed | 1 |
| module not imported | 43 |
| not a real exception | 7 |
| skipped by name | 41 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 42 |
| of these, with a warning | 42 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 42 of 350 (12.0%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 21 of 308 (6.8%) | FAIL |
| P1b | false alarms of the check alone | 21 of 308 (6.8%) | FAIL |
|  | alarms of the command the pool could answer | 308 of 309 (99.7%) |  |
|  | alarms of the check the pool could answer | 308 of 309 (99.7%) |  |
| P2 | missed real faults | 0 of 287 (0.0%) | pass |
| P3 | crashes with a fix offered | 306 of 308 (99.4%) | pass |
| P3 | offered fixes that work | 306 of 306 (100.0%) | pass |
| P4 | classes not checked | 7 of 1187 (0.6%) | pass |
| P6 | classes with something they carry | 22 of 1187 (1.9%) | pass |
|  | only `unsure`, not shown by the command | 200 of 1187 (16.8%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
