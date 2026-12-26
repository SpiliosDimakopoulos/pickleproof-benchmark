# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 11 of 11 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 11 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +0.5% | pass |
| S2 | extra time of report, worst suite over 20 s | +0.9% | pass |
| S3 | suites with at least 10 exceptions checked | 10 | pass |
| S3 | false crash or cannot-be-sent | 0 of 181 (0.0%) | pass |
| S3 | missed real faults | 0 of 181 (0.0%) | pass |
| S3 | `fail` breaks its promise | 10 | FAIL |

| Beside the marks | Number |
|---|---|
| exceptions checked | 1495 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 181 (0.0%) |
| all exceptions the pool could not answer | 0 of 1495 (0.0%) |
| alarms hidden as a mock or a reload | 4 |
| of these, real in the pool | 4 |
| errors of the check itself | 0 |
| changed against equal, either way | 0 |
| not looked at: more than 20 in one process | 26412 |

Commit of pickleproof: 4f3e5afe91f235b612d3737b0f9e3858706a4e44

Not run in all arms: none

Replaced, seen before any run with pickleproof: none

Runs that stood still. The repeats are of that file alone, with the plugin and without it.

| Suite | Run | Where | Stood still, with and without | Says |
|---|---|---|---|---|

Promise of `fail`: python-tfe: owner of src.pytfe.errors.InvalidOrgError: project; python-tfe: owner of src.pytfe.errors.InvalidSSHKeyIDError: project; python-tfe: owner of src.pytfe.errors.InvalidWorkspaceIDError: project; python-tfe: owner of src.pytfe.errors.InvalidWorkspaceValueError: project; python-tfe: owner of src.pytfe.errors.MissingTagBindingIdentifierError: project; python-tfe: owner of src.pytfe.errors.MissingTagIdentifierError: project; python-tfe: owner of src.pytfe.errors.NotFound: project; python-tfe: owner of src.pytfe.errors.RequiredSSHKeyIDError: project; python-tfe: owner of src.pytfe.errors.TFEError: project; python-tfe: owner of src.pytfe.errors.WorkspaceMinimumLimitError: project

