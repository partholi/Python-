import random

print(" This a program that plays the game rock paper scissors ")

winning_cases = {
    "rock" : "scissors",
    "scissors" : "paper",
    "paper" : "rock"
}

def choices(player_no):
    choice = input(f"Enter player {player_no}'s choice from(rock, paper, scissors) :- ")
    while choice not in winning_cases:
        choice = input(f"Invalid input re-Enter player {player_no}'s choice from(rock,paper,scissors)")
    return choice
    

def game_decision(player1,player2):
    if winning_cases[player1] == player2:
        return "player 1 won"
    elif player1 == player2 :
        return "Its a draw"
    else:
        return "player 2 won"

def game_execution():
    while True:
        player1_choice = choices(1)
        player2_choice = choices(2)

        winner = game_decision(player1_choice,player2_choice)

        print(f"player 1 chose {player1_choice}")
        print(f"player 2 chose {player2_choice}")

        print(winner)
        
        valid_concent = ["yes", "no"]
        concent = input("Do you want to continue enter from yes/no :- ")
        if concent.lower() == "yes":
            continue
        elif concent.lower() == "no":
            break
        while concent not in valid_concent:
            concent = input("Invalid input -Do you want to continue ,enter from yes/no :- ")
            if concent.lower() == "yes":
                continue
            elif concent.lower() == "no":
                break
1



player2_choices = ["rock","paper","scissors"]
def oneplayergame():
    while True:
        player1_choice = choices(1)
        player2_choice = random.choice(player2_choices)

        winner = game_decision(player1_choice, player2_choice)

        print(f"player 1 chose {player1_choice}")
        print(f"player 2 chose {player2_choice}")

        print(winner)

        valid_concent = ["yes", "no"]
        concent = input("Do you want to continue enter from yes/no :- ")
        if concent.lower() == "yes":
            continue
        elif concent.lower() == "no":
            break
        while concent not in valid_concent:
            concent = input("Invalid input -Do you want to continue ,enter from yes/no :- ")
            if concent.lower() == "yes":
                continue
            elif concent.lower() == "no":
                break




valid_game_choice = ["one", "two"]
game_choice = input(f"Enter one if you want to play one person game or enter two if you want to play two person game :- ")

if game_choice.lower() == "one":
    oneplayergame()
elif game_choice.lower() == "two":
    game_execution()    

while game_choice not in valid_game_choice:
    game_choice = input(f"Enter one if you want to play one person game or enter two if you want to play two person game :- ")

    if game_choice.lower() == "one":
        oneplayergame()
    elif game_choice.lower() == "two":
        game_execution()    
