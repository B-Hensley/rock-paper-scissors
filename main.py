import random

choices = ['rock', 'paper', 'scissors']

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

ascii_list = {
    'rock': rock,
    'paper': paper,
    'scissors': scissors
}

def game_play():
    player_choice = ''
    while player_choice not in choices:
        player_choice = input("Please choose rock, paper, or scissors: ").lower()
        if player_choice in choices:
            break

    computer_choice = random.choice(choices)
    print(f"Computer chose {computer_choice}. You chose {player_choice}\n"
          f"{ascii_list[computer_choice] + ascii_list[player_choice]}")

    if player_choice == computer_choice:
        print(f"It's a tie! You and computer both chose {computer_choice}.")

    elif player_choice == 'rock' and computer_choice == 'scissors':
        print("Player wins! Rock smashes scissors!")
    elif player_choice == 'paper' and computer_choice == 'rock':
        print("Player wins! Paper covers rock!")
    elif player_choice == 'scissors' and computer_choice == 'paper':
        print("Player wins! Scissors cut paper!")
    elif computer_choice == 'rock' and player_choice == 'scissors':
        print("Player loses! Rock smashes scissors!")
    elif computer_choice == 'paper' and player_choice == 'rock':
        print("Player loses! Paper covers rock!")
    elif computer_choice == 'scissors' and player_choice == 'paper':
        print("Player loses! Scissors cut paper!")

    play_again = input("Would you like to play again? (y/n)\n").lower()
    if play_again == 'y':
        game_play()
    else:
        print("Thanks for playing!")


game_play()
