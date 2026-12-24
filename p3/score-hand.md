# By hand, scored by p3/handscore3.py

P5 crash: 18 of 20 real, 18 of 20 needed: pass

P5 fine: 2 of 20 with a fault or no answer, at most 2: pass

P7: 5 of 10 hold an object in a named attribute, 8 of 10 needed: FAIL

Of the classes of P7, with a real fault: 2; changed: 0

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| crash | mako.exceptions.SyntaxException | mako/lexer.py:125 | breaks |  | ['crash', "TypeError: SyntaxException.__init__() missing 4 required positional arguments: 'source', 'lineno', 'pos', and 'filename'"] |  |
| crash | h2.exceptions.InvalidSettingsValueError | h2/settings.py:149 | breaks |  | ['crash', "TypeError: InvalidSettingsValueError.__init__() missing 1 required positional argument: 'error_code'"] |  |
| fine | h2.exceptions.InvalidBodyLengthError | h2/stream.py:1406, constructor | equal |  | ['ok', ': '] |  |
| crash | OpenSSL.crypto.X509StoreContextError | OpenSSL/crypto.py:1572 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle '_cffi_backend.__CDataGCP' object"] |  |
| crash | langchain.agents.middleware.model_call_limit.ModelCallLimitExceededError | langchain/agents/middleware/model_call_limit.py:195 | breaks |  | ['crash', "TypeError: ModelCallLimitExceededError.__init__() missing 3 required positional arguments: 'run_count', 'thread_limit', and 'run_limit'"] |  |
| fine | playwright._impl._errors.TargetClosedError | playwright/_impl/_greenlets.py:66 | equal |  | ['ok', ': '] |  |
| fine | playwright._impl._errors.Error | playwright/_impl/_driver.py:35, constructor | equal |  | ['ok', ': '] |  |
| fine | executing.executing.NotOneValueFound | executing/executing.py:96 | equal |  | ['ok', ': '] |  |
| crash | tornado.simple_httpclient.HTTPTimeoutError | tornado/simple_httpclient.py:241 | breaks |  | ['crash', 'TypeError: HTTPTimeoutError.__init__() takes 2 positional arguments but 4 were given'] |  |
| crash | tornado.simple_httpclient.HTTPStreamClosedError | tornado/simple_httpclient.py:553, constructor | breaks |  | ['crash', 'TypeError: HTTPStreamClosedError.__init__() takes 2 positional arguments but 4 were given'] |  |
| fine | tornado.http1connection._QuietException | tornado/http1connection.py:94 | equal |  | ['ok', ': '] |  |
| fine | tornado.iostream.StreamClosedError | tornado/http1connection.py:515, constructor | equal |  | ['ok', ': '] |  |
| carries | tornado.httpclient.HTTPClientError | tornado/httpclient.py:665 | equal |  | ['ok', ': '] | {'response': 'tornado.httpclient.HTTPResponse'} |
| crash | alembic.script.revision.RangeNotAncestorError | alembic/script/revision.py:1415 | breaks |  | ['crash', "TypeError: RangeNotAncestorError.__init__() missing 1 required positional argument: 'upper'"] |  |
| fine | kiwisolver.exceptions.UnknownEditVariable | kiwisolver/_cext, Solver.removeEditVariable | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'kiwisolver.Variable' object"] |  |
| fine | kiwisolver.exceptions.UnsatisfiableConstraint | kiwisolver/_cext, Solver.addConstraint | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'kiwisolver.Constraint' object"] |  |
| crash | sympy.integrals.transforms.IntegralTransformError | sympy/integrals/transforms.py:198 | breaks |  | ['crash', "TypeError: IntegralTransformError.__init__() missing 2 required positional arguments: 'function' and 'msg'"] |  |
| crash | sympy.physics.vector.vector.VectorTypeError | sympy/physics/vector/frame.py:1575 | breaks |  | ['crash', "TypeError: VectorTypeError.__init__() missing 1 required positional argument: 'want'"] |  |
| fine | sympy.utilities.exceptions.SymPyDeprecationWarning | sympy/utilities/exceptions.py:204 | equal |  | ['ok', ': '] |  |
| carries | sympy.holonomic.holonomicerrors.NotHyperSeriesError | sympy/holonomic/holonomic.py:1902 | equal |  | ['ok', ': '] | {'holonomic': 'sympy.holonomic.holonomic.HolonomicFunction'} |
| carries | sympy.core.facts.InconsistentAssumptions | sympy/core/facts.py:591 | equal |  | ['ok', ': '] | {'args': 'sympy.core.assumptions.StdFactKB'} |
| fine | authlib.jose.errors.BadSignatureError | authlib/jose/rfc7515/jws.py:119 | equal |  | ['ok', ': '] |  |
| carries | authlib.oidc.backchannel.errors.LogoutTokenError | authlib/oidc/backchannel/sender.py:158 | equal |  | ['ok', ': '] | {'client': 'cases3.Client'} |
| carries | docutils.utils.math.MathError | docutils/utils/math/latex2mathml.py:455 | equal |  | ['ok', ': '] | {'details': None} |
| crash | httplib2.error.UnimplementedHmacDigestAuthOptionError | httplib2/__init__.py:650 | not built | TypeError: HttpLib2ErrorWithResponse.__init__() missing 2 required positional arguments: 'response' and 'content' | failed: TypeError | failed: TypeError |
| crash | httplib2.error.UnimplementedDigestAuthOptionError | httplib2/__init__.py:574 | not built | TypeError: HttpLib2ErrorWithResponse.__init__() missing 2 required positional arguments: 'response' and 'content' | failed: TypeError | failed: TypeError |
| crash | sklearn.exceptions.InconsistentVersionWarning | sklearn/base.py:526 | breaks |  | ['crash', "TypeError: InconsistentVersionWarning.__init__() missing 3 required keyword-only arguments: 'estimator_name', 'current_sklearn_version', and 'original_sklearn_version'"] |  |
| fine | sklearn.externals._arff.BadDataFormat | sklearn/externals/_arff.py:466 | equal |  | ['ok', ': '] |  |
| fine | sklearn.externals._arff.BadRelationFormat | sklearn/externals/_arff.py:708 | equal |  | ['ok', ': '] |  |
| carries | flask.debughelpers.DebugFilesKeyError | flask/debughelpers.py:98 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'TextIOWrapper' instances"] | {'args (request)': 'absent'} |
| carries | flask.cli.NoAppException | flask/cli.py:60 | equal |  | ['ok', ': '] | {'ctx': None} |
| crash | msal.oauth2cli.oidc.IdTokenIssuerError | msal/oauth2cli/oidc.py:130 | breaks |  | ['crash', "TypeError: IdTokenError.__init__() missing 2 required positional arguments: 'now' and 'claims'"] |  |
| crash | msal.oauth2cli.oidc.IdTokenAudienceError | msal/oauth2cli/oidc.py:141 | breaks |  | ['crash', "TypeError: IdTokenError.__init__() missing 2 required positional arguments: 'now' and 'claims'"] |  |
| fine | jeepney.auth.FDNegotiationError | jeepney/auth.py:113 | equal |  | ['ok', ': '] |  |
| carries | jsonpatch.InvalidJsonPatch | jsonpatch.py:467 | equal |  | ['ok', ': '] | {'kwargs': 'absent', 'op': None} |
| fine | gunicorn.http.errors.ChunkMissingTerminator | gunicorn/http/body.py:89 | equal |  | ['ok', ': '] |  |
| fine | gunicorn.errors.HaltServer | gunicorn/arbiter.py:683, constructor | equal |  | ['ok', ': '] |  |
| carries | execnet.gateway_base.GatewayReceivedTerminate | execnet/gateway_base.py:615 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle '_thread.lock' object"] | {'args': 'execnet.gateway.Gateway'} |
| fine | ruamel.yaml.constructor.DuplicateKeyFutureWarning | ruamel/yaml/constructor.py:279 | equal |  | ['ok', ': '] |  |
| fine | ruamel.yaml.reader.ReaderError | ruamel/yaml/reader.py:221 | equal |  | ['ok', ': '] |  |
| crash | google.genai._interactions.APIError | google/genai/_interactions_errors.py:82 | breaks |  | ['crash', "TypeError: APIError.__init__() missing 1 required positional argument: 'request'"] |  |
| crash | google.genai._interactions.ConflictError | google/genai/_interactions_errors.py:80 | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| fine | google.genai._interactions_errors.APIWebSocketError | google/genai/_interactions_websocket.py:53 | equal |  | ['ok', ': '] |  |
| fine | google.genai._gaos.errors.deleteinteraction.DeleteInteractionClientError | google/genai/_gaos/interactions.py:792, constructor | equal |  | ['ok', ': '] |  |
| fine | git.exc.GitCommandNotFound | git/cmd.py:953 | equal |  | ['ok', ': '] |  |
| carries | git.exc.WorkTreeRepositoryUnsupported | git/objects/base.py:309 | equal |  | ['ok', ': '] | {'args': None} |
| crash | googleapiclient.errors.UnexpectedBodyError | googleapiclient/http.py:1878 | breaks |  | ['crash', "TypeError: UnexpectedBodyError.__init__() missing 1 required positional argument: 'provided'"] |  |
| crash | googleapiclient._universe.APICoreVersionError | googleapiclient/_universe.py:97, constructor (needs an old google-api-core) | breaks |  | ['crash', 'TypeError: APICoreVersionError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | babel.messages.pofile.PoFileError | babel/messages/pofile.py:377 | breaks |  | ['crash', "TypeError: PoFileError.__init__() missing 3 required positional arguments: 'catalog', 'line', and 'lineno'"] |  |
| crash | babel.units.UnknownUnitError | babel/units.py:55 | breaks |  | ['crash', "TypeError: UnknownUnitError.__init__() missing 1 required positional argument: 'locale'"] |  |
