def get_grade(percentage: float) -> tuple[str, str]:
    if percentage < 0 or percentage > 100:
        raise ValueError("Percentage must be between 0 and 100.")
    if percentage >= 85:
        return "A", "Distinction"
    if percentage >= 70:
        return "B", "Good"
    if percentage >= 50:
        return "C", "Pass"
    return "F", "Fail"


def main() -> None:
    raw = input("Enter percentage (0-100): ").strip()
    try:
        pct = float(raw)
        grade, status = get_grade(pct)
        print(f"Score: {pct:.2f}% | Grade: {grade} | Status: {status}")
    except ValueError as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()