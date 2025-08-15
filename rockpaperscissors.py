import random #imports a library that will help to make the randomization more easier
def winner (player_choice, ai_choice):
    if player_choice != "r" and player_choice != "p" and player_choice != "s":
        return "retry"
    if player_choice == ai_choice:
        return "tie"
    if player_choice == "r":
        if ai_choice == "p":
            return "ai"
        else:
            return "player"
act = ("r", "p", "s") #var that offers options to the ai
ai = random.choice(act) #makes the ai to choose one option
print ("Rock, Paper, Scissors\n    Are you ready?") #Just text that is showed up
state = "retry"

while state == "retry":
    player_cc = input ("Choose between the next options: <r>, <p>, <s>'\n ans: ")
    state = winner(player_cc, ai)
    if state == "ai":
        print("The ai has won")
        play_again = input("Would you like to play again?\n\t Yes --- No")
        if play_again.lower() == "yes":
            state = "retry"

#print(f"The player has chosen: {player_cc} and the ai has chosen: {ai}")

# elif player_cc == "p":
#     if ai == "r":
#         print(f"AI has chosen {ai} and has won!")
#     else:
#         print(f"AI has chosen {ai} and has won!")
# elif player_cc == "s":
#     if ai == "r":
#         print (f"AI has chosen {ai} and has won!")
#     else:
#         print (f"AI has chosen {ai} y ha ganado!")
# else:
#     print("Wrong Character")
print (f"The winner is {winner(player_cc, ai)}")
# print (winner ("q", "r"))
# print (winner ("r", "r"))
# print (winner ("r", "p"))
# print (winner ("r", "s"))


#if player_cc == ai:
#     print("Ha habido un empate!")
# elif player_cc == "r":
#     if ai == "p":
#         print(f"The ai has chosen {ai} and won!")
#     else:
#         print(f"The Ai has chosen {ai} y ha perdido!")
# elif player_cc == "p":
#     if ai == "r":
#         print(f"AI has chosen {ai} and has won!")
#     else:
#         print(f"AI has chosen {ai} and has won!")
# elif player_cc == "s":
#     if ai == "r":
#         print (f"AI has chosen {ai} and has won!")
#     else:
#         print (f"AI has chosen {ai} y ha ganado!")
# else:
#     print("Wrong Character")