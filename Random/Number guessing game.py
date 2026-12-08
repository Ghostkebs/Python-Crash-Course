# Python Number Guessing Game

import random

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num)
guesses = 0

is_running = True

print("Number Guessing Game")
print(f"Select a number between {lowest_num} and {highest_num}")


while is_running:
    guess = input("Enter a number! ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess > highest_num or guess < lowest_num:
             print("Out of range!")
        elif guess > answer:
             print("Too high!")
        elif guess < answer:
             print("Too Low")
        else:
             print("CORRECT")
             print(f"Number of guesses taken {guesses}")
             is_running = False
    else:
        print("Invalid Guess.") 
        print(f"Please select a number between {lowest_num} and {highest_num}")
    
