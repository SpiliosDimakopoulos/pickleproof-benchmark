# Part A1, scored by a1/score.py, for commit 4f3e5afe91f235b612d3737b0f9e3858706a4e44

P0: 60 projects, 59 complete, 0 incomplete, 1 without a result, 0 lost by the runner: pass

Not complete: pynput (no result)

Modules that the command could not import: 237

Source files that ast could not read: 0

Classes whose bases are unknown: 13

## All classes (2041)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 276 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 276 (0.0%) | pass |
|  | alarms of the command the pool could answer | 276 of 279 (98.9%) |  |
|  | alarms of the check the pool could answer | 276 of 279 (98.9%) |  |
| P2 | missed real faults | 0 of 276 (0.0%) | pass |
| P3 | crashes with a fix offered | 261 of 277 (94.2%) | pass |
| P3 | offered fixes that work | 260 of 261 (99.6%) | pass |
| P4 | classes not checked | 47 of 2041 (2.3%) | pass |
| P6 | classes with something they carry | 27 of 2041 (1.3%) | pass |
|  | only `unsure`, not shown by the command | 111 of 2041 (5.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 120 |
| crash | breaks | 276 |
| crash | not built | 1 |
| depends | equal | 25 |
| not checked | no answer | 7 |
| not checked | not built | 39 |
| not listed | equal | 1 |
| ok | equal | 1569 |
| ok | no answer | 1 |
| unsendable | no answer | 2 |

## Without the related ones (2029)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 276 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 276 (0.0%) | pass |
|  | alarms of the command the pool could answer | 276 of 279 (98.9%) |  |
|  | alarms of the check the pool could answer | 276 of 279 (98.9%) |  |
| P2 | missed real faults | 0 of 276 (0.0%) | pass |
| P3 | crashes with a fix offered | 261 of 277 (94.2%) | pass |
| P3 | offered fixes that work | 260 of 261 (99.6%) | pass |
| P4 | classes not checked | 47 of 2029 (2.3%) | pass |
| P6 | classes with something they carry | 27 of 2029 (1.3%) | pass |
|  | only `unsure`, not shown by the command | 110 of 2029 (5.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 120 |
| crash | breaks | 276 |
| crash | not built | 1 |
| depends | equal | 25 |
| not checked | no answer | 7 |
| not checked | not built | 39 |
| not listed | equal | 1 |
| ok | equal | 1557 |
| ok | no answer | 1 |
| unsendable | no answer | 2 |

## Related: a base class from one of the 51 packages (12)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 0 | FAIL |
| P1b | false alarms of the check alone | 0 of 0 | FAIL |
|  | alarms of the command the pool could answer | 0 of 0 |  |
|  | alarms of the check the pool could answer | 0 of 0 |  |
| P2 | missed real faults | 0 of 0 | FAIL |
| P3 | crashes with a fix offered | 0 of 0 | FAIL |
| P3 | offered fixes that work | 0 of 0 | FAIL |
| P4 | classes not checked | 0 of 12 (0.0%) | pass |
| P6 | classes with something they carry | 0 of 12 (0.0%) | pass |
|  | only `unsure`, not shown by the command | 1 of 12 (8.3%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| ok | equal | 12 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 34 |
| made inside a function | 0 |
| missed | 1 |
| module not imported | 86 |
| not there at run time | 2 |
| skipped by name | 5 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 84 |
| of these, with a warning | 84 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 1 |
| P2 if every one of them counts as missed, warned or not | 84 of 360 (23.3%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 1 of 273 (0.4%) | FAIL |
| P1b | false alarms of the check alone | 1 of 273 (0.4%) | pass |
|  | alarms of the command the pool could answer | 273 of 279 (97.8%) |  |
|  | alarms of the check the pool could answer | 273 of 279 (97.8%) |  |
| P2 | missed real faults | 0 of 272 (0.0%) | pass |
| P3 | crashes with a fix offered | 261 of 277 (94.2%) | pass |
| P3 | offered fixes that work | 257 of 261 (98.5%) | pass |
| P4 | classes not checked | 47 of 2041 (2.3%) | pass |
| P6 | classes with something they carry | 27 of 2041 (1.3%) | pass |
|  | only `unsure`, not shown by the command | 111 of 2041 (5.4%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
