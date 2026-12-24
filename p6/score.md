# Part A1, scored by a1/score.py, for commit e289e5ef781e82dcc90d40484c356db81ed88cf5

P0: 60 projects, 59 complete, 1 incomplete, 0 without a result, 0 lost by the runner: pass

Not complete: soundfile (incomplete)

Modules that the command could not import: 487

Source files that ast could not read: 0

Classes whose bases are unknown: 1

## All classes (881)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 108 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 108 (0.0%) | pass |
|  | alarms of the command the pool could answer | 108 of 109 (99.1%) |  |
|  | alarms of the check the pool could answer | 108 of 109 (99.1%) |  |
| P2 | missed real faults | 1 of 109 (0.9%) | pass |
| P3 | crashes with a fix offered | 95 of 107 (88.8%) | FAIL |
| P3 | offered fixes that work | 95 of 96 (99.0%) | pass |
| P4 | classes not checked | 18 of 881 (2.0%) | pass |
| P6 | classes with something they carry | 47 of 881 (5.3%) | pass |
|  | only `unsure`, not shown by the command | 153 of 881 (17.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 27 |
| crash | breaks | 106 |
| crash | not built | 1 |
| depends | equal | 46 |
| not checked | no answer | 1 |
| not checked | not built | 5 |
| not listed | breaks | 1 |
| not listed | equal | 10 |
| not listed | not built | 1 |
| ok | equal | 681 |
| unsendable | replaced | 2 |

## Without the related ones (862)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 108 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 108 (0.0%) | pass |
|  | alarms of the command the pool could answer | 108 of 108 (100.0%) |  |
|  | alarms of the check the pool could answer | 108 of 108 (100.0%) |  |
| P2 | missed real faults | 1 of 109 (0.9%) | pass |
| P3 | crashes with a fix offered | 94 of 106 (88.7%) | FAIL |
| P3 | offered fixes that work | 95 of 95 (100.0%) | pass |
| P4 | classes not checked | 18 of 862 (2.1%) | pass |
| P6 | classes with something they carry | 46 of 862 (5.3%) | pass |
|  | only `unsure`, not shown by the command | 139 of 862 (16.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 20 |
| crash | breaks | 106 |
| depends | equal | 46 |
| not checked | no answer | 1 |
| not checked | not built | 5 |
| not listed | breaks | 1 |
| not listed | equal | 10 |
| not listed | not built | 1 |
| ok | equal | 670 |
| unsendable | replaced | 2 |

## Related: a base class from one of the 51 packages (19)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 0 | FAIL |
| P1b | false alarms of the check alone | 0 of 0 | FAIL |
|  | alarms of the command the pool could answer | 0 of 1 (0.0%) |  |
|  | alarms of the check the pool could answer | 0 of 1 (0.0%) |  |
| P2 | missed real faults | 0 of 0 | FAIL |
| P3 | crashes with a fix offered | 1 of 1 (100.0%) | pass |
| P3 | offered fixes that work | 0 of 1 (0.0%) | FAIL |
| P4 | classes not checked | 0 of 19 (0.0%) | pass |
| P6 | classes with something they carry | 1 of 19 (5.3%) | pass |
|  | only `unsure`, not shown by the command | 14 of 19 (73.7%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 7 |
| crash | not built | 1 |
| ok | equal | 11 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 21 |
| made inside a function | 0 |
| missed | 12 |
| module not imported | 44 |
| not there at run time | 1 |
| skipped by name | 28 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 75 |
| of these, with a warning | 75 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 76 of 184 (41.3%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 31 of 108 (28.7%) | FAIL |
| P1b | false alarms of the check alone | 31 of 108 (28.7%) | FAIL |
|  | alarms of the command the pool could answer | 108 of 109 (99.1%) |  |
|  | alarms of the check the pool could answer | 108 of 109 (99.1%) |  |
| P2 | missed real faults | 1 of 78 (1.3%) | pass |
| P3 | crashes with a fix offered | 95 of 107 (88.8%) | FAIL |
| P3 | offered fixes that work | 95 of 96 (99.0%) | pass |
| P4 | classes not checked | 18 of 881 (2.0%) | pass |
| P6 | classes with something they carry | 47 of 881 (5.3%) | pass |
|  | only `unsure`, not shown by the command | 153 of 881 (17.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
