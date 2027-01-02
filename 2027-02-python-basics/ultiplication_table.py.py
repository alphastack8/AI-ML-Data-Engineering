def build_table(number: int, upto: int = 10) -> list[str]:
    return [f"{number} x {i} = {number * i}" for i in range(1, upto + 1)]


def main() -> None:
    while True:
        raw = input("Enter number for table (or 'q' to quit): ").strip().lower()
        if raw == "q":
            break
        try:
            num = int(raw)
        except ValueError:
            print("Enter a valid integer.")
            continue

        for idx, line in enumerate(build_table(num), start=1):
            print(f"{idx:2d}. {line}")


if __name__ == "__main__":
    main()