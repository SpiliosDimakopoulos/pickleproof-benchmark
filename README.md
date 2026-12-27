# How pickleproof is tested

[pickleproof](https://github.com/SpiliosDimakopoulos/pickleproof) finds Python exceptions that cannot get back from a worker process. This repository checks it on packages it has never seen.

Each round has a protocol, written before the first run: which packages, how they are chosen, what is counted, and the marks it must reach. After a round the tool may be fixed, and the next round takes new packages.

| Round | Packages | Result |
|---|---|---|
| 1, [PROTOCOL2.md](PROTOCOL2.md) | 60 | failed |
| 2, [PROTOCOL3.md](PROTOCOL3.md) | 60 | failed |
| 3, [PROTOCOL4.md](PROTOCOL4.md) | 60 | failed: 29 of 389 real faults missed |
| 4, [PROTOCOL5.md](PROTOCOL5.md) | 60 | failed: 15 of 625 real faults missed, and the pytest plugin ran without end on one of ten test suites |
| 5, [PROTOCOL6.md](PROTOCOL6.md) | 60 | passed every mark of its gate (1 of 109 real faults missed); no release from it, as the tool still had the fault that round 4 found in the plugin |
| 6, [PROTOCOL7.md](PROTOCOL7.md) | 60 | failed: an argument that the tool made up had no end and ate the memory of a machine (1 of 272 real faults missed); the test suites were run, but their comparison with the pool did not work |
| 7, [PROTOCOL8.md](PROTOCOL8.md) | 60 | failed: 21 of 106 real faults missed, all in one project (pex), whose modules can only be imported in the main thread; the ten test suites passed every mark |
| 8, [PROTOCOL9.md](PROTOCOL9.md) | 60 | failed: 1 of 86 alarms counted as false, 0 of 85 real faults missed; by reading, that alarm is right and the benchmark tested another class of the same name, but the mark is not moved. One of ten test suites (litestar) did not end with `--pickleproof=fail`; the cause was later shown to be a pool of this benchmark, not pickleproof |
| 9, [PROTOCOL10.md](PROTOCOL10.md) | 60 | failed: one of 14 test suites (pexpect) did not end in one run with the plugin installed but switched off; the cause was later shown to be a race in a test of pexpect, which stands still without pickleproof too, but the mark is not moved. Every other mark of the gate passed: 0 of 112 alarms false, 0 of 112 real faults missed |
| 10, [PROTOCOL11.md](PROTOCOL11.md) | 60 | failed: in 7 of 10 classes said to keep an object the named attribute held one, 8 were needed. Every other mark of the gate passed: 0 of 180 alarms false, 0 of 180 real faults missed, no fault in eleven test suites |
| 11, [PROTOCOL12.md](PROTOCOL12.md) | 60 | failed: 229 of 1195 classes could not be checked (19.2%, at most 5% allowed), 217 of them in one project (python-arango), because pickleproof made up the wrong kind of response for them. Every other mark of the gate passed: 0 of 183 alarms false, 0 of 183 real faults missed, no fault in ten test suites |
| 12, [PROTOCOL13.md](PROTOCOL13.md) | 60 | no release: the mark for classes that keep an object could not be measured, because too few projects in the list had any, so the cases by hand were not written either. One mark of the test suites failed because the scorer did not know the second import name of a package (python-tfe). What was measured: 0 of 276 alarms false, 0 of 276 real faults missed, no fault of the plugin in eleven test suites |
| 13, [PROTOCOL14.md](PROTOCOL14.md) | 60 | failed: of ten classes that pickleproof says keep an object, six did in the case written by hand, and eight are needed. Every other mark of the gate passed: 0 of 130 alarms false, 0 of 130 real faults missed, 40 of 40 other cases by hand right, no fault in eleven test suites |
| 14, [PROTOCOL15.md](PROTOCOL15.md) | 60 | failed: one of twelve test suites (briefcase) did not end with `--pickleproof=fail`, in four of four runs of the whole suite, and in none without pickleproof. The cause was later shown to be the comparison of this benchmark and not pickleproof, but the mark is not moved. Every other mark of the gate passed: 0 of 105 alarms false, 0 of 105 real faults missed, nine of ten classes said to keep an object did |

The packages are installed and run only on GitHub's runners (`.github/workflows`). `a1` holds the scripts for packages, `p3` those for test suites and for the cases written by hand. The lists and scores of rounds 2 to 13 are in `p3`, `p4`, `p5`, `p6`, `p7`, `p8`, `p9`, `p10`, `p11`, `p12`, `p13` and `p14`.

Rounds 1 to 3 were run in a private repository, so the run numbers in the protocols and notes cannot be opened from here.