Another number of classes than in `report`: none

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cryptography | 4824 | 0 | 0 | 0 | 25.9/25.4/25.3 | 25.8/25.7 | 25.8/25.3 | +0.5% | +1.3% | 0 | 0 | 0 | 0 | 191 |
| datasette | 1184 | 0 | 0 | 0 | 91.4/91.4/98.0 | 89.3/89.4 | 90.1/90.0 | -1.5% | -2.3% | 0 | 0 | 0 | 0 | 28 |
| docker-py | 631 | 0 | 0 | 0 | 4.8/3.9/4.0 | 4.0/4.0 | 4.2/4.1 | +3.8% | +0.6% | 0 | 0 | 0 | 0 | 60 |
| keystoneauth | 784 | 0 | 0 | 0 | 5.9/5.2/5.1 | 5.2/5.1 | 5.3/5.2 | +1.9% | -0.5% | 0 | 0 | 0 | 0 | 8 |
| operator | 2016 | 0 | 0 | 0 | 60.4/59.8/59.5 | 59.3/59.8 | 59.8/59.9 | +0.1% | -0.4% | 0 | 0 | 0 | 0 | 273 |
| oslo.config | 800 | 0 | 0 | 0 | 2.6/2.4/2.8 | 2.4/2.4 | 2.5/2.5 | -5.7% | -7.7% | 0 | 0 | 0 | 0 | 12 |
| pdm | 2094 | 0 | 0 | 0 | 105.7/102.7/102.4 | 101.5/103.4 | 103.0/104.3 | +0.9% | -0.2% | 0 | 0 | 0 | 0 | 109 |
| planet | 914 | 0 | 0 | 0 | 28.3/27.8/27.7 | 27.9/27.7 | 27.9/27.9 | +0.2% | -0.2% | 0 | 0 | 0 | 0 | 137 |
| prawcore | 111 | 0 | 0 | 0 | 1.5/1.0/1.0 | 1.0/1.0 | 1.2/1.0 | +15.6% | +2.6% | 0 | 0 | 0 | 0 | 47 |
| python-tfe | 1181 | 0 | 0 | 0 | 6.6/6.1/6.3 | 6.3/6.2 | 6.4/6.3 | +0.4% | -1.6% | 0 | 0 | 0 | 0 | 301 |
| vyper | 3089 | 0 | 0 | 0 | 11.8/10.3/10.4 | 10.4/10.4 | 10.8/10.7 | +3.1% | -0.0% | 0 | 0 | 0 | 0 | 329 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| cryptography | project | crash | 2 |
| cryptography | project | unsendable | 6 |
| docker-py | project | unsendable | 1 |
| keystoneauth | project | changed | 2 |
| operator | dependency | changed | 1 |
| operator | dependency | unsendable | 1 |
| operator | project | crash | 6 |
| pdm | project | changed | 1 |
| pdm | project | crash | 1 |
| pdm | project | unsendable | 1 |
| planet | dependency | changed | 2 |
| prawcore | project | crash | 17 |
| python-tfe | dependency | changed | 1 |
| python-tfe | project | crash | 9 |
| vyper | project | unsendable | 1 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| cryptography | cryptography.exceptions.InternalError | project | crash/breaks 2, unsendable/replaced 2 |
| cryptography | cryptography.exceptions.UnsupportedAlgorithm | project | unsendable/replaced 20 |
| cryptography | cryptography.hazmat.bindings._rust.x509.VerificationError | project | unsendable/replaced 20 |
| cryptography | cryptography.x509.base.AttributeNotFound | project | unsendable/replaced 2 |
| cryptography | cryptography.x509.base.InvalidVersion | project | crash/breaks 3 |
| cryptography | cryptography.x509.extensions.DuplicateExtension | project | unsendable/replaced 5 |
| cryptography | cryptography.x509.extensions.ExtensionNotFound | project | unsendable/replaced 11 |
| docker-py | docker.errors.ContainerError | project | unsendable/replaced 3 |
| keystoneauth | keystoneauth1.exceptions.http.BadRequest | project | changed/changed 1 |
| keystoneauth | keystoneauth1.exceptions.http.HttpError | project | changed/changed 4 |
| operator | ops._main._Abort | project | crash/breaks 8 |
| operator | ops._private.harness.ActionFailed | project | crash/breaks 2 |
| operator | ops.hookcmds._utils.Error | project | crash/breaks 4 |
| operator | ops.model.MultiPushPullError | project | crash/breaks 3, ok/equal 5 |
| operator | ops.model.TooManyRelatedAppsError | project | crash/breaks 1 |
| operator | ops.pebble.APIError | project | crash/breaks 17 |
| operator | pydantic_core._pydantic_core.ValidationError | dependency | changed/changed 20 |
| operator | yaml.representer.RepresenterError | dependency | ok/equal 6, unsendable/replaced 1 |
| pdm | pdm.exceptions.CandidateInfoNotFound | project | changed/changed 6, unsendable/replaced 1 |
| pdm | pdm.formats.base.MetaConvertError | project | crash/breaks 13 |
| planet | planet_auth.storage_utils.InvalidDataException | dependency | changed/changed 1 |
| planet | pydantic_core._pydantic_core.ValidationError | dependency | changed/changed 8 |
| prawcore | prawcore.exceptions.BadJSON | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.BadRequest | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.Conflict | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.Forbidden | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.InsufficientScope | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.InvalidToken | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.NotFound | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.OAuthException | project | crash/breaks 4 |
| prawcore | prawcore.exceptions.Redirect | project | crash/breaks 2 |
| prawcore | prawcore.exceptions.RequestException | project | crash/breaks 4 |
| prawcore | prawcore.exceptions.ResponseException | project | crash/breaks 3 |
| prawcore | prawcore.exceptions.ServerError | project | crash/breaks 6 |
| prawcore | prawcore.exceptions.SpecialError | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.TooLarge | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.TooManyRequests | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.URITooLong | project | crash/breaks 1 |
| prawcore | prawcore.exceptions.UnavailableForLegalReasons | project | crash/breaks 1 |
| python-tfe | pydantic_core._pydantic_core.ValidationError | dependency | changed/changed 18 |
| python-tfe | pytfe.errors.InvalidNameError | project | crash/breaks 3 |
| python-tfe | pytfe.errors.InvalidSSHKeyIDError | project | crash/breaks 3 |
| python-tfe | pytfe.errors.RequiredAgentPoolIDError | project | crash/breaks 1 |
| python-tfe | src.pytfe.errors.InvalidSSHKeyIDError | project | crash/breaks 1 |
| python-tfe | src.pytfe.errors.InvalidWorkspaceValueError | project | crash/breaks 1 |
| python-tfe | src.pytfe.errors.MissingTagBindingIdentifierError | project | crash/breaks 1 |
| python-tfe | src.pytfe.errors.MissingTagIdentifierError | project | crash/breaks 2 |
| python-tfe | src.pytfe.errors.RequiredSSHKeyIDError | project | crash/breaks 1 |
| python-tfe | src.pytfe.errors.WorkspaceMinimumLimitError | project | crash/breaks 1 |
| vyper | vyper.exceptions.UndeclaredDefinition | project | unsendable/replaced 18 |
