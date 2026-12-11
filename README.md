# test
test

## Sample secrets scanner

`secrets_scanner.py` is a small, dependency-free example that scans files and
directories for a few common secret formats:

- AWS access key IDs
- GitHub tokens
- PEM private-key headers

Run it against the current directory or pass specific paths:

```sh
python3 secrets_scanner.py
python3 secrets_scanner.py src/config.py ./deploy
```

The scanner prints the file, line number, and finding type without printing
the matched value. It exits with status `1` when it finds a possible secret
and `0` otherwise. This illustrative regex-based example is not a replacement
for a dedicated secrets-scanning tool; it does not detect every secret and may
produce false positives.
