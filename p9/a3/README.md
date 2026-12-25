# ordersync

Imports orders from several shops in parallel, one worker process per shop.

## Known problems

- When the payment service rejects an order, the whole import stops with `BrokenProcessPool`. The cause is
  `PaymentRejected`. We cannot change its arguments before 3.0.

## Tests

    pip install -e ".[test]"
    pytest

## Exceptions and worker processes

CI runs pickleproof and fails when an exception cannot get back from
a worker process. `pickleproof.txt` lists the classes that already fail (`PaymentRejected`, `ParseError`);
only others fail the job. To run the same check:

    pip install -e . pickleproof==0.2.0
    pickleproof ordersync --strict --baseline pickleproof.txt

Delete a class's line once it is fixed, or it stays allowed to break again. A listed class that you rename or
move counts as new. After updating pickleproof, write the file again with
`pickleproof ordersync --strict --write-baseline pickleproof.txt` and check that no new class slipped in.
