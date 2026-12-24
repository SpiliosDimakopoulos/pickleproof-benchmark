# Part A1, scored by a1/score.py, for commit 2b71f8f069355208dc46875da99a9463d1d1b06d

P0: 60 projects, 60 complete, 0 incomplete, 0 without a result, 0 lost by the runner: pass

Not complete: none

Modules that the command could not import: 242

Source files that ast could not read: 0

Classes whose bases are unknown: 0

## All classes (862)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 72 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 72 (0.0%) | pass |
|  | alarms of the command the pool could answer | 72 of 72 (100.0%) |  |
|  | alarms of the check the pool could answer | 72 of 72 (100.0%) |  |
| P2 | missed real faults | 4 of 76 (5.3%) | FAIL |
| P3 | crashes with a fix offered | 59 of 59 (100.0%) | pass |
| P3 | offered fixes that work | 59 of 59 (100.0%) | pass |
| P4 | classes not checked | 9 of 862 (1.0%) | pass |
| P6 | classes with something they carry | 41 of 862 (4.8%) | pass |
|  | only `unsure`, not shown by the command | 145 of 862 (16.8%) |  |
|  | `ok` and `unsure`, and a real fault | 2 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 126 |
| changed | replaced | 2 |
| crash | breaks | 59 |
| depends | equal | 40 |
| not checked | not built | 9 |
| ok | breaks | 2 |
| ok | equal | 611 |
| unsendable | replaced | 13 |

## Without the related ones (860)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 71 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 71 (0.0%) | pass |
|  | alarms of the command the pool could answer | 71 of 71 (100.0%) |  |
|  | alarms of the check the pool could answer | 71 of 71 (100.0%) |  |
| P2 | missed real faults | 4 of 75 (5.3%) | FAIL |
| P3 | crashes with a fix offered | 58 of 58 (100.0%) | pass |
| P3 | offered fixes that work | 58 of 58 (100.0%) | pass |
| P4 | classes not checked | 9 of 860 (1.0%) | pass |
| P6 | classes with something they carry | 40 of 860 (4.7%) | pass |
|  | only `unsure`, not shown by the command | 145 of 860 (16.9%) |  |
|  | `ok` and `unsure`, and a real fault | 2 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 126 |
| changed | replaced | 2 |
| crash | breaks | 58 |
| depends | equal | 39 |
| not checked | not built | 9 |
| ok | breaks | 2 |
| ok | equal | 611 |
| unsendable | replaced | 13 |

## Related: a base class from one of the 51 packages (2)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 1 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 1 (0.0%) | pass |
|  | alarms of the command the pool could answer | 1 of 1 (100.0%) |  |
|  | alarms of the check the pool could answer | 1 of 1 (100.0%) |  |
| P2 | missed real faults | 0 of 1 (0.0%) | pass |
| P3 | crashes with a fix offered | 1 of 1 (100.0%) | pass |
| P3 | offered fixes that work | 1 of 1 (100.0%) | pass |
| P4 | classes not checked | 0 of 2 (0.0%) | pass |
| P6 | classes with something they carry | 1 of 2 (50.0%) | FAIL |
|  | only `unsure`, not shown by the command | 0 of 2 (0.0%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| crash | breaks | 1 |
| depends | equal | 1 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 18 |
| made inside a function | 3 |
| module not imported | 15 |
| not a real exception | 5 |
| not there at run time | 2 |
| skipped by name | 27 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 78 |
| of these, with a warning | 78 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 82 of 154 (53.2%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 72 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 72 (0.0%) | pass |
|  | alarms of the command the pool could answer | 72 of 72 (100.0%) |  |
|  | alarms of the check the pool could answer | 72 of 72 (100.0%) |  |
| P2 | missed real faults | 4 of 76 (5.3%) | FAIL |
| P3 | crashes with a fix offered | 59 of 59 (100.0%) | pass |
| P3 | offered fixes that work | 59 of 59 (100.0%) | pass |
| P4 | classes not checked | 9 of 862 (1.0%) | pass |
| P6 | classes with something they carry | 41 of 862 (4.8%) | pass |
|  | only `unsure`, not shown by the command | 145 of 862 (16.8%) |  |
|  | `ok` and `unsure`, and a real fault | 2 |  |
