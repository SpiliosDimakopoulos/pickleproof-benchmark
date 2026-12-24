# Part A1, scored by a1/score.py, for commit e61402c0f04d14e66f5561bd0476e0c08411411e

P0: 60 projects, 59 complete, 0 incomplete, 1 without a result, 0 lost by the runner: pass

Not complete: django (no result)

Modules that the command could not import: 838

Source files that ast could not read: 1

Classes whose bases are unknown: 2

## All classes (2435)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 610 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 610 (0.0%) | pass |
|  | alarms of the command the pool could answer | 610 of 621 (98.2%) |  |
|  | alarms of the check the pool could answer | 610 of 621 (98.2%) |  |
| P2 | missed real faults | 15 of 625 (2.4%) | FAIL |
| P3 | crashes with a fix offered | 614 of 620 (99.0%) | pass |
| P3 | offered fixes that work | 604 of 615 (98.2%) | pass |
| P4 | classes not checked | 89 of 2435 (3.7%) | pass |
| P6 | classes with something they carry | 43 of 2435 (1.8%) | pass |
|  | only `unsure`, not shown by the command | 205 of 2435 (8.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 294 |
| crash | breaks | 609 |
| crash | not built | 11 |
| depends | equal | 31 |
| not checked | breaks | 15 |
| not checked | changed | 2 |
| not checked | equal | 11 |
| not checked | no answer | 34 |
| not checked | not built | 27 |
| ok | equal | 1399 |
| ok | no answer | 1 |
| replaced | replaced | 1 |

## Without the related ones (1995)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 324 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 324 (0.0%) | pass |
|  | alarms of the command the pool could answer | 324 of 324 (100.0%) |  |
|  | alarms of the check the pool could answer | 324 of 324 (100.0%) |  |
| P2 | missed real faults | 1 of 325 (0.3%) | pass |
| P3 | crashes with a fix offered | 317 of 323 (98.1%) | pass |
| P3 | offered fixes that work | 318 of 318 (100.0%) | pass |
| P4 | classes not checked | 35 of 1995 (1.8%) | pass |
| P6 | classes with something they carry | 42 of 1995 (2.1%) | pass |
|  | only `unsure`, not shown by the command | 122 of 1995 (6.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 294 |
| crash | breaks | 323 |
| depends | equal | 30 |
| not checked | breaks | 1 |
| not checked | changed | 2 |
| not checked | equal | 4 |
| not checked | no answer | 4 |
| not checked | not built | 24 |
| ok | equal | 1311 |
| ok | no answer | 1 |
| replaced | replaced | 1 |

## Related: a base class from one of the 51 packages (440)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 286 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 286 (0.0%) | pass |
|  | alarms of the command the pool could answer | 286 of 297 (96.3%) |  |
|  | alarms of the check the pool could answer | 286 of 297 (96.3%) |  |
| P2 | missed real faults | 14 of 300 (4.7%) | FAIL |
| P3 | crashes with a fix offered | 297 of 297 (100.0%) | pass |
| P3 | offered fixes that work | 286 of 297 (96.3%) | pass |
| P4 | classes not checked | 54 of 440 (12.3%) | FAIL |
| P6 | classes with something they carry | 1 of 440 (0.2%) | pass |
|  | only `unsure`, not shown by the command | 83 of 440 (18.9%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| crash | breaks | 286 |
| crash | not built | 11 |
| depends | equal | 1 |
| not checked | breaks | 14 |
| not checked | equal | 7 |
| not checked | no answer | 30 |
| not checked | not built | 3 |
| ok | equal | 88 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 12 |
| made inside a function | 2 |
| missed | 107 |
| module not imported | 96 |
| not a real exception | 42 |
| not there at run time | 2 |
| skipped by name | 83 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 41 |
| of these, with a warning | 41 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 21 |
| P2 if every one of them counts as missed, warned or not | 56 of 666 (8.4%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 5 of 610 (0.8%) | FAIL |
| P1b | false alarms of the check alone | 5 of 610 (0.8%) | pass |
|  | alarms of the command the pool could answer | 610 of 621 (98.2%) |  |
|  | alarms of the check the pool could answer | 610 of 621 (98.2%) |  |
| P2 | missed real faults | 15 of 620 (2.4%) | FAIL |
| P3 | crashes with a fix offered | 614 of 620 (99.0%) | pass |
| P3 | offered fixes that work | 604 of 615 (98.2%) | pass |
| P4 | classes not checked | 89 of 2435 (3.7%) | pass |
| P6 | classes with something they carry | 43 of 2435 (1.8%) | pass |
|  | only `unsure`, not shown by the command | 205 of 2435 (8.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
