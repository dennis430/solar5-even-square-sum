import sys


def main() -> None:
    # The brief gives one line of space-separated integers; read that line and stop.
    tokens = sys.stdin.buffer.readline().split()
    total = 0
    for token in tokens:
        value = int(token)
        if value % 2 == 0:
            total += value * value
    sys.stdout.write(str(total))


if __name__ == "__main__":
    main()