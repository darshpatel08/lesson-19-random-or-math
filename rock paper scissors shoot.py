import random
computer=random.choice(["rock","paper","scissors"])
user=input("enter your choice : ").lower()
print("you chose : ",user)
print("the computer chose : ",computer)
if computer==user:
    print("it's a tie👔")
elif (computer == "paper"and user=="scissors")or(computer=="rock"and user =="paper")or(computer=="scissors"and user=="rock"):
    print("you won😊")
else:
    print("you lost😭")
    

