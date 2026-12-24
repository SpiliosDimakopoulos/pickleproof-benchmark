# ordersync

Imports orders from several shops in parallel, one worker process per shop.

## Known problems

- When the payment service rejects an order, the whole import stops with `BrokenProcessPool`. The cause is
  `PaymentRejected`. We cannot change its arguments before 3.0.
- `ParseError` (an order line that cannot be read) stops the import the same way.

## Tests

    pip install -e ".[test]"
    pytest

## Exceptions and worker processes

CI fails if a new exception class cannot get back from a worker process. Run the same check locally:

    pip install -e ".[test]"
    pip install pickleproof==0.2.0
    pickleproof ordersync --strict --baseline pickleproof.txt

`pickleproof.txt` lists the failures we already had, which do not count. Delete a line once its class is
fixed. With `--strict` the check also fails (exit 2) if a module cannot be imported or a class cannot be
checked. After updating pickleproof, write the file again and review what it adds:

    pickleproof ordersync --strict --write-baseline pickleproof.txt
