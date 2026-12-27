# Code Assist certification fixture

A small synthetic order-pricing library (`src/shop`) with standard-library tests.
`ci/check.py` runs the tests and annotates each failure on the source line that raised it.

The `certification` workflow runs both suites on every push; `certification-tests` is the required check on `main`.
