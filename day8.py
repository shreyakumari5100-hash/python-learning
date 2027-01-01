#guessing game
import random

lottery=random.randint(1,100)
guess=int(input("enter your number:"))
counter =1
 
while guess != lottery:
    if guess < lottery:
        print("guess higher number:")
    else:
        print("guess lower number:")

    guess = int(input("enter your number:"))
    counter+=1

    print("congratsss you won a lottery")
    print("you took",counter,"attempts to win")