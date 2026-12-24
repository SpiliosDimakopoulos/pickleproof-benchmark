# Round 5: every disagreement, read by hand

Nothing here changes a count. "Next" is what is done about it for round 6.

## Packages (disagreements.tsv, 19 lines, and soundfile)
| Class | What it is | Next |
|---|---|---|
| nodejs-wheel-binaries, `packaging.metadata.InvalidMetadata` | **Missed, the one of P2.** The wheel carries a copy of npm, and in it `node-gyp`, a folder with a name that no `import` can write. The tool leaves such folders out and says so in the report. The pool script loads them by a string and finds the class broken. No code that imports `nodejs_wheel` normally can meet it. | stays, counted as missed |
| the same folder, 10 classes equal, 1 not built | left out for the same reason; none of the 10 breaks a pool | stays |
| pymssql MSSQLDatabaseException | not checked: making one hangs or kills the interpreter. The worker of the pool script died as well, so there is no answer. | stays |
| pydantic-ai UnsureRoute | not checked: its constructor formats a number and gets a text | stays |
| strictyaml YAMLValidationError; dbt-adapters TruncatedModelNameCausedCollisionError and DuplicateMacroInPackageError; dbt-common TruncatedModelNameCausedCollisionError | not checked: they read attributes of an object that only the package makes | stays |
| langchain-community MaritalkHTTPError | the tool says crash, by a way of its own to make it. The pool script could not make it, as it gave None for the HTTP status. | stays |
| soundfile, incomplete | The chosen wheel is the one for every system, which brings no libsndfile, and the runner has none. `import soundfile` fails, and the command says so with exit code 2. | nothing |

P3, which is not in the gate, fails in one half: 12 of 107 crashes have no fix offered. gevent 3, azure-common 3 and pytesseract 4 classes, langchain-anthropic StreamChunkTimeoutError and pydantic-ai HookTimeoutError. For each of them the tool tried its fixes and the class still
crashed or arrived changed, so it offers none and says "No fix found" in the report. 95 of the 96 fixes it did offer work; the other one is MaritalkHTTPError, which the pool script could not make.

## By hand (score-hand.md)
P5 passes: 20 of 20 crashes real, 0 of 20 fine ones with a fault. **P7 passes at its limit: 8 of 10, and 7 of 10 at the very first site**, because the first one of pydantic-ai ContentFilterError fills nothing. One pool run, 51671059594; all 50 gave an answer.

| Class | What it is | Next |
|---|---|---|
| openapi-spec-validator JsonschemaRsValidatorError, holds nothing | The tool names `instance` and `schema`. This site leaves both empty. The class arrives with another message, and the check on the real exception says so too. | none |
| inflect BadUserDefinedPatternError, holds nothing | The tool names `args`, as the source says `Word`. That is an annotated `str`, a plain value. | none |
| face DuplicateFlag and UnknownFlag, gevent LoopExit, "depends", the pool "replaced" | What the warning says: the object they keep does not pickle. | none |

## Suites (suite-score.md)
Nothing to read: all ten ran in all arms, no test changed its outcome, and the plugin and the pool agree on each of the 1086 exceptions, of which 149 are real faults.
That the plugin has a fault all the same was shown by tox in round 4 (p5/disagreements.md). These ten did not meet it; all of them came to their end.
