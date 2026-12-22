import sys


def main() -> None:
    total = 0
    for token in sys.stdin.buffer.read().split():
        value = int(token)
        if value % 2 == 0:
            total += value * value
    sys.stdout.write(str(total))


if __name__ == "__main__":
    main()