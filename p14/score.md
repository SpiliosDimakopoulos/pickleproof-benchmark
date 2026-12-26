# Part A1, scored by a1/score.py, for commit 4f3e5afe91f235b612d3737b0f9e3858706a4e44

P0: 60 projects, 57 complete, 1 incomplete, 2 without a result, 0 lost by the runner: pass

Not complete: fugue (incomplete), skl2onnx (no result), pinecone-plugin-assistant (no result)

Modules that the command could not import: 350

Source files that ast could not read: 5

Classes whose bases are unknown: 0

## All classes (872)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 130 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 130 (0.0%) | pass |
|  | alarms of the command the pool could answer | 130 of 130 (100.0%) |  |
|  | alarms of the check the pool could answer | 130 of 130 (100.0%) |  |
| P2 | missed real faults | 0 of 130 (0.0%) | pass |
| P3 | crashes with a fix offered | 124 of 129 (96.1%) | pass |
| P3 | offered fixes that work | 124 of 124 (100.0%) | pass |
| P4 | classes not checked | 14 of 872 (1.6%) | pass |
| P6 | classes with something they carry | 29 of 872 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 62 of 872 (7.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 25 |
| crash | breaks | 129 |
| depends | equal | 27 |
| not checked | not built | 14 |
| ok | equal | 676 |
| unsendable | replaced | 1 |

## Without the related ones (847)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 120 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 120 (0.0%) | pass |
|  | alarms of the command the pool could answer | 120 of 120 (100.0%) |  |
|  | alarms of the check the pool could answer | 120 of 120 (100.0%) |  |
| P2 | missed real faults | 0 of 120 (0.0%) | pass |
| P3 | crashes with a fix offered | 114 of 119 (95.8%) | pass |
| P3 | offered fixes that work | 114 of 114 (100.0%) | pass |
| P4 | classes not checked | 13 of 847 (1.5%) | pass |
| P6 | classes with something they carry | 28 of 847 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 61 of 847 (7.2%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 24 |
| crash | breaks | 119 |
| depends | equal | 26 |
| not checked | not built | 13 |
| ok | equal | 664 |
| unsendable | replaced | 1 |

## Related: a base class from one of the 51 packages (25)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 10 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 10 (0.0%) | pass |
|  | alarms of the command the pool could answer | 10 of 10 (100.0%) |  |
|  | alarms of the check the pool could answer | 10 of 10 (100.0%) |  |
| P2 | missed real faults | 0 of 10 (0.0%) | pass |
| P3 | crashes with a fix offered | 10 of 10 (100.0%) | pass |
| P3 | offered fixes that work | 10 of 10 (100.0%) | pass |
| P4 | classes not checked | 1 of 25 (4.0%) | pass |
| P6 | classes with something they carry | 1 of 25 (4.0%) | pass |
|  | only `unsure`, not shown by the command | 1 of 25 (4.0%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 1 |
| crash | breaks | 10 |
| depends | equal | 1 |
| not checked | not built | 1 |
| ok | equal | 12 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 31 |
| made inside a function | 1 |
| missed | 5 |
| module not imported | 46 |
| not a real exception | 7 |
| skipped by name | 1 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 14 |
| of these, with a warning | 14 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 14 of 144 (9.7%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 2 of 130 (1.5%) | FAIL |
| P1b | false alarms of the check alone | 2 of 130 (1.5%) | FAIL |
|  | alarms of the command the pool could answer | 130 of 130 (100.0%) |  |
|  | alarms of the check the pool could answer | 130 of 130 (100.0%) |  |
| P2 | missed real faults | 0 of 128 (0.0%) | pass |
| P3 | crashes with a fix offered | 124 of 129 (96.1%) | pass |
| P3 | offered fixes that work | 124 of 124 (100.0%) | pass |
| P4 | classes not checked | 14 of 872 (1.6%) | pass |
| P6 | classes with something they carry | 29 of 872 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 62 of 872 (7.1%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
