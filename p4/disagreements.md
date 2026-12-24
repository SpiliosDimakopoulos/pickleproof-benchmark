# Round 3: every disagreement, read by hand

Nothing here changes a count. "Next" is what is done about it after the round.

## Suites (suite-disagreements.tsv, 7 lines)
| Class | What it is | Next |
|---|---|---|
| rest_framework AuthenticationFailed 2, NotFound 2, ValidationError 3 | The plugin says "changed" (args), the pool equal. The argument is a lazy translation of Django (`_('Invalid token.')`). `lazy()` makes a new class at each call, so the copy has a class of the same name that is not the same object. The text is the same. A false warning, no false alarm. | tool: two classes of the same module and name, made inside a function, count as the same |

No test was left out and none differed with the plugin. glom took 17.6% more time, which is 0.13 s of 0.7 s.

## A newcomer
Passed; the notes are in a3/result.md. One is about the tool: a value from the caller, without an annotation, is not named by `carries`.

## Packages (disagreements.tsv, 64 lines), every line read
The first reading guessed that litellm depends on the order of the imports. That was wrong; what stands here is from the source and the results.

| Class | What it is | Next |
|---|---|---|
| litellm, 32 "not listed", of them 20 break the pool | **Missed, a real gap of the tool.** 30 of the 32 are in or under a folder without `__init__.py` (`litellm/llms/dashscope`, ...). `import_all` reads such a folder only when the package itself has already loaded it; litellm loads these at the first use, so none of their modules was tried, and the report does not say so. The other two are under `proxy.client.cli`, which needs `rich`; that failure was reported. | tool: read every folder with modules inside the package, and say what was not read |
| beartype, 9 "changed", the pool "replaced" | Counted as missed; an error of our pool script. `__init__` renames the module of its class to `beartype.roar` (`_roarexc.py:112`). `__reduce__` (250) goes past `__init__`, so in the parent the same class still has its old name. No other class arrives. That the message changes is true. Without these the mark would still fail (20). | script: compare the class itself, not its name |
| litellm HarnessTurnError, ConfigGenerationError, VersionCached...Failed; awscli ResourceLoadingError | "no answer" of the pool: its worker could not import the module by itself (LookupError), or the class is made inside a function. No statement about the tool; `unsendable` for the one made in a function is right by the rules of pickle. | script: say which import failed |
| not checked, 20: cyclopts 4, plotly 3, cython 3, litellm 3, azure SchemaResolutionException, nbformat NotebookValidationError, isort UnsupportedSettings, awscli CommandFailedError, invoke ThreadException, py4j Py4JJavaError, pyperclip | Neither side could build one from made-up arguments: the constructor reads something from an argument (`.stderr`, `._name`, `.message`, a pair, a JSON text, a mapping). pyperclip's needs Windows. The tool says "not checked", which is honest. | none of them wrong; an argument that is read for one attribute could be made up |

## By hand (score-hand.md), every line where the answer and the pool are not the same
P5 and P7 pass: 20 of 20 crashes real, 1 of 20 fine ones with a fault, 8 of 10 hold an object. All 50 gave an answer.

| Class | What it is | Next |
|---|---|---|
| antlr4 ParseCancellationException, "fine", TypeError arrives | **A real gap.** `raise ParseCancellationException(e)` keeps another exception of the package, whose annotation says RecognitionException, and that one holds the parser and cannot be sent. "An exception" is only `unsure`, and `unsure` is no answer. The tool knew that the one inside cannot be sent, and did not use it. | tool: when an argument is an exception of the package that itself fails or carries an object, say `depends` |
| antlr4 NoViableAltException and InputMismatchException, debugpy JsonIOError: "crash", the pool "replaced" | Both are faults. With made-up arguments loading fails; with the real parser or stream already dumping fails, so an error of pickle arrives and the pool lives. The check on the real exception says "unsendable", as the pool. | none |
| numba NumbaExperimentalFeatureWarning, holds nothing | No site of the library gives a `loc`. Foreseen before the pool. Other classes of numba with the same attribute do get one. | none |
| typedload TypedloadValueError, holds nothing | Its first site fills `type_` with a plain class (`type(value)`). `args` was named because the code of the class reads `.trace` from the thing in args, which are other errors of typedload; none was there. Foreseen for `type_` before the pool. | none |

Limits of these numbers:
- P7 is exactly at the mark. Counted as in round 2, at the very first site (invoke ParseError at completion/complete.py:121 gives no context), it is 7 of 10, which would fail.
- None of the 10 carrying classes had a real fault. "Depends" is a warning about what may be there, not a found bug.
- InvalidExpressionError and InvalidDefaultsMode of awscli arrive equal, but read strictly they should have been passed over (notes of PROTOCOL4). With 1 fault among the other 18, P5 could then only fail if both classes in their place had one.
