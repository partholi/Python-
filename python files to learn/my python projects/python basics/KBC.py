print("""

Hello, welcome to the KBC show 

In this show, we will be giving you 15 questions to answer if 
you answer all of them right you can win 10,000,000(1cr)

The program will ask you questions and will give you 4 choices 
you have to select only one if the selected option is right
the you can cash out or move on to the next question

note :- If you got even a singel question wrong you will 
loss all the money you have won.

Enter option in a,b,c,d only , if you enter any thing else you will be eliminated.
""")

concent = input("Enter 'yes' if you want ot start : ")
win_amount = 0
if concent == "yes":
    print("""Q1. Which of these is not a primary color? (Amount to win :- 1000)
a) Red
b) Blue
c) Green
d) Yellow
    
    """)
    ans_1 = input("Enter your answer : ")
    if ans_1.lower() == "a":
        print(f"Wrong answer. You lost. Win amount {win_amount}")
    elif ans_1.lower() == "b":
        print(f"Wrong answer. You lost. Win amount {win_amount}")
    elif ans_1.lower() == "c":
        print(f"Wrong answer. You lost. Win amount {win_amount}")
    elif ans_1.lower() == "d":
        win_amount = 1000
        print(f"Right answer. You wom. Win amount {win_amount}")
        concent = input("Do you want to continue : ")
        if concent.lower() == "yes":
            print(""" Q2. The "Ctrl + C" keyboard shortcut is used for!
a) Copy
b) Cut
c) Paste
d) Close
""")
            ans_2 = input("Enter the answer : ")
            if ans_2.lower() == "d":
                print(f"Wrong answer. You lost. Win amount {win_amount}")
            elif ans_2.lower() == "b":
                print(f"Wrong answer. You lost. Win amount {win_amount}")
            elif ans_2.lower() == "c":
                print(f"Wrong answer. You lost. Win amount {win_amount}")
            elif ans_2.lower() == "a":
                win_amount = 10000
                print(f"Right answer. You wom. Win amount {win_amount}")
                concent = input("Do you want to continue : ")
                if concent.lower() == "yes":
                    print(""" Q3. Which planet is known as the "Red Planet"?
a) Venus
b) Mars
c) Jupiter
d) Saturn
                """)
                    ans_3 = input("Enter the answer : ")
                    if ans_3.lower() == "d":
                        print(f"Wrong answer. You lost. Win amount {win_amount}")
                    elif ans_3.lower() == "a":
                        print(f"Wrong answer. You lost. Win amount {win_amount}")
                    elif ans_3.lower() == "c":
                        print(f"Wrong answer. You lost. Win amount {win_amount}")
                    elif ans_3.lower() == "b":
                        win_amount = 100000
                        print(f"Right answer. You wom. Win amount {win_amount}")
                        concent = input("Do you want to continue : ")
                        if concent.lower() == "yes":
                            print("""Q4. Who wrote the Indian National Anthem?
a) Rabindranath Tagore
b) Bankim Chandra Chatterjee
c) Sarojini Naidu
d) Mahatma Gandhi
                                        """)
                            ans_4 = input("Enter the answer : ")
                            if ans_4.lower() == "d":
                                print(f"Wrong answer. You lost. Win amount {win_amount}")
                            elif ans_4.lower() == "b":
                                print(f"Wrong answer. You lost. Win amount {win_amount}")
                            elif ans_4.lower() == "c":
                                print(f"Wrong answer. You lost. Win amount {win_amount}")
                            elif ans_4.lower() == "a":
                                win_amount = 1000000
                                print(f"Right answer. You wom. Win amount {win_amount}")
                                concent = input("Do you want to continue : ")
                                if concent.lower() == "yes":
                                    print("""Q5. What is the chemical symbol for gold?
a) Ag
b) Au
c) Fe
d) Pb
                                                                        """)
                                    ans_5 = input("Enter the answer : ")
                                    if ans_5.lower() == "d":
                                        print(f"Wrong answer. You lost. Win amount {win_amount}")
                                    elif ans_5.lower() == "a":
                                        print(f"Wrong answer. You lost. Win amount {win_amount}")
                                    elif ans_5.lower() == "c":
                                        print(f"Wrong answer. You lost. Win amount {win_amount}")
                                    elif ans_5.lower() == "b":
                                        win_amount = 100000000
                                        print(f"Right answer. You wom. Win amount {win_amount}")
                                        print('congrats you have answered all 5 questions correctly')
                                        print("you have the altimate amount of 10000000(1cr)")

                                elif concent.lower() == "no":
                                    print(f"The amount you won is {win_amount}")
                                else:
                                    print("Invalid input Exiting the program with win amount as 0")
                        elif concent.lower() == "no":
                            print(f"The amount you won is {win_amount}")
                        else:
                            print("Invalid input Exiting the program with win amount as 0")
                elif concent.lower() == "no":
                    print(f"The amount you won is {win_amount}")
                else:
                    print("Invalid input Exiting the program with win amount as 0")
        elif concent.lower() == "no":
            print(f"The amount you won is {win_amount}")
        else:
            print("Invalid input Exiting the program with win amount as 0")

    else:
        print("Invalid answer Exiting the program.")
else:
    print("Exiting the program : ")