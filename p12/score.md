# Part A1, scored by a1/score.py, for commit 40f920d2e6340b74f2fea92674fdc7480b4dffdd

P0: 60 projects, 55 complete, 2 incomplete, 3 without a result, 0 lost by the runner: pass

Not complete: flax (incomplete), redis-py-cluster (no result), langgraph-api (incomplete), arsenic (no result), qtpy (no result)

Modules that the command could not import: 642

Source files that ast could not read: 0

Classes whose bases are unknown: 1

## All classes (1195)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 183 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 183 (0.0%) | pass |
|  | alarms of the command the pool could answer | 183 of 183 (100.0%) |  |
|  | alarms of the check the pool could answer | 183 of 183 (100.0%) |  |
| P2 | missed real faults | 0 of 183 (0.0%) | pass |
| P3 | crashes with a fix offered | 141 of 144 (97.9%) | pass |
| P3 | offered fixes that work | 179 of 179 (100.0%) | pass |
| P4 | classes not checked | 229 of 1195 (19.2%) | FAIL |
| P6 | classes with something they carry | 22 of 1195 (1.8%) | pass |
|  | only `unsure`, not shown by the command | 80 of 1195 (6.7%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 29 |
| crash | breaks | 144 |
| depends | equal | 19 |
| not checked | not built | 229 |
| ok | equal | 735 |
| replaced | replaced | 38 |
| unsendable | replaced | 1 |

## Without the related ones (1151)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 180 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 180 (0.0%) | pass |
|  | alarms of the command the pool could answer | 180 of 180 (100.0%) |  |
|  | alarms of the check the pool could answer | 180 of 180 (100.0%) |  |
| P2 | missed real faults | 0 of 180 (0.0%) | pass |
| P3 | crashes with a fix offered | 138 of 141 (97.9%) | pass |
| P3 | offered fixes that work | 176 of 176 (100.0%) | pass |
| P4 | classes not checked | 229 of 1151 (19.9%) | FAIL |
| P6 | classes with something they carry | 19 of 1151 (1.7%) | pass |
|  | only `unsure`, not shown by the command | 54 of 1151 (4.7%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 29 |
| crash | breaks | 141 |
| depends | equal | 16 |
| not checked | not built | 229 |
| ok | equal | 697 |
| replaced | replaced | 38 |
| unsendable | replaced | 1 |

## Related: a base class from one of the 51 packages (44)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 3 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 3 (0.0%) | pass |
|  | alarms of the command the pool could answer | 3 of 3 (100.0%) |  |
|  | alarms of the check the pool could answer | 3 of 3 (100.0%) |  |
| P2 | missed real faults | 0 of 3 (0.0%) | pass |
| P3 | crashes with a fix offered | 3 of 3 (100.0%) | pass |
| P3 | offered fixes that work | 3 of 3 (100.0%) | pass |
| P4 | classes not checked | 0 of 44 (0.0%) | pass |
| P6 | classes with something they carry | 3 of 44 (6.8%) | pass |
|  | only `unsure`, not shown by the command | 26 of 44 (59.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| crash | breaks | 3 |
| depends | equal | 3 |
| ok | equal | 38 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 15 |
| made inside a function | 2 |
| missed | 5 |
| module not imported | 124 |
| not a real exception | 85 |
| skipped by name | 12 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 19 |
| of these, with a warning | 19 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 19 of 202 (9.4%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 19 of 182 (10.4%) | FAIL |
| P1b | false alarms of the check alone | 19 of 182 (10.4%) | FAIL |
|  | alarms of the command the pool could answer | 182 of 183 (99.5%) |  |
|  | alarms of the check the pool could answer | 182 of 183 (99.5%) |  |
| P2 | missed real faults | 0 of 163 (0.0%) | pass |
| P3 | crashes with a fix offered | 141 of 144 (97.9%) | pass |
| P3 | offered fixes that work | 178 of 179 (99.4%) | pass |
| P4 | classes not checked | 229 of 1195 (19.2%) | FAIL |
| P6 | classes with something they carry | 22 of 1195 (1.8%) | pass |
|  | only `unsure`, not shown by the command | 80 of 1195 (6.7%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
