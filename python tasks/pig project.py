# in this project we are going to make a multyplayer game that rolles the dies until you get the number 50 if you get 1 your 
# score resets
import random , time

nofplayers = 0

while nofplayers <= 1:

    try:
        nofplayers = int(input("enter the number of players playing :- "))
        if nofplayers <= 1:
            print("Please enter valid players > 1")
    except:
        print("Program does not except any input other then a number.")



def roll_dice():
    return random.randint(1,6)

def checkwinner():
    global win , winner
    for i , score in  enumerate(scores):  
        if score >= 150:
            win = True
            winner = i +1 
            return


scores = [0] * nofplayers

win = False
winner = None
while not win:
    
    for i , score in enumerate(scores):
        print(f"Rolling dice for the player{i+1}")
        time.sleep(0.13)
        temp = roll_dice()
        if temp == 1 :
            print("\n")
            for j in range(6):
                print("." , end="")
                time.sleep(0.15)
            print("D" , end="")
            time.sleep(0.15)
            print("O" , end="")
            time.sleep(0.15)
            print("M" , end="")
            time.sleep(0.15)
            print("E" , end="")
            time.sleep(0.15)
            for j in range(6):
                print("." , end="")
                time.sleep(0.15)
            print("\n")    
            print(f"you got 1 reseting the player{i+1}'s socore to zero")
            scores[i] = 0
            print(f"player{i+1}'s socore is {scores[i]}")
        else:
            scores[i] += temp    
            print(f"The score player gets is {temp}")
            print(f"The new score of player{i+1} is {scores[i]}")
        checkwinner()
        
        if win :
            break

print(f"The winner is player{winner}")