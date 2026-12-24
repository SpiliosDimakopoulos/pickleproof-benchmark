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
