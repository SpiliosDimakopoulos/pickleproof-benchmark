# Round 7: every disagreement, read by hand

Nothing here changes a count. "Next" is what is done about it for round 8. The part by hand was not done in this round (PROTOCOL8.md, notes).

## Packages (disagreements.tsv, 30 lines)
| Class | What it is | Next |
|---|---|---|
| pex, all 21 | **Missed, the fault of this round.** A module of pex refuses to be imported outside the main thread. A process pool unpickles in a thread of its own, so a parent that has not imported the module loses the pool. A parent that has it gets the exception as it was. | pickleproof will name such modules; the pool script will import in the main thread and say so if that fails |
| pydantic-ai-harness LoopDetectedError, bashlex MatchedPairError, dbos _AttemptRetried, dagster-cloud-cli DagsterCloudHTTPError | not checked: they read attributes of an object that only the package makes, or put it in their text | stays |
| pyhanko-certvalidator DisallowedAlgorithmError | not checked: its constructor has an optional argument that its parent needs | stays |
| biopython InvalidCharError, web3 StaleBlockchain, bashlex ParsingError | not checked: they want a text of some length, or a number, and nothing says which | stays |
| weaviate-client InsufficientPermissionsError | not checked: with an argument it does not expect, its constructor uses a variable that it never set | stays |

## Suites (suite-score.md): S0 to S3 pass, and there is no disagreement
All ten ran in all arms and no test changed its outcome. 471 exceptions were checked and the pool had an answer for all of them: 80 real faults, all found, and no false alarm.
The table lists two alarms that a mock hides; the pool confirms both.
