import argparse
import base64
import binascii
import hashlib

def inspect(value):
    raw = base64.b64decode(value, validate=True)
    return {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

def main():
    parser = argparse.ArgumentParser(description="Validate Base64 and inspect decoded data safely.")
    parser.add_argument("value", nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        assert inspect("aGVsbG8=")["bytes"] == 5
        print("self-test: OK")
        return
    if not args.value:
        parser.error("provide Base64 text")
    try:
        print(inspect(args.value))
    except (binascii.Error, ValueError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
