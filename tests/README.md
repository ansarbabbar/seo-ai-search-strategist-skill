# V3 unit tests

Run the standard-library test suite from the package root:

```bash
python -m unittest discover -s tests -v
```

These tests validate parsing/normalization helpers using synthetic fixtures. They do not make network requests, authenticate bots, validate platform policy, or certify production readiness.
