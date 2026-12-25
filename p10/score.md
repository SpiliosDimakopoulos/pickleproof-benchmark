# Part A1, scored by a1/score.py, for commit 03d3dba8b4f31d7bcd6cd3bfcdf9bad0a6910da1

P0: 60 projects, 60 complete, 0 incomplete, 0 without a result, 0 lost by the runner: pass

Not complete: none

Modules that the command could not import: 278

Source files that ast could not read: 0

Classes whose bases are unknown: 0

## All classes (1138)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 112 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 112 (0.0%) | pass |
|  | alarms of the command the pool could answer | 112 of 112 (100.0%) |  |
|  | alarms of the check the pool could answer | 112 of 112 (100.0%) |  |
| P2 | missed real faults | 0 of 112 (0.0%) | pass |
| P3 | crashes with a fix offered | 110 of 112 (98.2%) | pass |
| P3 | offered fixes that work | 110 of 110 (100.0%) | pass |
| P4 | classes not checked | 8 of 1138 (0.7%) | pass |
| P6 | classes with something they carry | 51 of 1138 (4.5%) | pass |
|  | only `unsure`, not shown by the command | 130 of 1138 (11.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 71 |
| crash | breaks | 112 |
| depends | equal | 44 |
| not checked | not built | 8 |
| ok | equal | 903 |

## Without the related ones (1104)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 109 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 109 (0.0%) | pass |
|  | alarms of the command the pool could answer | 109 of 109 (100.0%) |  |
|  | alarms of the check the pool could answer | 109 of 109 (100.0%) |  |
| P2 | missed real faults | 0 of 109 (0.0%) | pass |
| P3 | crashes with a fix offered | 107 of 109 (98.2%) | pass |
| P3 | offered fixes that work | 107 of 107 (100.0%) | pass |
| P4 | classes not checked | 8 of 1104 (0.7%) | pass |
| P6 | classes with something they carry | 50 of 1104 (4.5%) | pass |
|  | only `unsure`, not shown by the command | 125 of 1104 (11.3%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 67 |
| crash | breaks | 109 |
| depends | equal | 44 |
| not checked | not built | 8 |
| ok | equal | 876 |

## Related: a base class from one of the 51 packages (34)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 3 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 3 (0.0%) | pass |
|  | alarms of the command the pool could answer | 3 of 3 (100.0%) |  |
|  | alarms of the check the pool could answer | 3 of 3 (100.0%) |  |
| P2 | missed real faults | 0 of 3 (0.0%) | pass |
| P3 | crashes with a fix offered | 3 of 3 (100.0%) | pass |
| P3 | offered fixes that work | 3 of 3 (100.0%) | pass |
| P4 | classes not checked | 0 of 34 (0.0%) | pass |
| P6 | classes with something they carry | 1 of 34 (2.9%) | pass |
|  | only `unsure`, not shown by the command | 5 of 34 (14.7%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 4 |
| crash | breaks | 3 |
| ok | equal | 27 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 16 |
| made inside a function | 6 |
| module not imported | 82 |
| not a real exception | 8 |
| skipped by name | 49 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 127 |
| of these, with a warning | 127 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 127 of 239 (53.1%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 11 of 112 (9.8%) | FAIL |
| P1b | false alarms of the check alone | 11 of 112 (9.8%) | FAIL |
|  | alarms of the command the pool could answer | 112 of 112 (100.0%) |  |
|  | alarms of the check the pool could answer | 112 of 112 (100.0%) |  |
| P2 | missed real faults | 0 of 101 (0.0%) | pass |
| P3 | crashes with a fix offered | 110 of 112 (98.2%) | pass |
| P3 | offered fixes that work | 110 of 110 (100.0%) | pass |
| P4 | classes not checked | 8 of 1138 (0.7%) | pass |
| P6 | classes with something they carry | 51 of 1138 (4.5%) | pass |
|  | only `unsure`, not shown by the command | 130 of 1138 (11.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
