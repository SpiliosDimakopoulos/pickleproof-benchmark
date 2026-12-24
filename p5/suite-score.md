# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 9 of 9 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 9 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +3.2% | pass |
| S2 | extra time of report, worst suite over 20 s | +5.1% | pass |
| S3 | suites with at least 10 exceptions checked | 9 | pass |
| S3 | false crash or cannot-be-sent | 0 of 107 (0.0%) | pass |
| S3 | missed real faults | 0 of 107 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 921 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 107 (0.0%) |
| all exceptions the pool could not answer | 0 of 921 (0.0%) |
| alarms hidden as a mock | 4 |
| of these, real in the pool | 4 |
| errors of the check itself | 0 |
| changed against equal, either way | 11 |
| not looked at: more than 20 in one process | 10751 |

Not run in all arms: none

Promise of `fail`: kept everywhere

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bitstring | 837 | 1 | 1 | 1 | 14.3/12.8/12.8 | 12.9/13.0 | 12.8/12.8 | +0.4% | +1.2% | 0 | 0 | 0 | 0 | 22 |
| eth-abi | 1206 | 0 | 0 | 0 | 29.6/31.8/30.7 | 32.3/29.3 | 33.2/31.4 | +5.1% | +0.2% | 0 | 0 | 0 | 0 | 141 |
| icalendar | 18738 | 0 | 0 | 0 | 61.6/60.6/60.0 | 60.1/60.0 | 62.4/62.7 | +3.3% | -0.9% | 0 | 0 | 0 | 0 | 101 |
| mongomock | 888 | 1 | 1 | 1 | 2.4/1.9/1.9 | 1.9/1.9 | 2.1/1.9 | +8.0% | +1.3% | 0 | 0 | 0 | 0 | 86 |
| pymodbus | 2771 | 1 | 1 | 1 | 116.9/116.7/116.2 | 116.7/116.3 | 116.9/115.3 | -0.5% | -0.1% | 0 | 0 | 0 | 0 | 138 |
| pyrsistent | 638 | 0 | 0 | 0 | 4.4/3.8/3.9 | 3.9/3.9 | 4.0/4.0 | +3.2% | -0.0% | 0 | 0 | 0 | 0 | 70 |
| wtforms | 562 | 1 | 1 | 1 | 1.5/1.1/1.1 | 1.1/1.1 | 1.3/1.1 | +11.7% | -0.0% | 0 | 0 | 0 | 0 | 37 |
| xmlschema | 1542 | 0 | 0 | 0 | 430.9/429.8/430.1 | 427.4/428.1 | 431.7/434.5 | +0.7% | -0.5% | 0 | 0 | 0 | 0 | 274 |
| zeep | 493 | 0 | 0 | 0 | 3.1/2.5/2.6 | 2.6/2.6 | 2.7/2.6 | +2.9% | -0.0% | 0 | 0 | 0 | 0 | 52 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| pymodbus | project | changed | 6 |
| pyrsistent | dependency | changed | 1 |
| pyrsistent | project | changed | 1 |
| pyrsistent | project | crash | 3 |
| pyrsistent | project | unsendable | 3 |
| xmlschema | dependency | changed | 3 |
| xmlschema | project | crash | 3 |
| xmlschema | project | unsendable | 5 |
| zeep | project | changed | 1 |
| zeep | project | crash | 2 |
| zeep | project | unsendable | 2 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| pymodbus | pymodbus.exceptions.ConnectionException | project | changed/changed 28 |
| pymodbus | pymodbus.exceptions.MessageRegisterException | project | changed/changed 1 |
| pymodbus | pymodbus.exceptions.ModbusIOException | project | changed/changed 64 |
| pymodbus | pymodbus.exceptions.NoSuchIdException | project | changed/changed 6 |
| pymodbus | pymodbus.exceptions.NotImplementedException | project | changed/changed 1 |
| pymodbus | pymodbus.exceptions.ParameterException | project | changed/changed 15 |
| pyrsistent | hypothesis.errors.StopTest | dependency | changed/changed 7 |
| pyrsistent | pyrsistent._checked_types.CheckedKeyTypeError | project | crash/breaks 1, unsendable/replaced 2 |
| pyrsistent | pyrsistent._checked_types.CheckedValueTypeError | project | crash/breaks 7, unsendable/replaced 8 |
| pyrsistent | pyrsistent._checked_types.InvariantException | project | changed/changed 13, ok/equal 7 |
| pyrsistent | pyrsistent._field_common.PTypeError | project | crash/breaks 3, unsendable/replaced 2 |
| xmlschema | elementpath.exceptions.ElementPathSyntaxError | dependency | changed/changed 2, ok/equal 2 |
| xmlschema | jinja2.exceptions.TemplateSyntaxError | dependency | changed/changed 12 |
| xmlschema | jinja2.exceptions.TemplatesNotFound | dependency | changed/changed 4 |
| xmlschema | xmlschema.validators.exceptions.XMLSchemaChildrenValidationError | project | crash/breaks 18, unsendable/replaced 2 |
| xmlschema | xmlschema.validators.exceptions.XMLSchemaDecodeError | project | crash/breaks 20 |
| xmlschema | xmlschema.validators.exceptions.XMLSchemaEncodeError | project | crash/breaks 18, unsendable/replaced 2 |
| xmlschema | xmlschema.validators.exceptions.XMLSchemaModelDepthError | project | unsendable/replaced 3 |
| xmlschema | xmlschema.validators.exceptions.XMLSchemaModelError | project | ok/changed 4, ok/equal 7, unsendable/replaced 1 |
| xmlschema | xmlschema.validators.exceptions.XMLSchemaParseError | project | ok/changed 4, ok/equal 15, unsendable/replaced 1 |
| xmlschema | xmlschema.validators.exceptions.XMLSchemaValidationError | project | ok/changed 3, ok/equal 17 |
| zeep | zeep.exceptions.DTDForbidden | project | crash/breaks 2 |
| zeep | zeep.exceptions.EntitiesForbidden | project | crash/breaks 2 |
| zeep | zeep.exceptions.ExternalReferenceForbidden | project | changed/changed 2 |
| zeep | zeep.exceptions.Fault | project | unsendable/replaced 6 |
| zeep | zeep.exceptions.LookupError | project | unsendable/replaced 9 |
