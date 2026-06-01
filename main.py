import argparse
from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("value", type=str)
    args = parser.parse_args()

    print(f"Hello! You provided the value: {args.value}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
