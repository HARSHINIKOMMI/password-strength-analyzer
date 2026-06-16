import re
import hashlib

common_passwords = [
    "password",
    "password123",
    "123456",
    "qwerty",
    "admin"
]

old_password_hashes = []

def password_strength(password):

    score = 0
    feedback = []

    # Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    # Special Characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    # Common Password Check
    if password.lower() in common_passwords:
        feedback.append("Avoid common passwords.")
        score -= 2

    # Repeated Characters Check
    if re.search(r"(.)\1{2,}", password):
        feedback.append("Avoid repeated characters.")
        score -= 1

    # Strength Rating
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    elif score <= 6:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, feedback


def check_password_reuse(password):
    password_hash = hashlib.sha256(password.encode()).hexdigest()

    if password_hash in old_password_hashes:
        return True

    old_password_hashes.append(password_hash)
    return False


password = input("Enter Password: ")

if check_password_reuse(password):
    print("Password has been used before.")
else:
    strength, feedback = password_strength(password)

    print(f"\nStrength: {strength}")

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print("-", item)
