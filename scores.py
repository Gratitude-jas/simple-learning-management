import json

def view_scores():
    with open("data/scores.json") as f:
        scores = json.load(f)

    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    print("\n📈 Student Scores (High to Low):")
    for student, score in sorted_scores:
        print(f"{student}: {score}")
