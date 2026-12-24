# ordersync

Imports orders from several shops in parallel, one worker process per shop.

## Known problems

- When the payment service rejects an order, the whole import stops with `BrokenProcessPool`. The cause is
  `PaymentRejected`. We cannot change its arguments before 3.0.

## Tests

    pip install -e ".[test]"
    pytest

## Exceptions in worker processes

CI fails when a new exception class cannot get back from a worker process. The classes that already fail are
listed in `pickleproof.txt` (`PaymentRejected` and `ParseError`). Delete a class's line when you fix it, and write
the file again when you update pickleproof:

    pip install pickleproof==0.1.0
    pickleproof ordersync --baseline pickleproof.txt
    pickleproof ordersync --write-baseline pickleproof.txt

The last command allows every failure there is today, so read its diff before you commit it.
