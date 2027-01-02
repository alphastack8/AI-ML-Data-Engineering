def main() -> None:
    students: list[tuple[str, str]] = [
        ("Ali", "CS403"),
        ("Ayesha", "CS504"),
        ("Ali", "CS403"),  # duplicate entry
        ("Bilal", "PHY101"),
    ]

    unique_students = sorted({name for name, _ in students})
    courses = {course for _, course in students}
    upper_courses = [c.lower() for c in sorted(courses)]

    print("Unique students:", unique_students)
    print("Courses set:", sorted(courses))
    print("Normalized courses:", upper_courses)


if __name__ == "__main__":
    main()