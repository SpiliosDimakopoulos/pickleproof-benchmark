# Part A1, scored by a1/score.py, for commit fe3b5f689058810b6873aea141f222692a5be264

P0: 60 projects, 57 complete, 0 incomplete, 3 without a result, 0 lost by the runner: pass

Not complete: nose (no result), django-ninja (no result), aws-encryption-sdk (no result)

Modules that the command could not import: 169

Source files that ast could not read: 0

Classes whose bases are unknown: 2

## All classes (1483)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 85 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 85 (0.0%) | pass |
|  | alarms of the command the pool could answer | 85 of 85 (100.0%) |  |
|  | alarms of the check the pool could answer | 85 of 85 (100.0%) |  |
| P2 | missed real faults | 21 of 106 (19.8%) | FAIL |
| P3 | crashes with a fix offered | 77 of 83 (92.8%) | pass |
| P3 | offered fixes that work | 77 of 77 (100.0%) | pass |
| P4 | classes not checked | 9 of 1483 (0.6%) | pass |
| P6 | classes with something they carry | 37 of 1483 (2.5%) | pass |
|  | only `unsure`, not shown by the command | 648 of 1483 (43.7%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 68 |
| crash | breaks | 83 |
| depends | equal | 20 |
| not checked | not built | 9 |
| ok | breaks | 21 |
| ok | equal | 1280 |
| unsendable | replaced | 2 |

## Without the related ones (1470)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 82 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 82 (0.0%) | pass |
|  | alarms of the command the pool could answer | 82 of 82 (100.0%) |  |
|  | alarms of the check the pool could answer | 82 of 82 (100.0%) |  |
| P2 | missed real faults | 21 of 103 (20.4%) | FAIL |
| P3 | crashes with a fix offered | 74 of 80 (92.5%) | pass |
| P3 | offered fixes that work | 74 of 74 (100.0%) | pass |
| P4 | classes not checked | 8 of 1470 (0.5%) | pass |
| P6 | classes with something they carry | 37 of 1470 (2.5%) | pass |
|  | only `unsure`, not shown by the command | 648 of 1470 (44.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 67 |
| crash | breaks | 80 |
| depends | equal | 20 |
| not checked | not built | 8 |
| ok | breaks | 21 |
| ok | equal | 1272 |
| unsendable | replaced | 2 |

## Related: a base class from one of the 51 packages (13)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 3 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 3 (0.0%) | pass |
|  | alarms of the command the pool could answer | 3 of 3 (100.0%) |  |
|  | alarms of the check the pool could answer | 3 of 3 (100.0%) |  |
| P2 | missed real faults | 0 of 3 (0.0%) | pass |
| P3 | crashes with a fix offered | 3 of 3 (100.0%) | pass |
| P3 | offered fixes that work | 3 of 3 (100.0%) | pass |
| P4 | classes not checked | 1 of 13 (7.7%) | FAIL |
| P6 | classes with something they carry | 0 of 13 (0.0%) | pass |
|  | only `unsure`, not shown by the command | 0 of 13 (0.0%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 1 |
| crash | breaks | 3 |
| not checked | not built | 1 |
| ok | equal | 8 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 7 |
| made inside a function | 0 |
| missed | 26 |
| module not imported | 50 |
| skipped by name | 160 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 34 |
| of these, with a warning | 34 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 55 of 140 (39.3%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 5 of 85 (5.9%) | FAIL |
| P1b | false alarms of the check alone | 5 of 85 (5.9%) | FAIL |
|  | alarms of the command the pool could answer | 85 of 85 (100.0%) |  |
|  | alarms of the check the pool could answer | 85 of 85 (100.0%) |  |
| P2 | missed real faults | 21 of 101 (20.8%) | FAIL |
| P3 | crashes with a fix offered | 77 of 83 (92.8%) | pass |
| P3 | offered fixes that work | 77 of 77 (100.0%) | pass |
| P4 | classes not checked | 9 of 1483 (0.6%) | pass |
| P6 | classes with something they carry | 37 of 1483 (2.5%) | pass |
|  | only `unsure`, not shown by the command | 648 of 1483 (43.7%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
