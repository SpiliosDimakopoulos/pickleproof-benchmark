# Part A1, scored by a1/score.py, for commit 2b71f8f069355208dc46875da99a9463d1d1b06d

P0: 59 projects, 59 complete, 0 incomplete, 0 without a result, 0 lost by the runner: pass

Not complete: none

Modules that the command could not import: 239

Source files that ast could not read: 0

Classes whose bases are unknown: 0

## All classes (835)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 69 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 69 (0.0%) | pass |
|  | alarms of the command the pool could answer | 69 of 69 (100.0%) |  |
|  | alarms of the check the pool could answer | 69 of 69 (100.0%) |  |
| P2 | missed real faults | 4 of 73 (5.5%) | FAIL |
| P3 | crashes with a fix offered | 56 of 56 (100.0%) | pass |
| P3 | offered fixes that work | 56 of 56 (100.0%) | pass |
| P4 | classes not checked | 8 of 835 (1.0%) | pass |
| P6 | classes with something they carry | 40 of 835 (4.8%) | pass |
|  | only `unsure`, not shown by the command | 143 of 835 (17.1%) |  |
|  | `ok` and `unsure`, and a real fault | 2 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 126 |
| changed | replaced | 2 |
| crash | breaks | 56 |
| depends | equal | 39 |
| not checked | not built | 8 |
| ok | breaks | 2 |
| ok | equal | 589 |
| unsendable | replaced | 13 |

## Without the related ones (833)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 68 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 68 (0.0%) | pass |
|  | alarms of the command the pool could answer | 68 of 68 (100.0%) |  |
|  | alarms of the check the pool could answer | 68 of 68 (100.0%) |  |
| P2 | missed real faults | 4 of 72 (5.6%) | FAIL |
| P3 | crashes with a fix offered | 55 of 55 (100.0%) | pass |
| P3 | offered fixes that work | 55 of 55 (100.0%) | pass |
| P4 | classes not checked | 8 of 833 (1.0%) | pass |
| P6 | classes with something they carry | 39 of 833 (4.7%) | pass |
|  | only `unsure`, not shown by the command | 143 of 833 (17.2%) |  |
|  | `ok` and `unsure`, and a real fault | 2 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 126 |
| changed | replaced | 2 |
| crash | breaks | 55 |
| depends | equal | 38 |
| not checked | not built | 8 |
| ok | breaks | 2 |
| ok | equal | 589 |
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
| module not imported | 14 |
| not a real exception | 5 |
| not there at run time | 2 |
| skipped by name | 23 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 77 |
| of these, with a warning | 77 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 81 of 150 (54.0%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 69 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 69 (0.0%) | pass |
|  | alarms of the command the pool could answer | 69 of 69 (100.0%) |  |
|  | alarms of the check the pool could answer | 69 of 69 (100.0%) |  |
| P2 | missed real faults | 4 of 73 (5.5%) | FAIL |
| P3 | crashes with a fix offered | 56 of 56 (100.0%) | pass |
| P3 | offered fixes that work | 56 of 56 (100.0%) | pass |
| P4 | classes not checked | 8 of 835 (1.0%) | pass |
| P6 | classes with something they carry | 40 of 835 (4.8%) | pass |
|  | only `unsure`, not shown by the command | 143 of 835 (17.1%) |  |
|  | `ok` and `unsure`, and a real fault | 2 |  |
