import random

print ("Hello and welcome to my number guessing game")
usernum = random.randint(1, 101)
while True:
    guess = int (input ("Enter your guess between 1-100:- "))
    if guess ==   usernum:
        print ("Correct")
        break       
    elif guess >= usernum:
        print("Guess a smaller number")
    elif guess<=usernum:
        print ("guess a bigger number")
