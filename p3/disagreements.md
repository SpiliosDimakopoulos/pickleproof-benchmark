# Round 2: every disagreement, read by hand

Nothing here changes a count. "Next" is what is done about it for round 3.

## Packages (disagreements.tsv, 13 lines)
| Class | What it is | Next |
|---|---|---|
| google.genai.errors.ClientError, ServerError | **Missed.** `_rebuild` makes an `APIError`, so `except ClientError` in the parent misses it. The tool saw it (`type`) and called it "changed", a warning. | tool: "arrives as another class" is a failure of its own |
| joblib ... BrokenProcessPool, TerminatedWorkerError | **Counted as missed, error of our pool script.** They are subclasses of the BrokenProcessPool of the standard library, and the script took the delivered exception for a broken pool. The class arrives whole. | script; the same mistake stood in the proof step of the tool |
| exceptiongroup ExceptionGroup, BaseExceptionGroup | not checked: made-up text where a list of exceptions is wanted | tool: the bound of a type variable is read |
| googleapiclient HttpError, ResumableUploadError | not checked: bytes wanted | tool: one more way to make up arguments |
| tornado.web.HTTPError | not checked: the made-up value for `*args` went to `status_code` | tool: one more way, without it |
| alembic DependencyLoopDetected | not checked: wants a list of texts beside other lists | stays |
| sklearn ArffException | not checked: its message needs a number that only its subclasses give | stays |
| flask FormDataRoutingRedirect | not checked: asserts on a real request in debug mode. The suite of flask raised it for real: crash, in the pool too | stays, the plugin sees it |
| fastjsonschema JsonSchemaValuesException | not checked: wants a list of its own exceptions | stays |

## Suites (suite-disagreements.tsv, 2 lines)
| Class | What it is | Next |
|---|---|---|
| pyramid CyclicDependencyError, twice | The plugin says "changed" (args, cycles), the pool equal. A key of the dict is a marker object that compares by identity, so looking it up in the copy fails. A false warning, no false alarm. | tool: such keys are compared by their order |

One test was left out, sanic `tests/test_cli.py::test_server_run_with_repl`: it failed in one of three runs without the plugin. No test differed only with it.
peewee took 17% less time with the plugin and 22% more with it switched off: its runs without it went from 24 to 20 s, so that is the machine, not the plugin.

## By hand (score-hand.md)
| Class | What it is | Next |
|---|---|---|
| httplib2 Unimplemented...OptionError, 2 | The library gives one argument where three are needed; the user gets a TypeError. The answer "crash" is right for the class, but nobody can meet it. | protocol: a class whose every raise site fails is passed over, shown by the build, before the pool |
| kiwisolver UnknownEditVariable, UnsatisfiableConstraint | A real fault behind "fine". Raised in C++ with a compiled object; no source shows it. The check at run time finds it. | stays; the README says so |
| flask DebugFilesKeyError | It holds the request; our script looked for an attribute called `args (request)` | script |
| jsonpatch InvalidJsonPatch | The first raise site passes a plain dict, others pass the operation itself. The warning is right, but it also named the parameter `kwargs`, which is no attribute. | tool: names the attribute; protocol: see below |
| docutils MathError, flask NoAppException | The argument has a default, and the site leaves it out | tool: no warning if all calls of the package leave it out |
| gitpython WorkTreeRepositoryUnsupported | "PathLike" was taken for an object | tool: it is plain |

P7 asked if the FIRST raise site puts an object there. The tool says that the package keeps one, not that every site does. Round 3 asks for the first site that fills the named attribute.
