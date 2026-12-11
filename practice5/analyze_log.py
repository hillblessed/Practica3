import argparse
from pathlib import Path


def count_levels(path):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    with path.open(encoding="utf-8") as log:
        for line in log:
            fields = line.split(maxsplit=1)
            if fields and fields[0] in counts:
                counts[fields[0]] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description="Подсчёт записей журнала")
    parser.add_argument("log", type=Path, help="Путь к файлу журнала")
    args = parser.parse_args()

    try:
        counts = count_levels(args.log)
    except FileNotFoundError:
        parser.exit(1, f"Файл журнала не найден: {args.log}\n")

    for level, count in counts.items():
        print(f"{level}: {count}")


if __name__ == "__main__":
    main()