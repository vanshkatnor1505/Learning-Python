# The game() function in a program lets a user play a game and returns the score as an integer.
# You need to read a file "Hi-score.txt" which is either blank or contains the previous high score.
# You need to write a program to update the Hi-score whenever the game() function breakes the highscore. 

# using random library for number guessing game 
import random

# making function game()
def game():
    print("Welcome to number guessing game")

    # selecting random number between 1 to 100
    num = random.randint(1, 100)

    # initializing attempts as 0
    attempts = 0
    print("Guess number between 1 and 100")

    # using for loop for game logic 
    for i in range(50):
        guess = int(input("Enter your guess : "))

        if guess > num:
            print("Number is lower than guess")
        if guess < num:
            print("Number is higher than guess")

        attempts = attempts + 1
        if num == guess:

            print(f"You guessed it right in {attempts} attempts")
            break
    else:
        # adding fallback condition if attempts are too much
        print("You took too many attempts.  GAME OVER")
    
    # reading previous score
    with open("Phase_Nine/files/Hi-score.txt", "r") as f:
        Hs = int(f.read())

    # lower attempts = higher score 
    # writing new high score to file is condition is fulfilled
    if Hs > attempts:
        with open("Phase_Nine/files/Hi-score.txt", "w") as f:
            f.write(f"{attempts}")
        print("You made new high score")

# calling function  
game()




