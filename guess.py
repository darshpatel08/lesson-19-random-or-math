import random
computer = random.randint(1,100)
guesses=0
while guesses<6:
    user=int(input("enter your guess : "))
    guesses+=1
    if user==computer:
        print("you got it correct 👊")
        break
    elif user<computer:
        print("the number is too small")
    else:
        print("the number is too big")
if guesses==6 and computer!=user:
    print("you lost it 😭")
    