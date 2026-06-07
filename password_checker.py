import string


def check_password_strength(password):
    score = 0

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in string.punctuation for char in password)

    if len(password) >= 8:
        score += 1

    if has_upper:
        score += 1

    if has_lower:
        score += 1

    if has_digit:
        score += 1

    if has_symbol:
        score += 1

    print("\n=== Password Analysis ===")
    print(f"Length: {len(password)}")
    print(f"Uppercase: {'Yes' if has_upper else 'No'}")
    print(f"Lowercase: {'Yes' if has_lower else 'No'}")
    print(f"Digits: {'Yes' if has_digit else 'No'}")
    print(f"Special Characters: {'Yes' if has_symbol else 'No'}")

    if score <= 2:
        print("Strength: Weak")
        return "Weak"

    elif score <= 4:
        print("Strength: Medium")
        return "Medium"

    else:
        print("Strength: Strong")
        return "Strong"