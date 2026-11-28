templates = {
"CSV Data Analysis": '''import pandas as pd
def column_average(filename, column):
    data = pd.read_csv(filename)
    if column not in data.columns:
        raise ValueError("Column not found")
    values = pd.to_numeric(data[column], errors="coerce").dropna()
    if values.empty:
        raise ValueError("No numeric values available")
    return round(values.mean(), 2)
''',
"Temperature Conversion": '''def celsius_to_fahrenheit(celsius):
    if not isinstance(celsius, (int, float)):
        raise TypeError("Temperature must be numeric")
    return round((celsius * 9 / 5) + 32, 2)
''',
"Password Validation": '''def check_password(password):
    checks = {
        "Minimum 8 characters": len(password) >= 8,
        "Uppercase": any(c.isupper() for c in password),
        "Lowercase": any(c.islower() for c in password),
        "Digit": any(c.isdigit() for c in password),
        "Special character": any(not c.isalnum() for c in password)
    }
    for rule, passed in checks.items():
        print(rule, ":", "Pass" if passed else "Fail")
    return all(checks.values())
''',
"List Statistics": '''def list_statistics(values):
    if not values:
        raise ValueError("List cannot be empty")
    return {"minimum": min(values), "maximum": max(values),
            "range": max(values) - min(values)}
''',
"Text Analysis": '''import string
def analyze_text(text):
    cleaned = text.translate(str.maketrans("", "", string.punctuation)).lower()
    words = cleaned.split()
    return {"total_words": len(words), "unique_words": len(set(words))}
'''
}

topics = list(templates.keys())

print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")

while True:
    print("\nAvailable topics:")
    for i, t in enumerate(topics, 1):
        print(f"  {i}. {t}")
    print("  0. Exit")

    choice = input("Select a topic number: ").strip()
    if choice == "0":
        break
    if not choice.isdigit() or not (1 <= int(choice) <= len(topics)):
        print("Invalid choice. Try again.")
        continue

    topic = topics[int(choice) - 1]
    task_id = input("Enter Task ID (e.g., G106): ").strip()
    description = input("Enter Task Description: ").strip()
    audience = input("Enter Audience (e.g., Beginner Python student): ").strip()
    requirements = input("Enter Requirements: ").strip()

    print(f"\nTask ID: {task_id} | Topic: {topic}")
    print(f"Topic: {topic}")
    print(f"Audience: {audience}")
    print(f"Task: {description}")
    print(f"Requirements: {requirements}")
    print("Approach: validate inputs, process data and present a clear result.")

    print("\n--- Generated Python Code ---")
    print(templates[topic])

    again = input("Generate another? (y/n): ").strip().lower()
    if again != "y":
        break

print("\nTemplate-based generation completed. No external LLM is called.")