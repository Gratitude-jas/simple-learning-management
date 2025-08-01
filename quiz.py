import json

def take_quiz(username):
    score = 0

    with open("data/questions.json") as f:
        questions = json.load(f)

    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}: {q['question']}")
        for opt in q['options']:
            print(opt)
        ans = input("Your answer (A/B/C/D): ").strip().upper()
        if ans == q['answer']:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer was {q['answer']}")

    print(f"\n🎯 Your Score: {score}/{len(questions)}")

    with open("data/scores.json") as f:
        scores = json.load(f)

    scores[username] = score

    with open("data/scores.json", "w") as f:
        json.dump(scores, f, indent=4)
