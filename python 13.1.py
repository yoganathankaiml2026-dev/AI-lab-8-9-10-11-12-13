
import re

study_materials = [
    {
        "Topic": "Python",
        "Concept": "Functions",
        "Explanation": "Functions are reusable blocks of code used to perform a specific task.",
        "Keywords": "function def reusable code",
        "Quiz_Question": "Which keyword is used to define a function in Python?",
        "Difficulty": "Easy",
        "Answer": "def"
    },
    {
        "Topic": "Python",
        "Concept": "Lists",
        "Explanation": "A list is an ordered and changeable collection of elements in Python.",
        "Keywords": "list collection elements ordered",
        "Quiz_Question": "Which brackets are used to create a list?",
        "Difficulty": "Easy",
        "Answer": "Square brackets []"
    },
    {
        "Topic": "Artificial Intelligence",
        "Concept": "Machine Learning",
        "Explanation": "Machine Learning enables computers to learn patterns from data.",
        "Keywords": "machine learning data patterns training",
        "Quiz_Question": "What does Machine Learning learn from?",
        "Difficulty": "Medium",
        "Answer": "Data"
    },
    {
        "Topic": "Artificial Intelligence",
        "Concept": "Neural Networks",
        "Explanation": "A neural network is a computational model inspired by connected neurons. It contains layers of nodes that learn patterns through training.",
        "Keywords": "neural network nodes neurons layers training",
        "Quiz_Question": "What are the basic units in a neural network commonly called?",
        "Difficulty": "Medium",
        "Answer": "Nodes or neurons"
    },
    {
        "Topic": "Data Science",
        "Concept": "Data Cleaning",
        "Explanation": "Data cleaning is the process of identifying and correcting missing, duplicate or incorrect data.",
        "Keywords": "data cleaning missing duplicate values",
        "Quiz_Question": "What is the process of correcting missing or duplicate data called?",
        "Difficulty": "Easy",
        "Answer": "Data cleaning"
    },
    {
        "Topic": "Data Science",
        "Concept": "Data Visualization",
        "Explanation": "Data visualization represents information using charts and graphs.",
        "Keywords": "data visualization charts graphs matplotlib",
        "Quiz_Question": "Which Python library is commonly used for plotting graphs?",
        "Difficulty": "Easy",
        "Answer": "Matplotlib"
    }
]


def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))


def retrieve_material(query):
    query_words = tokenize(query)
    scores = []

    for material in study_materials:
        searchable_text = " ".join([
            material["Topic"],
            material["Concept"],
            material["Explanation"],
            material["Keywords"]
        ])

        material_words = tokenize(searchable_text)

        score = len(query_words & material_words) / max(len(query_words), 1)
        scores.append(score)

    best_index = scores.index(max(scores))

    if scores[best_index] == 0:
        return None, 0

    return study_materials[best_index], scores[best_index]


def study_assistant(query):
    material, score = retrieve_material(query)

    if material is None:
        print("\nNo matching material found. Try another concept.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic       :", material["Topic"])
    print("Concept     :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")

    print("\n----- QUICK QUIZ -----")
    print("Question    :", material["Quiz_Question"])
    print("Difficulty  :", material["Difficulty"])
    print("Answer      :", material["Answer"])


print("----- AI POWERED STUDY ASSISTANT -----")

print("\nAvailable Concepts:")

for item in study_materials:
    print("-", item["Concept"])

query = input("\nEnter a topic or concept to study: ")

study_assistant(query)

print("\nStudy assistant session completed.")
print("Note: Matching uses keyword overlap, not a live Generative AI model.")
