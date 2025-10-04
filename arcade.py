import sys
from rps import rps
from guess_number import guess_number
from odd_eve import play_odd_eve


def arcade(name="PlayerOne"):
    welcome_back = False

    while True:
        if welcome_back == True:
            print(f"\n{name}, welcome back to the Arcade menu!")

        player_choice = input(
            f"\nPlease choose a game: \n1 = Rock Paper Scissors \n2 = Guess My Number \n3 = Odd-Eve \n\nOr press 'x to exit the Arcade\n\n")

        if player_choice.lower() not in ["1", "2", "3", "x"]:
            print(f"\n{name}, please enter 1, 2, 3 or x")
            arcade(name)

        welcome_back = True

        if player_choice.lower() == "1":
            rock_paper_scissors = rps(name)
            rock_paper_scissors()
        elif player_choice.lower() == "2":
            guess_my_number = guess_number(name)
            guess_my_number()
        elif player_choice.lower() == "3":
            odd_eve = play_odd_eve()
            odd_eve()
        else:
            print(f"\nSee you next time!")
            sys.exit(f"\nBye {name}!")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Provides a personalized gaming experience."
    )

    parser.add_argument(
        "-n", "--name", metavar="name",
        required=True, help="The name of the person playing the game."
    )

    args = parser.parse_args()

    print(f"\n{args.name}, welcome to the Arcade!")
    arcade(args.name)
