import re


def check_password_strength(password):
    """
    Evaluates the strength of a password based on:
    - Length (8+ chars = good, 12+ = strong)
    - Uppercase letters
    - Lowercase letters
    - Digits
    - Special characters
    
    Returns a dict with score, strength label, and feedback.
    """
    score = 0
    feedback = []

    # 1. Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append("Consider using 12+ characters for a stronger password.")
    else:
        feedback.append("Password is too short. Use at least 8 characters.")

    # 2. Uppercase letters
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z).")

    # 3. Lowercase letters
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z).")

    # 4. Digits
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Add at least one digit (0-9).")

    # 5. Special characters
    if re.search(r'[!@#$%^&*(),.?":{}|<>_\-\[\]/\\\'`~+=;]', password):
        score += 2
    else:
        feedback.append("Add special characters (e.g., !@#$%^&*).")

    # Determine strength label
    if score >= 6:
        strength = "Strong 💪"
    elif score >= 4:
        strength = "Moderate ⚠️"
    elif score >= 2:
        strength = "Weak ❌"
    else:
        strength = "Very Weak 🚨"

    return {
        "password": password,
        "score": score,
        "max_score": 7,
        "strength": strength,
        "feedback": feedback if feedback else ["Great password! No improvements needed."]
    }


def display_result(result):
    print("\n" + "=" * 45)
    print(f"  Password : {result['password']}")
    print(f"  Strength : {result['strength']}")
    print(f"  Score    : {result['score']} / {result['max_score']}")
    print("-" * 45)
    print("  Feedback:")
    for tip in result["feedback"]:
        print(f"    • {tip}")
    print("=" * 45 + "\n")


def main():
    print("\n🔐 Password Strength Checker")
    print("=" * 45)
    print("Type 'quit' to exit.\n")

    while True:
        password = input("Enter a password to check: ").strip()
        if password.lower() == "quit":
            print("Goodbye! Stay secure. 🔒")
            break
        if not password:
            print("⚠️  Please enter a password.\n")
            continue
        result = check_password_strength(password)
        display_result(result)


if __name__ == "__main__":
    main()
