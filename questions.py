def add_question():
    import json
    question = input("Enter question: ")
    options = [input(f"Option {chr(65+i)}: ") for i in range(4)]
    answer = input("Correct option (A/B/C/D): ").upper()

    with open("data/questions.json") as f:
        questions = json.load(f)

    questions.append({
        "question": question,
        "options": [f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)],
        "answer": answer
    })

    with open("data/questions.json", "w") as f:
        json.dump(questions, f, indent=4)

    print("✅ Question added successfully.")
