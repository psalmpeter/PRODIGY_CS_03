import re

def assess_password_strength(password):
    # Criteria definitions
    length_criteria = len(password) >= 8
    upper_criteria = re.search(r'[A-Z]', password) is not None
    lower_criteria = re.search(r'[a-z]', password) is not None
    digit_criteria = re.search(r'\d', password) is not None
    special_criteria = re.search(r'[!@#$%^&*(),.?":{}|<>]', password) is not None

    # Calculate score
    criteria_met = [length_criteria, upper_criteria, lower_criteria, digit_criteria, special_criteria]
    score = sum(criteria_met)

    # Feedback logic
    feedback = []
    if not length_criteria:
        feedback.append("Increase length to at least 8 characters.")
    if not upper_criteria:
        feedback.append("Add at least one uppercase letter.")
    if not lower_criteria:
        feedback.append("Add at least one lowercase letter.")
    if not digit_criteria:
        feedback.append("Include at least one number.")
    if not special_criteria:
        feedback.append("Include at least one special character (e.g., @, #, $).")

    # Strength Rating
    if score <= 2:
        strength = "Weak 🔴"
    elif score <= 4:
        strength = "Moderate 🟡"
    else:
        strength = "Strong 🟢"

    return {
        "strength": strength,
        "score": f"{score}/5",
        "suggestions": feedback if feedback else ["Password looks great!"]
    }

# Interactive Test
user_input = input("Enter a password: ")
result = assess_password_strength(user_input)

print(f"\n--- Result ---")
print(f"Strength: {result['strength']}")
print(f"Score: {result['score']}")
print(f"Suggestions: {', '.join(result['suggestions'])}")