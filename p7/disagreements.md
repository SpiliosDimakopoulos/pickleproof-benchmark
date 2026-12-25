# Round 6: every disagreement, read by hand

Nothing here changes a count. "Next" is what is done about it for round 7. The part by hand was not done in this round (PROTOCOL7.md, notes).

## Packages (disagreements.tsv, 57 lines)
| Class | What it is | Next |
|---|---|---|
| tensorboard, all 28 | **The fault of this round.** `OpError.__str__` walks to the parent of an operation until there is none, and the argument that pickleproof makes up has a parent without end. 17 classes got no answer from the pool script either, as it makes them up with the same part of pickleproof. The command stopped after 240 seconds, said "incomplete" and did not list the other 25. | mended in pull request 9: a made-up object ends |
| tensorboard.errors.UnauthenticatedError | **Missed, the one of P2.** It is one of the 25 that the incomplete command did not list. | the same mend |
| python-http-client, 12 classes | not checked: `HTTPError` takes any number of arguments and reads `.code` of the first, which only the source of the constructor tells. The pool script could not make them either. | stays |
| delta-spark, 8 classes | not checked: the constructor asserts that a running Spark is there | stays |
| semgrep ErrorWithSpan, InvalidScanningRootError; lightgbm EarlyStopException; yt-dlp NoSupportingHandlers; wandb ArtifactNotLoggedError; cfn-lint CfnParseError; datamodel-code-generator APIGenerationError | not checked: they refuse or read attributes of an object that only the package makes | stays |
| semgrep BaseModelDoesNotExist, yt-dlp _UnsafeExtensionError | The tool says "cannot be sent", as no module has the class under its name. The pool script finds it by that name, so it has no answer. | stays |

P3, which is not in the gate, fails in one half: 48 of 267 crashes have no fix offered, 42 of them one family (fastcore, `HTTP400BadRequestError` and its siblings). All 223 fixes that were offered work.

## Suites (suite-score.md): S3 has no answer in this round, by a fault of this benchmark
All ten ran in all arms, no test changed its outcome, and the extra time is within the marks. But **S3 was not measured**: "0 exceptions checked".

In the `fail` run a second plugin of this benchmark (p3/help/crosscheck.py) sends each exception through a real pool. It replaces a function inside the plugin, and pull request 8 gave that function another argument. From then on each check ended in a TypeError.
The plugin keeps its own errors away from the tests, as it should, so nothing was seen but the number 0. In the `report` runs, without the comparison, the plugin checked 48 classes in eight of the ten suites. So the plugin worked and the comparison did not.

| What | Next |
|---|---|
| the comparison | mended (p3/help/crosscheck.py), and it writes down each check that ends early |
| nobody was told | p3/suite_score3.py now breaks the promise of `fail` when a check ended early, or when `report` checked classes and the comparison saw none. With it, the score of round 5 stays the same and round 6 is flagged in eight suites. suite-score.md here is the one made by the script as it was. |
| the plugin itself left out a class whose check fails, without a word | mended in pull request 9: "pickleproof itself failed on ..." |
| loguru and platformdirs | their tests raise builtin exceptions only, so S3 (ten exceptions in at least eight suites) had no room; the next suites are also chosen by the exceptions of their own that their tests expect |
| the trial runs before the round used tox, without the comparison | the next round tries the whole `run` on a seen suite first |
