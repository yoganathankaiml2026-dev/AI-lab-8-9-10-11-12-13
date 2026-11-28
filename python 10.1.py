def evaluate_prompt(prompt):
    text = prompt.lower()
    features = {
        "Role": any(word in text for word in ["act as", "you are"]),
        "Context": any(word in text for word in ["student", "manager", "college", "project", "report"]),
        "Clear task": any(word in text for word in ["explain", "draft", "review", "summarize", "compare"]),
        "Constraints": any(word in text for word in ["words", "bullet", "under", "three", "five"]),
        "Output format": any(word in text for word in ["table", "subject", "bullet points", "example"])
    }
    return sum(features.values()), features

weak_scores = []
improved_scores = []

print("----- PROMPT DESIGN AND EVALUATION -----")

while True:
    prompt_id = input("\nEnter Prompt ID (e.g., P106) or 0 to exit: ").strip()
    if prompt_id == "0":
        break
    task = input("Enter Task: ").strip()
    weak_prompt = input("Enter Weak Prompt: ").strip()
    improved_prompt = input("Enter Improved Prompt: ").strip()

    weak_score, _ = evaluate_prompt(weak_prompt)
    improved_score, features = evaluate_prompt(improved_prompt)
    weak_scores.append(weak_score)
    improved_scores.append(improved_score)

    print(f"\nPrompt ID: {prompt_id} | Task: {task}")
    print(f"Weak prompt score     : {weak_score}/5")
    print(f"Improved prompt score : {improved_score}/5")
    print("Satisfied features    :", ", ".join(k for k, v in features.items() if v) or "None")
    print("Evaluation            :", "Improved" if improved_score > weak_score else "Needs review")

if weak_scores:
    print("\n----- OVERALL SUMMARY -----")
    print("Average weak prompt score    :", round(sum(weak_scores) / len(weak_scores), 2))
    print("Average improved prompt score:", round(sum(improved_scores) / len(improved_scores), 2))

print("\nEvaluation completed. This is a rule-based prompt-quality checklist, not an LLM evaluation.")