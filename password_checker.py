import re

def check_password_strength(password):
    length_error = len(password) < 8
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    digit_error = re.search(r"[0-9]", password) is None
    special_char_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    # Strength logic
    errors = [length_error, uppercase_error, lowercase_error, digit_error, special_char_error]
    passed_criteria = errors.count(False)

    if passed_criteria == 5:
        strength = "Strong 💪"
    elif 3 <= passed_criteria < 5:
        strength = "Moderate ⚠️"
    else:
        strength = "Weak ❌"

    return strength, {
        "Length >= 8": not length_error,
        "Uppercase": not uppercase_error,
        "Lowercase": not lowercase_error,
        "Digit": not digit_error,
        "Special Char": not special_char_error
    }


def main():
    print("🔐 Password Complexity Checker")
    password = input("Enter your password: ")
    strength, details = check_password_strength(password)

    print("\nPassword Strength:", strength)
    print("\nCriteria:")
    for criteria, passed in details.items():
        print(f"- {criteria}: {'✔️' if passed else '❌'}")


if __name__ == "__main__":
    main()
