def main() -> None:
    a, b = 17, 5
    print("--- Arithmetic ---")
    print("add:", a + b, "sub:", a - b, "mul:", a * b)
    print("true_div:", a / b, "floor_div:", a // b, "mod:", a % b, "pow:", a**2)

    print("\n--- Comparisons & Logical ---")
    score = 84
    has_lab_pass = True
    print("distinction:", score >= 80 and has_lab_pass)
    print("retry_needed:", score < 50 or not has_lab_pass)

    print("\n--- Strings & Slicing ---")
    course = "  cs403-database-systems  ".strip()
    print("upper:", course.upper())
    print("code:", course[:5])
    print("slug_parts:", course.split("-"))


if __name__ == "__main__":
    main()