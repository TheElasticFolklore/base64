import argparse
import sys

BASE = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def encode(text):
    bits = ""
    encoded = ""

    for c in text:
        bits += f"{ord(c):08b}"

    padding = (3 - len(text) % 3) % 3

    for i in range(0, len(bits), 6):
        chunk = bits[i : i + 6]

        if len(chunk) < 6:
            chunk += "0" * (6 - len(chunk))

        encoded += BASE[int(chunk, 2)]

    return encoded + "=" * padding


def decode(text):
    bits = ""
    decoded = ""

    for c in text:
        if c not in ("=", " ", "\n", "\t"):
            bits += f"{BASE.index(c):06b}"

    for i in range(0, len(bits), 8):
        chunk = bits[i : i + 8]

        if len(chunk) < 8:
            continue

        decoded += chr(int(chunk, 2))

    return decoded


def main():
    parser = argparse.ArgumentParser(
        prog="b64",
        description="Encode or decode base64 using cli interface",
    )

    group = parser.add_mutually_exclusive_group(required=True)

    group.add_argument(
        "-e", "--encode", action="store_true", help="encode the given [text]"
    )
    group.add_argument(
        "-d", "--decode", action="store_true", help="decode the given [text]"
    )
    parser.add_argument("text", nargs="?", help="text to encode/decode")

    args = parser.parse_args()

    if args.text:
        data = args.text
    else:
        data = sys.stdin.read().strip()

    if args.decode:
        print(decode(data))
    elif args.encode:
        print(encode(data))


if __name__ == "__main__":
    main()
