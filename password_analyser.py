"""
Password Strength Analyser
--------------------------
Evaluates password strength based on length, character variety,
and common pattern detection. Provides a rating and feedback.
"""

import re


COMMON_PASSWORDS = [
    "password", "123456", "123456789", "qwerty", "abc123",
    "password1", "iloveyou", "admin", "welcome", "monkey",
    "dragon", "master", "letmein", "sunshine", "princess"
]


def analyse_password(password: str) -> dict:
    """
    Analyse a password and return a score, rating, and feedback.

    Args:
        password (str): The password to analyse.

    Returns:
        dict: Contains 'score', 'rating', and 'feedback' list.
    """
    feedback = []
    score = 0

    # Check if password is in common list
    if password.lower() in COMMON_PASSWORDS:
        return {
            "score": 0,
            "rating": "Very Weak",
            "feedback": ["This is one of the most commonly used passwords. Change it immediately."]
        }

    # Length checks
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if len(password) >= 12:
        score += 1
    elif len(password) >= 8:
        feedback.append("Consider using 12 or more characters for better security.")

    if len(password) >= 16:
        score += 1

    # Uppercase letters
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # Lowercase letters
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # Digits
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    # Special characters
    if re.search(r'[!@#$%^&*()_+\-=\[\]{};\'\\:"|,.<>\/?]', password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g. !, @, #, $).")

    # Repeated characters check
    if re.search(r'(.)\1{2,}', password):
        score -= 1
        feedback.append("Avoid repeating the same character multiple times in a row.")

    # Sequential patterns
    if re.search(r'(012|123|234|345|456|567|678|789|890|abc|bcd|cde|def)', password.lower()):
        score -= 1
        feedback.append("Avoid sequential patterns like '123' or 'abc'.")

    # Determine rating
    if score <= 1:
        rating = "Very Weak"
    elif score <= 3:
        rating = "Weak"
    elif score <= 5:
        rating = "Moderate"
    elif score <= 7:
        rating = "Strong"
    else:
        rating = "Very Strong"

    if not feedback:
        feedback.append("Great password! No obvious weaknesses detected.")

    return {
        "score": max(score, 0),
        "rating": rating,
        "feedback": feedback
    }


def run():
    """Run the Password Strength Analyser interactively."""
    print("\n" + "=" * 50)
    print("       PASSWORD STRENGTH ANALYSER")
    print("=" * 50)

    while True:
        password = input("\nEnter a password to analyse (or 'q' to quit): ").strip()

        if password.lower() == 'q':
            print("Returning to main menu...\n")
            break

        if not password:
            print("Please enter a password.")
            continue

        result = analyse_password(password)

        print(f"\n  Rating : {result['rating']}")
        print(f"  Score  : {result['score']}/8")
        print("\n  Feedback:")
        for item in result['feedback']:
            print(f"    - {item}")
        print()
