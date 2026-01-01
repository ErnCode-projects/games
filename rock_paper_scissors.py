import random

# Game introduction and instructions
greetings = """
            Welcome to the ultimate ROCK, PAPER, SCISSORS showdown!

            Get ready for fast-paced action as you challenge the Super Computer
            in an epic battle of strategy, timing, and a little bit of luck.

            How the game works:
            - Each game consists of 5 exciting rounds.
            - The player with the highest score wins the game.
            - After all games are completed, the overall champion is crowned!

            Brace yourself — the Super Computer is always ready.
            Good luck, and may victory be yours!
            """

print(greetings)

# Get player name
player = input('Please enter your name: ')
print(f'Best of luck, {player}! Let the game begin.')

# Game control variables
game = True
number_of_wins_player = 0
number_of_wins_computer = 0

# Main game loop
while game:
    playerScore = 0
    computerScore = 0
    choices = ['rock', 'paper', 'scissors']

    # Play 5 rounds per game
    for i in range(5):
        randomNumber = random.randint(0, 2)
        computerChoice = choices[randomNumber]

        # Get player's choice
        playerChoice = input("Enter your choice (rock, paper, or scissors): ")
        playerChoice = playerChoice.lower()

        print(f'The computer chose: {computerChoice}')

        # Computer winning conditions
        if (computerChoice == 'rock' and playerChoice == 'scissors') or \
           (computerChoice == 'paper' and playerChoice == 'rock') or \
           (computerChoice == 'scissors' and playerChoice == 'paper'):
            print('The computer wins this round!')
            computerScore += 1

        # Player winning conditions
        elif (playerChoice == 'rock' and computerChoice == 'scissors') or \
             (playerChoice == 'paper' and computerChoice == 'rock') or \
             (playerChoice == 'scissors' and computerChoice == 'paper'):
            print("Awesome! You win this round!")
            playerScore += 1

        # Draw condition
        else:
            print("It's a draw. Well matched!")

        # Display current scores
        print(f'Computer score: {computerScore}')
        print(f'Your score: {playerScore}')

    # Decide winner of the game
    if computerScore > playerScore:
        print("The Super Computer wins this game. Don't give up — comebacks are legendary!")
        number_of_wins_computer += 1
    elif playerScore > computerScore:
        print("Congratulations! You won this game. Impressive skills!")
        number_of_wins_player += 1
    else:
        print("It's a tie game. No winners, no losers — just great competition!")

    # Ask if player wants another game
    again = input("Would you like to play another game? (yes or no): ").lower()

    if again == 'yes':
        game = True
    else:
        game = False

        # Display final results
        print(f"""
                Game Summary:
                -------------------------
                Computer won {number_of_wins_computer} games
                You won {number_of_wins_player} games
            """)

        # Declare overall champion
        if number_of_wins_computer > number_of_wins_player:
            print("THE SUPER COMPUTER IS THE OVERALL CHAMPION!")
        else:
            print("YOU ARE THE OVERALL CHAMPION! WELL PLAYED!")

# Exit message
print("Thanks for playing! You put up a great fight.")
