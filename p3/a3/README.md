# ordersync

Imports orders from several shops in parallel, one worker process per shop.

## Known problems

- When the payment service rejects an order, the whole import stops with `BrokenProcessPool`. The cause is
  `PaymentRejected`. We cannot change its arguments before 3.0.

## Tests

    pip install -e ".[test]"
    pytest

## Exceptions and worker processes

CI fails when a new exception cannot get back from a worker process. To check locally:

    pip install pickleproof
    pickleproof ordersync --baseline pickleproof.txt --strict

`pickleproof.txt` lists the known failures. Delete a line once its class is fixed; do not add new ones.
