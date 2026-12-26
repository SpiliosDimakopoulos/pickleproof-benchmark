# Part A1, scored by a1/score.py, for commit 83214b7f2ded723f2932c9feaae8340c2081aeb1

P0: 60 projects, 58 complete, 1 incomplete, 1 without a result, 0 lost by the runner: pass

Not complete: comfy-kitchen (no result), ibm-db (incomplete)

Modules that the command could not import: 396

Source files that ast could not read: 0

Classes whose bases are unknown: 0

## All classes (1017)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 180 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 180 (0.0%) | pass |
|  | alarms of the command the pool could answer | 180 of 180 (100.0%) |  |
|  | alarms of the check the pool could answer | 180 of 180 (100.0%) |  |
| P2 | missed real faults | 0 of 180 (0.0%) | pass |
| P3 | crashes with a fix offered | 164 of 178 (92.1%) | pass |
| P3 | offered fixes that work | 165 of 165 (100.0%) | pass |
| P4 | classes not checked | 5 of 1017 (0.5%) | pass |
| P6 | classes with something they carry | 25 of 1017 (2.5%) | pass |
|  | only `unsure`, not shown by the command | 114 of 1017 (11.2%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 53 |
| crash | breaks | 178 |
| depends | equal | 21 |
| not checked | not built | 5 |
| ok | equal | 757 |
| ok | no answer | 1 |
| replaced | replaced | 1 |
| unsendable | replaced | 1 |

## Without the related ones (976)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 157 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 157 (0.0%) | pass |
|  | alarms of the command the pool could answer | 157 of 157 (100.0%) |  |
|  | alarms of the check the pool could answer | 157 of 157 (100.0%) |  |
| P2 | missed real faults | 0 of 157 (0.0%) | pass |
| P3 | crashes with a fix offered | 142 of 156 (91.0%) | pass |
| P3 | offered fixes that work | 142 of 142 (100.0%) | pass |
| P4 | classes not checked | 5 of 976 (0.5%) | pass |
| P6 | classes with something they carry | 25 of 976 (2.6%) | pass |
|  | only `unsure`, not shown by the command | 99 of 976 (10.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 42 |
| crash | breaks | 156 |
| depends | equal | 21 |
| not checked | not built | 5 |
| ok | equal | 750 |
| ok | no answer | 1 |
| unsendable | replaced | 1 |

## Related: a base class from one of the 51 packages (41)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 23 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 23 (0.0%) | pass |
|  | alarms of the command the pool could answer | 23 of 23 (100.0%) |  |
|  | alarms of the check the pool could answer | 23 of 23 (100.0%) |  |
| P2 | missed real faults | 0 of 23 (0.0%) | pass |
| P3 | crashes with a fix offered | 22 of 22 (100.0%) | pass |
| P3 | offered fixes that work | 23 of 23 (100.0%) | pass |
| P4 | classes not checked | 0 of 41 (0.0%) | pass |
| P6 | classes with something they carry | 0 of 41 (0.0%) | pass |
|  | only `unsure`, not shown by the command | 15 of 41 (36.6%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 11 |
| crash | breaks | 22 |
| ok | equal | 7 |
| replaced | replaced | 1 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 29 |
| made inside a function | 1 |
| module not imported | 23 |
| not a real exception | 10 |
| skipped by name | 17 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 35 |
| of these, with a warning | 35 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 35 of 215 (16.3%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 19 of 180 (10.6%) | FAIL |
| P1b | false alarms of the check alone | 19 of 180 (10.6%) | FAIL |
|  | alarms of the command the pool could answer | 180 of 180 (100.0%) |  |
|  | alarms of the check the pool could answer | 180 of 180 (100.0%) |  |
| P2 | missed real faults | 0 of 161 (0.0%) | pass |
| P3 | crashes with a fix offered | 164 of 178 (92.1%) | pass |
| P3 | offered fixes that work | 165 of 165 (100.0%) | pass |
| P4 | classes not checked | 5 of 1017 (0.5%) | pass |
| P6 | classes with something they carry | 25 of 1017 (2.5%) | pass |
|  | only `unsure`, not shown by the command | 114 of 1017 (11.2%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
