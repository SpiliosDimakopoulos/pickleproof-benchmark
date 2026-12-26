# Part A1, scored by a1/score.py, for commit 0d54f33df1b5897c2583b7e70d5736e42a1e1862

P0: 60 projects, 56 complete, 0 incomplete, 4 without a result, 0 lost by the runner: pass

Not complete: chispa (no result), dvc-render (no result), aioredis (no result), botframework-connector (no result)

Modules that the command could not import: 438

Source files that ast could not read: 0

Classes whose bases are unknown: 0

## All classes (958)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 105 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 105 (0.0%) | pass |
|  | alarms of the command the pool could answer | 105 of 105 (100.0%) |  |
|  | alarms of the check the pool could answer | 105 of 105 (100.0%) |  |
| P2 | missed real faults | 0 of 105 (0.0%) | pass |
| P3 | crashes with a fix offered | 102 of 105 (97.1%) | pass |
| P3 | offered fixes that work | 102 of 102 (100.0%) | pass |
| P4 | classes not checked | 8 of 958 (0.8%) | pass |
| P6 | classes with something they carry | 55 of 958 (5.7%) | pass |
|  | only `unsure`, not shown by the command | 156 of 958 (16.3%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 99 |
| crash | breaks | 105 |
| depends | equal | 49 |
| not checked | not built | 8 |
| ok | equal | 697 |

## Without the related ones (949)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 101 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 101 (0.0%) | pass |
|  | alarms of the command the pool could answer | 101 of 101 (100.0%) |  |
|  | alarms of the check the pool could answer | 101 of 101 (100.0%) |  |
| P2 | missed real faults | 0 of 101 (0.0%) | pass |
| P3 | crashes with a fix offered | 98 of 101 (97.0%) | pass |
| P3 | offered fixes that work | 98 of 98 (100.0%) | pass |
| P4 | classes not checked | 7 of 949 (0.7%) | pass |
| P6 | classes with something they carry | 53 of 949 (5.6%) | pass |
|  | only `unsure`, not shown by the command | 155 of 949 (16.3%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 99 |
| crash | breaks | 101 |
| depends | equal | 47 |
| not checked | not built | 7 |
| ok | equal | 695 |

## Related: a base class from one of the 51 packages (9)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 4 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 4 (0.0%) | pass |
|  | alarms of the command the pool could answer | 4 of 4 (100.0%) |  |
|  | alarms of the check the pool could answer | 4 of 4 (100.0%) |  |
| P2 | missed real faults | 0 of 4 (0.0%) | pass |
| P3 | crashes with a fix offered | 4 of 4 (100.0%) | pass |
| P3 | offered fixes that work | 4 of 4 (100.0%) | pass |
| P4 | classes not checked | 1 of 9 (11.1%) | FAIL |
| P6 | classes with something they carry | 2 of 9 (22.2%) | FAIL |
|  | only `unsure`, not shown by the command | 1 of 9 (11.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| crash | breaks | 4 |
| depends | equal | 2 |
| not checked | not built | 1 |
| ok | equal | 2 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 25 |
| made inside a function | 0 |
| missed | 2 |
| module not imported | 47 |
| not a real exception | 5 |
| skipped by name | 22 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 23 |
| of these, with a warning | 23 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 23 of 128 (18.0%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 3 of 105 (2.9%) | FAIL |
| P1b | false alarms of the check alone | 3 of 105 (2.9%) | FAIL |
|  | alarms of the command the pool could answer | 105 of 105 (100.0%) |  |
|  | alarms of the check the pool could answer | 105 of 105 (100.0%) |  |
| P2 | missed real faults | 0 of 102 (0.0%) | pass |
| P3 | crashes with a fix offered | 102 of 105 (97.1%) | pass |
| P3 | offered fixes that work | 102 of 102 (100.0%) | pass |
| P4 | classes not checked | 8 of 958 (0.8%) | pass |
| P6 | classes with something they carry | 55 of 958 (5.7%) | pass |
|  | only `unsure`, not shown by the command | 156 of 958 (16.3%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
