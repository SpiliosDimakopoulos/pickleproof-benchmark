# ordersync

Imports orders from several shops in parallel, one worker process per shop.

## Known problems

- When the payment service rejects an order, the whole import stops with `BrokenProcessPool`. The cause is
  `PaymentRejected`. We cannot change its arguments before 3.0.

## Tests

    pip install -e ".[test]"
    pytest

## Exceptions and worker processes

CI fails on a new exception class that cannot get back from a worker process. The same check locally:

    pip install pickleproof==0.1.1
    pickleproof ordersync --strict --baseline pickleproof.txt

`pickleproof.txt` lists the classes that already failed. Delete a line once its class is fixed.
