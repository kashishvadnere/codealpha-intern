#Hangman game 
import random
words=["python","apple","chair","river","music"]

#choose random words 
secret_word=random.choice(words)

#setup of the game 
guessed_letters=[]
wrong_guesses=0
max_wrong=6
print("Welcome to the hangman game !!")
print("You have 6 wrong guesses allowed.")

#here the game starts 
while wrong_guesses < max_wrong:
    #to show 
    display_word=""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word+= letter + ""
        else:
            display_word+="_"
    print("\nword",display_word.strip())

    #win condition 
    if "_" not in display_word:
        print("Congratulations you guessed the right word")
        break

    #input
    guess=input("guess the letter :")
    #validation
    if guess in guessed_letters:
        print("already guessed the letter")
        continue

    guessed_letters.append(guess)

    #check the guess
    if guess not in secret_word:
        wrong_guesses+=1
        print("Wrong guess! Attempt left:",max_wrong-wrong_guesses)
    else:
        print("good guess!")

#if the player losses
if wrong_guesses==max_wrong:
    print("\nyou lost!The word was:",secret_word)

