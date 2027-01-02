# 2027-01-python-basics/variables_demo.py

# 1. Core data types
week_number: int = 1
gpa_estimate: float = 3.65
repo_name: str = "AI-ML-Data-Engineering"
is_completed: bool = False

print("--- Core Data Types ---")
items = [
    ("week_number", week_number),
    ("gpa_estimate", gpa_estimate),
    ("repo_name", repo_name),
    ("is_completed", is_completed),
]
for name, value in items:
    print(f"{name}: {value!r} -> {type(value).__name__}")

# 2. Type casting
raw_score: str = "88"
score_int: int = int(raw_score)
score_float: float = float(raw_score)

raw_flag: str = "true"
flag_bool: bool = raw_flag.strip().lower() in {"1", "true", "yes"}

print("\n--- Type Casting ---")
print("int('88'):", score_int, type(score_int).__name__)
print("float('88'):", score_float, type(score_float).__name__)
print("bool('true'):", flag_bool, type(flag_bool).__name__)

# 3. Common gotchas
print("\n--- Gotchas ---")
print("int(3.9) truncates (no rounding):", int(3.9))
print("bool('false') is True (non-empty string):", bool("false"))
print("1 + True == 2:", 1 + True)

# 4. Safe parsing helper
def parse_int(text: str, default: int = 0) -> int:
    try:
        return int(text.strip())
    except (ValueError, AttributeError, TypeError):
        return default

print("\n--- Safe Parsing ---")
print("parse_int(' 42 '):", parse_int(" 42 "))
print("parse_int('abc'):", parse_int("abc"))
print("parse_int(None):", parse_int(None))
