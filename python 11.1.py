positive_words = {"quick", "perfectly", "excellent", "helpful", "love", "early", "great"}
negative_words = {"poor", "dull", "stopped", "broken", "slow", "unavailable"}

def sentiment_demo(sentence):
    words = set(sentence.lower().replace(".", "").replace(",", "").split())
    score = len(words & positive_words) - len(words & negative_words)
    return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"

def construct_prompt(technique, role, task, text, ex_in="", ex_out=""):
    if technique == "Zero-Shot":
        return f"You are a {role}. {task}: {text}"
    if technique == "One-Shot":
        return (f"You are a {role}. {task}. Example: "
                f"{ex_in} -> {ex_out}. New input: {text}")
    if technique == "Few-Shot":
        return (f"You are a {role}. {task}. Examples: "
                "Excellent service -> Positive; Poor quality -> Negative. "
                f"New input: {text}")
    return f"Act as a {role}. {task}: {text}"

def get_response(task, text):
    if "sentiment" in task.lower():
        return sentiment_demo(text)
    elif "priority" in task.lower():
        return "High" if "unavailable" in text.lower() else "Low"
    else:
        return "Suggested rewrite: Please share the project file at your earliest convenience."

techniques = ["Zero-Shot", "One-Shot", "Few-Shot", "Role-Based"]

print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")

while True:
    print("\nPrompting Techniques:")
    for i, t in enumerate(techniques, 1):
        print(f"  {i}. {t}")
    print("  0. Exit")

    choice = input("Select a technique number: ").strip()
    if choice == "0":
        break
    if not choice.isdigit() or not (1 <= int(choice) <= len(techniques)):
        print("Invalid choice. Try again.")
        continue

    technique = techniques[int(choice) - 1]
    role = input("Enter Role (e.g., Sentiment analyst): ").strip()
    task = input("Enter Task (e.g., Classify review sentiment): ").strip()
    text = input("Enter Input Text: ").strip()

    ex_in = ex_out = ""
    if technique == "One-Shot":
        ex_in = input("Enter Example Input: ").strip()
        ex_out = input("Enter Example Output: ").strip()

    prompt = construct_prompt(technique, role, task, text, ex_in, ex_out)
    response = get_response(task, text)

    print(f"\nTechnique: {technique}")
    print("Constructed prompt:", prompt)
    print("Python demonstration response:", response)

    again = input("\nTry another? (y/n): ").strip().lower()
    if again != "y":
        break

print("\nDemonstration completed. Responses use predefined Python rules, not a live LLM.")