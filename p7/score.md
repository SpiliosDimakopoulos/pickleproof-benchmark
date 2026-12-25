# Part A1, scored by a1/score.py, for commit 0e50c61009c6bc69558ceb6025fcba1e3081e71a

P0: 60 projects, 59 complete, 1 incomplete, 0 without a result, 0 lost by the runner: pass

Not complete: tensorboard (incomplete)

Modules that the command could not import: 249

Source files that ast could not read: 0

Classes whose bases are unknown: 3

## All classes (1290)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 271 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 271 (0.0%) | pass |
|  | alarms of the command the pool could answer | 271 of 273 (99.3%) |  |
|  | alarms of the check the pool could answer | 271 of 273 (99.3%) |  |
| P2 | missed real faults | 1 of 272 (0.4%) | pass |
| P3 | crashes with a fix offered | 219 of 267 (82.0%) | FAIL |
| P3 | offered fixes that work | 223 of 223 (100.0%) | pass |
| P4 | classes not checked | 55 of 1290 (4.3%) | pass |
| P6 | classes with something they carry | 42 of 1290 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 152 of 1290 (11.8%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 114 |
| crash | breaks | 267 |
| depends | equal | 34 |
| not checked | no answer | 3 |
| not checked | not built | 27 |
| not listed | breaks | 1 |
| not listed | changed | 3 |
| not listed | equal | 7 |
| not listed | no answer | 14 |
| ok | equal | 814 |
| replaced | replaced | 4 |
| unsendable | no answer | 2 |

## Without the related ones (1230)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 244 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 244 (0.0%) | pass |
|  | alarms of the command the pool could answer | 244 of 246 (99.2%) |  |
|  | alarms of the check the pool could answer | 244 of 246 (99.2%) |  |
| P2 | missed real faults | 1 of 245 (0.4%) | pass |
| P3 | crashes with a fix offered | 196 of 244 (80.3%) | FAIL |
| P3 | offered fixes that work | 196 of 196 (100.0%) | pass |
| P4 | classes not checked | 54 of 1230 (4.4%) | pass |
| P6 | classes with something they carry | 41 of 1230 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 148 of 1230 (12.0%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 109 |
| crash | breaks | 244 |
| depends | equal | 33 |
| not checked | no answer | 3 |
| not checked | not built | 26 |
| not listed | breaks | 1 |
| not listed | changed | 3 |
| not listed | equal | 7 |
| not listed | no answer | 14 |
| ok | equal | 788 |
| unsendable | no answer | 2 |

## Related: a base class from one of the 51 packages (60)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 27 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 27 (0.0%) | pass |
|  | alarms of the command the pool could answer | 27 of 27 (100.0%) |  |
|  | alarms of the check the pool could answer | 27 of 27 (100.0%) |  |
| P2 | missed real faults | 0 of 27 (0.0%) | pass |
| P3 | crashes with a fix offered | 23 of 23 (100.0%) | pass |
| P3 | offered fixes that work | 27 of 27 (100.0%) | pass |
| P4 | classes not checked | 1 of 60 (1.7%) | pass |
| P6 | classes with something they carry | 1 of 60 (1.7%) | pass |
|  | only `unsure`, not shown by the command | 4 of 60 (6.7%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |

| tool | pool | classes |
|---|---|---|
| changed | changed | 5 |
| crash | breaks | 23 |
| depends | equal | 1 |
| not checked | not built | 1 |
| ok | equal | 26 |
| replaced | replaced | 4 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 45 |
| made inside a function | 3 |
| missed | 25 |
| module not imported | 35 |
| not a real exception | 1 |
| not there at run time | 1 |
| skipped by name | 25 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 23 |
| of these, with a warning | 21 |
| of these, without a word | 2 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 24 of 295 (8.1%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 3 of 270 (1.1%) | FAIL |
| P1b | false alarms of the check alone | 3 of 270 (1.1%) | FAIL |
|  | alarms of the command the pool could answer | 270 of 273 (98.9%) |  |
|  | alarms of the check the pool could answer | 270 of 273 (98.9%) |  |
| P2 | missed real faults | 1 of 268 (0.4%) | pass |
| P3 | crashes with a fix offered | 219 of 267 (82.0%) | FAIL |
| P3 | offered fixes that work | 222 of 223 (99.6%) | pass |
| P4 | classes not checked | 55 of 1290 (4.3%) | pass |
| P6 | classes with something they carry | 42 of 1290 (3.3%) | pass |
|  | only `unsure`, not shown by the command | 152 of 1290 (11.8%) |  |
|  | `ok` and `unsure`, and a real fault | 0 |  |
