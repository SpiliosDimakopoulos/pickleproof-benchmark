# ordersync

Imports orders from several shops in parallel, one worker process per shop.

## Known problems

- When the payment service rejects an order, the whole import stops with `BrokenProcessPool`. The cause is
  `PaymentRejected`. We cannot change its arguments before 3.0.

## Tests

    pip install -e ".[test]"
    pytest

## Exceptions and worker processes

CI fails when a new exception class cannot get back from a worker process. To run the same check:

    pip install pickleproof==0.2.0
    pickleproof ordersync --strict --baseline pickleproof.txt

`pickleproof.txt` lists the classes that already fail. Delete a class's line when it is fixed. When you
update pickleproof, write the file again with `--write-baseline pickleproof.txt` in place of `--baseline`,
and read the diff, because that also allows every class that fails at that moment.
