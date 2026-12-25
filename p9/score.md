# Part A1, scored by a1/score.py, for commit 3104f420f9806828175001a31c94b5b034809332

P0: 60 projects, 57 complete, 0 incomplete, 3 without a result, 0 lost by the runner: pass

Not complete: wasmtime (no result), nvidia-cutlass-dsl-libs-core (no result), boto (no result)

Modules that the command could not import: 850

Source files that ast could not read: 1

Classes whose bases are unknown: 0

## All classes (1595)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 1 of 86 (1.2%) | FAIL |
| P1b | false alarms of the check alone | 1 of 86 (1.2%) | FAIL |
|  | alarms of the command the pool could answer | 86 of 86 (100.0%) |  |
|  | alarms of the check the pool could answer | 86 of 86 (100.0%) |  |
| P2 | missed real faults | 0 of 85 (0.0%) | pass |
| P3 | crashes with a fix offered | 80 of 84 (95.2%) | pass |
| P3 | offered fixes that work | 80 of 80 (100.0%) | pass |
| P4 | classes not checked | 49 of 1595 (3.1%) | pass |
| P6 | classes with something they carry | 53 of 1595 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 652 of 1595 (40.9%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 88 |
| crash | breaks | 83 |
| crash | replaced | 1 |
| depends | equal | 28 |
| not checked | not built | 49 |
| ok | equal | 1344 |
| unsendable | equal | 1 |
| unsendable | replaced | 1 |

## Without the related ones (1589)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 1 of 83 (1.2%) | FAIL |
| P1b | false alarms of the check alone | 1 of 83 (1.2%) | FAIL |
|  | alarms of the command the pool could answer | 83 of 83 (100.0%) |  |
|  | alarms of the check the pool could answer | 83 of 83 (100.0%) |  |
| P2 | missed real faults | 0 of 82 (0.0%) | pass |
| P3 | crashes with a fix offered | 77 of 81 (95.1%) | pass |
| P3 | offered fixes that work | 77 of 77 (100.0%) | pass |
| P4 | classes not checked | 49 of 1589 (3.1%) | pass |
| P6 | classes with something they carry | 53 of 1589 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 652 of 1589 (41.0%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 88 |
| crash | breaks | 80 |
| crash | replaced | 1 |
| depends | equal | 28 |
| not checked | not built | 49 |
| ok | equal | 1341 |
| unsendable | equal | 1 |
| unsendable | replaced | 1 |

## Related: a base class from one of the 51 packages (6)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 3 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 3 (0.0%) | pass |
|  | alarms of the command the pool could answer | 3 of 3 (100.0%) |  |
|  | alarms of the check the pool could answer | 3 of 3 (100.0%) |  |
| P2 | missed real faults | 0 of 3 (0.0%) | pass |
| P3 | crashes with a fix offered | 3 of 3 (100.0%) | pass |
| P3 | offered fixes that work | 3 of 3 (100.0%) | pass |
| P4 | classes not checked | 0 of 6 (0.0%) | pass |
| P6 | classes with something they carry | 0 of 6 (0.0%) | pass |
|  | only `unsure`, not shown by the command | 0 of 6 (0.0%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| crash | breaks | 3 |
| ok | equal | 3 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 45 |
| made inside a function | 2 |
| module not imported | 607 |
| not a real exception | 3 |
| skipped by name | 42 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 19 |
| of these, with a warning | 19 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 19 of 104 (18.3%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 3 of 86 (3.5%) | FAIL |
| P1b | false alarms of the check alone | 3 of 86 (3.5%) | FAIL |
|  | alarms of the command the pool could answer | 86 of 86 (100.0%) |  |
|  | alarms of the check the pool could answer | 86 of 86 (100.0%) |  |
| P2 | missed real faults | 0 of 83 (0.0%) | pass |
| P3 | crashes with a fix offered | 80 of 84 (95.2%) | pass |
| P3 | offered fixes that work | 80 of 80 (100.0%) | pass |
| P4 | classes not checked | 49 of 1595 (3.1%) | pass |
| P6 | classes with something they carry | 53 of 1595 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 652 of 1595 (40.9%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
