import random, time

class QuizApp:
    def __init__(self):
        self.score = 0
        self.levels = {
            "easy": [
                ("2 + 2 = ?", ["A.3","B.4","C.5","D.6"], "B"),
                ("Capital of Nigeria?", ["A.Lagos","B.Abuja","C.Kano","D.Jos"], "B")
            ],
            "medium": [
                ("10 * 5 = ?", ["A.15","B.30","C.50","D.60"], "C"),
                ("25 / 5 = ?", ["A.3","B.4","C.5","D.6"], "C")
            ],
            "hard": [
                ("12 * 12 = ?", ["A.124","B.140","C.144","D.150"], "C"),
                ("Square root of 81?", ["A.7","B.8","C.9","D.10"], "C")
            ]
        }

    def start(self):
        level = input("Choose level (easy/medium/hard): ").lower()
        if level not in self.levels:
            level = "easy"

        questions = self.levels[level]
        random.shuffle(questions)

        for q, options, ans in questions:
            print("\n" + q)
            for op in options:
                print(op)

            start = time.time()
            user = input("Answer (A-D) in 10s: ").upper()

            if time.time() - start > 10:
                print("Time up! Correct:", ans)
            elif user == ans:
                print("Correct!")
                self.score += 1
            else:
                print("Wrong! Correct:", ans)

        print(f"\nFinal Score: {self.score}/{len(questions)}")

quiz = QuizApp()
quiz.start()