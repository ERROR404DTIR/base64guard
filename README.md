# Base64Guard

Validate Base64 input before handing it to another tool. Base64Guard checks the alphabet and padding, then reports decoded byte length and SHA-256 without printing or writing decoded content.

![Validation flow](assets/activity.svg)

## Requirements
Python 3.9+; standard library only.

## Usage
```bash
python3 main.py 'aGVsbG8='
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

The example decodes to 5 bytes. Invalid input returns a clear command-line error. Avoid passing secrets as command-line arguments on shared systems because process arguments may be observable.

## Project layout
- `main.py` — validation and digest CLI
- `tests/` — unit tests
- `assets/activity.svg` — animated workflow illustration
- `.github/workflows/test.yml` — automated tests

## License
MIT.
