import re

def check_password(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Include at least one number.")

    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        score += 1
    else:
        suggestions.append("Include at least one special character.")

    if len(password) >= 12:
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


def main():
    print("=" * 45)
    print("        PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    while True:
        password = input("\nEnter your password: ")

        strength, suggestions = check_password(password)

        print("\nPassword Strength :", strength)

        if suggestions:
            print("\nSuggestions to Improve:")
            for suggestion in suggestions:
                print("-", suggestion)
        else:
            print("\nExcellent! Your password is highly secure.")

        choice = input("\nCheck another password? (y/n): ").lower()

        if choice != "y":
            print("\nThank you for using Password Strength Checker.")
            break


if __name__ == "__main__":
    main()