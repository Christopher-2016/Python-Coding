chores = 4
print(f"you have {chores} chores to do.")

completedchore = 0
chorenum = 1

while chorenum <= chores:
    if chorenum == 1:
      nextchore =("Make your bed.")
    elif chorenum == 2:
        nextchore =("wash the dishes")
    elif chorenum == 3:
       nextchore=("take out the trash")
    else:
       nextchore=("feed the pet")
    a= input(f"have you finished chore: {nextchore}? yes/no: ")
    if a== "yes":
     chorenum +=1
     completedchore +=1
     print("Good job!")
    else:
     print("Make sure to finish then.")

    reamaningchores = chores - completedchore

    print(f"you have {reamaningchores} left")
    
print("You have finished all your chores!")