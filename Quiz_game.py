# Simple Quiz Game in Python

def quiz_game():
    print("Welcome to the Quiz Game!")
    print("-------------------------")

    score = 0

    # Questions and answers
    questions = [
        {
            "question": "1. What is the capital of India?",
            "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
            "answer": "B"
        },
        {
            "question": "2. Which language is used for AI and ML?",
            "options": ["A. Python", "B. Java", "C. C++", "D. HTML"],
            "answer": "A"
        },
        {
            "question": "3. What does CPU stand for?",
            "options": ["A. Central Process Unit", "B. Central Processing Unit", "C. Computer Processing Unit", "D. Control Processing Unit"],
            "answer": "B"
        },
        {
            "question": "4. Who is known as the father of computers?",
            "options": ["A. Alan Turing", "B. Charles Babbage", "C. Bill Gates", "D. Steve Jobs"],
            "answer": "B"
        },
        {
            "question": "5. Which one is a programming language?",
            "options": ["A. HTTP", "B. HTML", "C. Python", "D. URL"],
            "answer": "C"
        }
    ]

    # Loop through questions
    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)

        user_answer = input("Enter your answer (A/B/C/D): ").upper()

        if user_answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong! Correct answer is:", q["answer"])

    # Final Score
    print("\nQuiz Finished!")
    print("Your score is:", score, "/", len(questions))

    # Performance message
    if score == 5:
        print("Excellent! 🎉")
    elif score >= 3:
        print("Good Job 👍")
    else:
        print("Keep Practicing 💪")

# Run the game
quiz_game()
