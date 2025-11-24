import random as r

choice = ["1", "2", "3"]
exit_game = False

print('Hello Welcome to Py Games')
name = input('Enter Your Name: ')
print(f'Welcome to Rock, Paper, Scissors {name}')
keyboard_in = input('Press E to Start Game: ')

dict_ascii = {
    "1": '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
    ''',
    "2": '''
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
    ''',
    "3": '''
   _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
    '''
}


def game_menu():
    global exit_game

    print('Press [1] for Rock')
    print('Press [2] for Paper')
    print('Press [3] for Scissors')

    key = input("-> ")
    if key not in choice:
        print("Invalid choice!")
        return

    choice_gen = r.choice(choice)

    # print(f'Your choice: {key}')
    # print(f"Python's choice: {choice_gen}"

    if key == choice_gen:
        print("It's a tie!")
    elif (key == "1" and choice_gen == "3") or \
            (key == "2" and choice_gen == "1") or \
            (key == "3" and choice_gen == "2"):
        print(f'{name}, You Won!')
    else:
        print(f'You Lost!')

    try_again = input('Want to Try again? [Y] Yes / [N] No: ')
    if try_again.lower() == 'n':
        exit_game = True


def logic_main(user_input):
    if user_input.lower() == 'e':
        while not exit_game:
            game_menu()
    else:
        print('Wrong Input, Press [E] to Play')


logic_main(keyboard_in)
