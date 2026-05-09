        # FIRST PROJECTS....
import random

computer=random.choice([1,-1,0])

youchose=input("Enter your choise ->>>>> ")
youdict={"s":1,"w":-1,"g":0}
reverse_dict={1:"snake",-1:"water",0:"gun"}
you=youdict[youchose]

print(f"you chose {reverse_dict[you]}\nComputer chose {reverse_dict[computer]}")

if(you==computer):
    print("Match is DRAW ! ! ! ! ! ")

else:
    if(computer==-1 and you ==1):
        print("you win")
    elif(computer==-1 and you ==0):
        print("you lose")
    elif(computer==1 and you ==-1):
        print("you lose")
    elif(computer==1 and you ==0):
        print("you win")
    elif(computer==0 and you ==1):
        print("you lose")
    elif(computer==0 and you ==-1):
        print("you win")
    else:
        print("Somethging went wrong🤬🤬🤬")

