import random

options = ['Rock', 'Paper', 'Scissors']

while True:
    player_Choice = input('Choose between Rock(r), Paper(p), Scissors(s): ')
    computer_choice = random.choice(options)

    if(player_Choice.lower() == 'r'):
        player_Choice = options[0] 
    elif (player_Choice.lower() == 'p'):
        player_Choice = options[1] 
    elif(player_Choice.lower() == 's'):
        player_Choice = options[2]
    else:
        print('not a valid input') 
        continue

    print(f'Player chose: {player_Choice} \ncomputer chose: {computer_choice}')

    if ((player_Choice == 'Rock' and computer_choice == 'Paper') 
        or (player_Choice == 'Paper' and computer_choice == 'Scissors') 
        or (player_Choice == 'Scissors' and computer_choice == 'Rock')):
        print('Computer Wins!!')
    elif player_Choice == computer_choice:
        print('Draw!!')
    else:
        print('Player wins!!')