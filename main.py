import os

LINE = (
    "I knocked Mom's glasses into the litter box at 8:40 because she "
    "called me chunky, and now she's signed the $412 vet bill without reading it."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(path, len(LINE))


if __name__ == "__main__":
    main()
