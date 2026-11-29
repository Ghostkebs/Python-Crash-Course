#           PYTHON QUIZ GAME


questions = ("How many Batman variants are there in the marvel universe starting 2000 onwards? ", 
             "Which planet is the hottest in the solar system? ",
             "Which gas do humans use to breathe? ",
             "Who's the best player in the world? ",
             "Who's the greatest superhero ?(I know its a tuff choice)")

options = (("A. 5","B. 7 ", "C. 4 ","D. 3 "),
           ("A. Mercury","B. Venus", "C. Earth ","D. Lana Rhoades"),
           ("A. oxygen","B. Nitrogen ", "C. Carbon-dioxide ","D. rare gases "),
           ("A. Messi","B. Ronaldo ", "C. Pele ","D. Maradona"),
           ("A. Homelander","B. A-Train", "C. Superman ","D. Batman"))

guesses = []
answers = ("D", "B", "A", "A","A")
question_num = 0
score = 0

for question in questions:
    print(question)
    print("-------------------------")
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A,B,C,D)").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer.")

    question_num +=1

print("-------------------")
print("     RESULTS       ")
print("-------------------")

print("answers: ", end="")
for answer in answers:
        print(answer , end =" ")
print()

print("guesses: ",end="")
for guess in guesses:
        print(guess, end =" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is {score}%")

        