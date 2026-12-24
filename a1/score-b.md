# Part A1, scored by a1/score.py, for commit dd1ac2ce87b67161ccaaa226d1fcf7b8e40ffbbc

P0: 60 projects, 60 complete, 0 incomplete, 0 without a result, 0 lost by the runner: pass

Not complete: none

Modules that the command could not import: 153

Source files that ast could not read: 0

Classes whose bases are unknown: 3

## All classes (1391)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 180 (0.0%) | pass |
| P1b | false alarms of the check alone | 1 of 181 (0.6%) | pass |
|  | alarms of the command the pool could answer | 180 of 181 (99.4%) |  |
|  | alarms of the check the pool could answer | 181 of 182 (99.5%) |  |
| P2 | missed real faults | 0 of 180 (0.0%) | pass |
| P3 | crashes with a fix offered | 133 of 140 (95.0%) | pass |
| P3 | offered fixes that work | 135 of 135 (100.0%) | pass |
| P4 | classes not checked | 26 of 1391 (1.9%) | pass |

| tool | pool | classes |
|---|---|---|
| changed | changed | 106 |
| changed | no answer | 1 |
| crash | breaks | 140 |
| not checked | equal | 3 |
| not checked | no answer | 2 |
| not checked | not built | 19 |
| not listed | equal | 2 |
| ok | equal | 1076 |
| unsendable | equal | 1 |
| unsendable | no answer | 1 |
| unsendable | replaced | 40 |

## Without the related ones (1387)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 177 (0.0%) | pass |
| P1b | false alarms of the check alone | 1 of 178 (0.6%) | pass |
|  | alarms of the command the pool could answer | 177 of 178 (99.4%) |  |
|  | alarms of the check the pool could answer | 178 of 179 (99.4%) |  |
| P2 | missed real faults | 0 of 177 (0.0%) | pass |
| P3 | crashes with a fix offered | 132 of 139 (95.0%) | pass |
| P3 | offered fixes that work | 132 of 132 (100.0%) | pass |
| P4 | classes not checked | 26 of 1387 (1.9%) | pass |

| tool | pool | classes |
|---|---|---|
| changed | changed | 106 |
| changed | no answer | 1 |
| crash | breaks | 139 |
| not checked | equal | 3 |
| not checked | no answer | 2 |
| not checked | not built | 19 |
| not listed | equal | 2 |
| ok | equal | 1075 |
| unsendable | equal | 1 |
| unsendable | no answer | 1 |
| unsendable | replaced | 38 |

## Related: a base class from one of the 51 packages (4)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 3 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 3 (0.0%) | pass |
|  | alarms of the command the pool could answer | 3 of 3 (100.0%) |  |
|  | alarms of the check the pool could answer | 3 of 3 (100.0%) |  |
| P2 | missed real faults | 0 of 3 (0.0%) | pass |
| P3 | crashes with a fix offered | 1 of 1 (100.0%) | pass |
| P3 | offered fixes that work | 3 of 3 (100.0%) | pass |
| P4 | classes not checked | 0 of 4 (0.0%) | pass |

| tool | pool | classes |
|---|---|---|
| crash | breaks | 1 |
| ok | equal | 1 |
| unsendable | replaced | 2 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 99 |
| made inside a function | 0 |
| missed | 2 |
| module not imported | 19 |
| not there at run time | 1 |
| skipped by name | 218 |

## Broken only by keyword

| what | classes |
|---|---|
| real fault only by keyword | 48 |
| of these, with a warning | 48 |
| of these, without a word | 0 |
| warned, and the pool delivers it | 0 |
| broken by keyword, and the other ways gave no answer or could not be built | 0 |
| P2 if every one of them counts as missed, warned or not | 48 of 228 (21.1%) |

## All classes, the pool only with the two ways of the first run

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 3 of 179 (1.7%) | FAIL |
| P1b | false alarms of the check alone | 4 of 180 (2.2%) | FAIL |
|  | alarms of the command the pool could answer | 179 of 181 (98.9%) |  |
|  | alarms of the check the pool could answer | 180 of 182 (98.9%) |  |
| P2 | missed real faults | 0 of 176 (0.0%) | pass |
| P3 | crashes with a fix offered | 133 of 140 (95.0%) | pass |
| P3 | offered fixes that work | 134 of 135 (99.3%) | pass |
| P4 | classes not checked | 26 of 1391 (1.9%) | pass |
