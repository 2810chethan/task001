import random

def generate_random_numbers():
    try:
        n = int(input("Enter how many random numbers you want: "))
        if n <= 0:
            raise ValueError("Number must be greater than 0")

        numbers = [random.randint(1, 100) for _ in range(n)]
        print("Generated Random Numbers:", numbers)

    except ValueError as ve:
        print("Value Error:", ve)

    except Exception as e:
        print("Something went wrong:", e)


def random_choice_game():
    try:
        choices = ["rock", "paper", "scissors"]
        user_choice = input("Enter rock, paper or scissors: ").lower()

        if user_choice not in choices:
            raise ValueError("Invalid choice")

        computer_choice = random.choice(choices)

        print("Computer chose:", computer_choice)

        if user_choice == computer_choice:
            print("It's a tie!")
        elif (
            (user_choice == "rock" and computer_choice == "scissors") or
            (user_choice == "paper" and computer_choice == "rock") or
            (user_choice == "scissors" and computer_choice == "paper")
        ):
            print("You win!")
        else:
            print("You lose!")

    except ValueError as ve:
        print("Error:", ve)

    except Exception as e:
        print("Unexpected error:", e)


# Main Program
if __name__ == "__main__":
    print("1. Generate Random Numbers")
    print("2. Play Rock Paper Scissors")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            generate_random_numbers()
        elif choice == 2:
            random_choice_game()
        else:
            print("Invalid option")

    except ValueError:
        print("Please enter a valid number")