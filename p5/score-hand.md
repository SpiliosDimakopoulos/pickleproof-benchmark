# By hand, scored by p3/handscore3.py

P5 crash: 20 of 20 real, 18 of 20 needed: pass

P5 fine: 0 of 20 with a fault or no answer, at most 2: pass

P7: 9 of 10 hold an object in a named attribute, 8 of 10 needed: pass

Of the classes of P7, with a real fault: 2; changed: 3

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| crash | torch.onnx.errors.SymbolicValueError | torch/onnx/_internal/torchscript_exporter/_type_utils.py:241 | breaks |  | ['crash', "TypeError: SymbolicValueError.__init__() missing 1 required positional argument: 'value'"] |  |
| crash | torch._inductor.exc.MissingOperatorWithDecomp | torch/_inductor/graph.py:1559 | breaks |  | ['crash', "TypeError: MissingOperatorWithDecomp.__init__() missing 2 required positional arguments: 'args' and 'kwargs'"] |  |
| fine | torch._dynamo.exc.ObservedIndexError | torch/_dynamo/variables/lists.py:219 | equal |  | ['ok', ': '] |  |
| fine | torch._dynamo.exc.TorchRuntimeError | torch/_dynamo/symbolic_convert.py:3194 (939 of convert_frame.py needs an accelerator) | changed | _torch_dynamo_tracer_output | ['changed', ': '] |  |
| carries | torch._dynamo.exc.BackendCompilerFailed | torch/_dynamo/output_graph.py:3606 | changed | _torch_dynamo_tracer_output, first_useful_frame, inner_exception | ['changed', ': '] | {'first_useful_frame': 'builtins.frame'} |
| carries | torch._subclasses.fake_tensor.DataDependentOutputException | torch/_subclasses/fake_impls.py:923 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'weakref.ReferenceType' object"] | {'func': 'torch._ops.OpOverload'} |
| crash | moto.transfer.exceptions.ServerNotFound | moto/transfer/models.py:129 | breaks |  | ['crash', "TypeError: ServerNotFound.__init__() missing 1 required positional argument: 'server_id'"] |  |
| crash | moto.s3.exceptions.MissingRequestBody | moto/s3/responses.py:2778 | breaks |  | ['crash', 'TypeError: MissingRequestBody.__init__() takes 1 positional argument but 2 were given'] |  |
| fine | moto.dax.exceptions.ClusterNotFoundFault | moto/dax/models.py:216 | equal |  | ['ok', ': '] |  |
| fine | moto.s3.exceptions.NoSuchBucketPolicy | moto/s3/responses.py:1427 | equal |  | ['ok', ': '] |  |
| carries | moto.s3.exceptions.ObjectNotInActiveTierError | moto/s3/responses.py:2469 | equal |  | ['ok', ': '] | {'key': 'moto.s3.models.FakeKey'} |
| carries | moto.s3.exceptions.HeadOnDeleteMarker | moto/s3/models.py:2508 | equal |  | ['ok', ': '] | {'marker': 'moto.s3.models.FakeDeleteMarker'} |
| crash | future.backports.urllib.error.HTTPError | future/backports/urllib/request.py:626 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'BufferedReader' instances"] |  |
| crash | future.backports.urllib.error.ContentTooShortError | future/backports/urllib/request.py:241 | breaks |  | ['crash', "TypeError: ContentTooShortError.__init__() missing 1 required positional argument: 'content'"] |  |
| fine | future.backports.email.errors.NonASCIILocalPartDefect | future/backports/email/_header_value_parser.py:1824, taken from the list of defects | equal |  | ['ok', ': '] |  |
| fine | future.backports.email.errors.InvalidMultipartContentTransferEncodingDefect | future/backports/email/feedparser.py:323, taken from the list of defects | equal |  | ['ok', ': '] |  |
| crash | langchain_openai.chat_models.base.OpenAIConnectionError | langchain_openai/chat_models/base.py:781 | breaks |  | ['crash', 'TypeError: APIConnectionError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | langchain_openai.chat_models.base.OpenAIAuthenticationError | langchain_openai/chat_models/base.py:761 | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| fine | uri_template.variable.VariableInvalidError | uri_template/variable.py:44 | equal |  | ['ok', ': '] |  |
| crash | astroid.exceptions.InconsistentMroError | astroid/nodes/scoped_nodes/scoped_nodes.py:89 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'mappingproxy' object"] |  |
| carries | astroid.exceptions.ParentMissingError | astroid/nodes/node_classes.py:2224 | changed | args | ['changed', ': '] | {'target': 'astroid.nodes.node_classes.Decorators'} |
| carries | astroid.exceptions.AstroidTypeError | astroid/bases.py:451 | equal |  | ['ok', ': '] | {'node': 'astroid.bases.Instance', 'index': None, 'context': 'astroid.context.InferenceContext'} |
| crash | backports.zstd.tarfile.AbsolutePathError | backports/zstd/tarfile.py:842, constructor (reached only with drives, on Windows) | breaks |  | ['crash', "AttributeError: 'str' object has no attribute 'name'"] |  |
| carries | zope.interface.exceptions.BrokenMethodImplementation | zope/interface/verify.py:157 | equal |  | ['ok', ': '] | {'args': 'zope.interface.interface.Method'} |
| crash | modal.exception.ImageBuildError | modal/_image.py:898, constructor (the site needs the service that builds) | breaks |  | ['crash', "TypeError: ImageBuildError.__init__() missing 1 required positional argument: 'image_id'"] |  |
| fine | modal.exception.InternalError | modal/_grpc_client.py:48 | equal |  | ['ok', ': '] |  |
| fine | modal.exception.ServiceError | modal/_grpc_client.py:48 | equal |  | ['ok', ': '] |  |
| crash | ddtrace.internal._tagset.TagsetMaxSizeDecodeError | decode_tagset_string in ddtrace/internal/_tagset, compiled code | breaks |  | ['crash', 'TypeError: __init__() takes exactly 3 positional arguments (2 given)'] |  |
| fine | ddtrace.internal.ci_visibility.errors.CIVisibilityAPIClientError | ddtrace/internal/ci_visibility/_api_client.py:382 | equal |  | ['ok', ': '] |  |
| crash | socks.ProxyConnectionError | socks.py:800 | breaks |  | ['crash', "TypeError: ProxyError.__init__() missing 1 required positional argument: 'msg'"] |  |
| crash | installer.records.InvalidRecordEntry | installer/records.py:214 | breaks |  | ['crash', "TypeError: InvalidRecordEntry.__init__() missing 1 required positional argument: 'issues'"] |  |
| fine | posthog.feature_flags._DeferredRegex | posthog/feature_flags.py:1085 | equal |  | ['ok', ': '] |  |
| fine | olefile.olefile.OleFileIONotClosed | olefile/olefile.py:1432 | equal |  | ['ok', ': '] |  |
| crash | temporalio.exceptions.ChildWorkflowError | temporalio/converter/_failure_converter.py:397 | breaks |  | ['crash', "TypeError: ChildWorkflowError.__init__() missing 7 required keyword-only arguments: 'namespace', 'workflow_id', 'run_id', 'workflow_type', 'initiated_event_id', 'started_event_id', and 'retry_state'"] |  |
| crash | temporalio.exceptions.WorkflowAlreadyStartedError | temporalio/client/_impl.py:208 | breaks |  | ['crash', "TypeError: WorkflowAlreadyStartedError.__init__() missing 1 required positional argument: 'workflow_type'"] |  |
| fine | temporalio.client._exceptions.WorkflowQueryFailedError | temporalio/client/_impl.py:462 | equal |  | ['ok', ': '] |  |
| fine | temporalio.exceptions.ApplicationError | temporalio/contrib/workflow_streams/_stream.py:359 | equal |  | ['ok', ': '] |  |
| carries | temporalio.worker._workflow._DeadlockError | temporalio/worker/_workflow.py:897 (line 495 empties it before it is logged) | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'traceback' object"] | {'_new_tb': 'builtins.traceback'} |
| fine | altair.utils.plugin_registry.NoSuchEntryPoint | altair/utils/plugin_registry.py:222 | equal |  | ['ok', ': '] |  |
| crash | dulwich.index.InvalidPathError | dulwich/index.py:2197 | breaks |  | ['crash', "AttributeError: 'str' object has no attribute 'decode'"] |  |
| crash | dulwich.rebase.RebaseConflict | dulwich/rebase.py:969 | breaks |  | ['crash', "AttributeError: 'str' object has no attribute 'decode'"] |  |
| fine | dulwich.repo.UnsupportedExtension | dulwich/repo.py:1776 | equal |  | ['ok', ': '] |  |
| fine | dulwich.porcelain.RemoteExists | dulwich/porcelain/__init__.py:5828 | equal |  | ['ok', ': '] |  |
| crash | nltk.sem.logic.LogicalExpressionException | nltk/sem/boxer.py:1073 | breaks |  | ['crash', "TypeError: LogicalExpressionException.__init__() missing 1 required positional argument: 'message'"] |  |
| crash | nltk.inference.prover9.Prover9LimitExceededException | nltk/inference/prover9.py:432 | breaks |  | ['crash', "TypeError: Prover9Exception.__init__() missing 1 required positional argument: 'message'"] |  |
| carries | nltk.inference.resolution.BindingException | nltk/inference/resolution.py:536 | equal |  | ['ok', ': '] | {'args (arg)': None} |
| carries | portalocker.exceptions.LockException | portalocker/portalocker.py:1017 | changed | fh | ['changed', ': '] | {'args': 'builtins.OSError', 'fh': '_io.TextIOWrapper'} |
| fine | triton.runtime.errors.OutOfResources | triton/compiler/compiler.py:472, constructor (the site needs a GPU) | equal |  | ['ok', ': '] |  |
| fine | triton.runtime.errors.InterpreterError | triton/runtime/interpreter.py:1515 | equal |  | ['ok', ': '] |  |
| fine | flake8.exceptions.FailedToLoadPlugin | flake8/plugins/finder.py:293 | equal |  | ['ok', ': '] |  |
