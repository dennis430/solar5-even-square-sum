import os


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "r", encoding="utf-8") as handle:
            tokens = handle.read().split()
        total = 0
        for token in tokens:
            value = int(token)
            if value % 2 == 0:
                total += value * value
        out_name = os.path.splitext(name)[0] + ".out"
        with open(os.path.join(out_dir, out_name), "w", encoding="utf-8") as handle:
            handle.write(str(total) + "\n")


if __name__ == "__main__":
    main()