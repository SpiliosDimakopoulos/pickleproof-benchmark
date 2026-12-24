# Part A1, scored by a1/score.py

P0: 60 projects, 60 complete, 0 incomplete, 0 without a result, 0 lost by the runner: pass

Not complete: none

Modules that the command could not import: 149

Source files that ast could not read: 0

Classes whose bases are unknown: 3

## All classes (1390)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 175 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 175 (0.0%) | pass |
|  | alarms of the command the pool could answer | 175 of 177 (98.9%) |  |
|  | alarms of the check the pool could answer | 175 of 177 (98.9%) |  |
| P2 | missed real faults | 0 of 175 (0.0%) | pass |
| P3 | crashes with a fix offered | 130 of 135 (96.3%) | pass |
| P3 | offered fixes that work | 132 of 132 (100.0%) | pass |
| P4 | classes not checked | 31 of 1390 (2.2%) | pass |

| tool | pool | classes |
|---|---|---|
| changed | changed | 107 |
| crash | breaks | 135 |
| not checked | not built | 26 |
| not listed | equal | 5 |
| ok | equal | 1073 |
| ok | no answer | 2 |
| unsendable | no answer | 2 |
| unsendable | replaced | 40 |

## Without the related ones (1386)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 173 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 173 (0.0%) | pass |
|  | alarms of the command the pool could answer | 173 of 175 (98.9%) |  |
|  | alarms of the check the pool could answer | 173 of 175 (98.9%) |  |
| P2 | missed real faults | 0 of 173 (0.0%) | pass |
| P3 | crashes with a fix offered | 130 of 135 (96.3%) | pass |
| P3 | offered fixes that work | 130 of 130 (100.0%) | pass |
| P4 | classes not checked | 31 of 1386 (2.2%) | pass |

| tool | pool | classes |
|---|---|---|
| changed | changed | 107 |
| crash | breaks | 135 |
| not checked | not built | 26 |
| not listed | equal | 5 |
| ok | equal | 1071 |
| ok | no answer | 2 |
| unsendable | no answer | 2 |
| unsendable | replaced | 38 |

## Related: a base class from one of the 51 packages (4)

| mark | what | number | result |
|---|---|---|---|
| P1a | false alarms of the command | 0 of 2 (0.0%) | pass |
| P1b | false alarms of the check alone | 0 of 2 (0.0%) | pass |
|  | alarms of the command the pool could answer | 2 of 2 (100.0%) |  |
|  | alarms of the check the pool could answer | 2 of 2 (100.0%) |  |
| P2 | missed real faults | 0 of 2 (0.0%) | pass |
| P3 | crashes with a fix offered | 0 of 0 | FAIL |
| P3 | offered fixes that work | 2 of 2 (100.0%) | pass |
| P4 | classes not checked | 0 of 4 (0.0%) | pass |

| tool | pool | classes |
|---|---|---|
| ok | equal | 2 |
| unsendable | replaced | 2 |

## Classes that ast counts and the tool does not list

| reason | classes |
|---|---|
| listed under another name or of another package | 99 |
| made inside a function | 0 |
| missed | 5 |
| module not imported | 19 |
| not there at run time | 1 |
| skipped by name | 218 |
