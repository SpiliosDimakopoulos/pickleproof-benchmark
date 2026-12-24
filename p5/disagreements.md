# Round 4: every disagreement, read by hand

Nothing here changes a count. "Next" is what is done about it for round 5.

## Packages (disagreements.tsv, 101 lines, and django)
| Class | What it is | Next |
|---|---|---|
| moto.glue, 14 classes; moto.cloudformation, 1 class | **Missed: called "not checked", and they break the pool.** The package `moto.glue` needs pyparsing, `moto.cloudformation` needs openapi_spec_validator; both come with extras of moto and were not installed. The module with the exceptions was loaded before that import failed, so the classes are in memory. The tool left them out because their package does not import. | tool: such a class is checked, and the report names the missing library |
| moto.glue and moto.cloudformation, 11 classes equal, 2 changed | not checked, for the same reason. None of these breaks a pool. | the same |
| moto.glue and moto.cloudformation, 34 classes without an answer | not checked, for the same reason. The pool script has no answer: its worker fails at the first import of the package and finds the class only at a second one. | the same, and the pool script asks a second time |
| moto.ds, dynamodb, route53resolver, swf, 1 class each | not checked: their constructors unpack pairs or triples, or look a name up in a table | stays |
| torch ... CantChunk | fine for the tool. The worker of the pool script could not import the module alone (`prims` has no `fma` yet), so there is no answer. | stays |
| torch, 6 Etcd classes, ValidationException | not checked: they refuse to be made without etcd or Z3 | stays |
| torch, the other 10 | not checked: they want a source range, a list of failures, or pairs of values | stays |
| langchain-openai, 11 classes | the tool says crash, by a way of its own to make them; the pool script could not make them (it has no response object). Two of them were drawn by hand, see score-hand.md. | stays |
| dulwich WrongObjectException | not checked: only its subclasses have the `type_name` that its constructor reads | stays |
| temporalio ContinueAsNewError | not checked: it refuses to be made directly | stays |
| zope.interface InconsistentResolutionOrderError, posthog BulkUploadError and EmailBatchError, altair SchemaValidationError | not checked: they read attributes of an object that only the package makes | stays |
| django, no result at all | **Fault of the tool.** All modules were imported or named as failed. Then the tool read the package's own calls, and looking at `settings`, an object of django that loads itself when touched, raised an error. The command took that for a death at the last module, tried again without it five times, and gave up. Shown again with a small package. In one with fewer than five modules after such an object the command even ended with exit code 0 and named a module that was not at fault. | tool: it looks at the real type only, and such an error stops nothing |

## By hand (score-hand.md), every line where the answer and the pool are not the same
P5 and P7 pass: 20 of 20 crashes real, 0 of 20 fine ones with a fault, 9 of 10 hold an object. All 50 gave an answer in the one pool run (51661791606).

| Class | What it is | Next |
|---|---|---|
| future HTTPError, astroid InconsistentMroError: "crash", the pool "replaced" | Both are faults. With made-up arguments loading fails; with the real response or class already dumping fails, so an error of pickle arrives and the pool lives. The check on the real exception says "unsendable", as the pool. | none |
| torch TorchRuntimeError, "fine", arrives changed | `_torch_dynamo_tracer_output` is set on it from outside, in convert_frame.py, after it is raised, and it is gone on arrival. The class and the message are right, so this is no fault by our count. | none |
| nltk BindingException, holds nothing | Its first site passes a pair of terms, but the constructor turns the pair into one text. | none |
| torch DataDependentOutputException, temporalio _DeadlockError, "depends", the pool "replaced" | What the warning says: the object they keep (an operator, a traceback) does not pickle. | none |

Limits of these numbers:
- Counted at the very first site P7 is 8 of 10, which would pass too: temporalio _DeadlockError fills its attribute only at the second one, and an earlier line empties it again before the error is logged.
- For portalocker LockException the sites that are only for Windows were passed over.
- AbsolutePathError, ImageBuildError and OutOfResources are called as the site does ("constructor"); the reason is in the site column.

## Suites (suite-disagreements.tsv, 11 lines, and tox)
| Suite | What it is | Next |
|---|---|---|
| tox, no result | A fault of pickleproof, see below. | tool: mended on a branch, with a test |
| xmlschema XMLSchemaValidationError 3, XMLSchemaParseError 4, XMLSchemaModelError 4 | The plugin says fine, the pool says that `_path` changed. `_path` is a value the error works out when its text or its `path` is asked for the first time, and then remembers (read in xmlschema/validators/exceptions.py). Who asks for `path` gets the same answer before and after. A warning more or less, no fault missed. | nothing |

**tox.** Its job died three times out of three with the plugin on, never without it. Run 51668082183 split the tests in 8 parts: seven end well, one eats 15 GB in a single test and GitHub stops the machine. It is
`test_environment_directory_requires_matching_parent[outside]`, which replaces `os.path.realpath` with a mock that has two answers. The plugin called `os.path.realpath` while that test ran and got the error of a mock that has no
answers left. Python handles an error of such a callback at the same place in the test, which calls the plugin again, without end. A small example without tox shows the same.
Two things were wrong: the plugin used functions that a test may have replaced, and it let its own errors out.
