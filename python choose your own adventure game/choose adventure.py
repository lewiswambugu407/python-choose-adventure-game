name = input("Type your name:")
print("Welcome", name,"to this adventure!")

answer = input("You have come to a dirt road it has come to an end and you can go left or right.Which way would you want to go? ")

if answer == "left":
    answer == input("You come to a river,you can walk around it or swim accross?  ")
    
    if answer == "swim":
        print("You swam accross and were eaten by an alligator .")
    elif answer == "walk":
         print("You walked for many miles, ran out of water and lost.")
    else:
        print ("Not a valid option. You lose .")
elif answer == "right":
    print()
    
else:
    print()
