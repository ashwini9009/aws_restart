import random
print("Welcome to Guess the NUmber!")
print("The rules are simple. I will think of a number,and you will try to guesss it.")

number = random.randint(1,10)
isGuessRight = False

while isGuessRight != True:
    guess = input("Guess a number between 1 and 10: ")

    if int(guess) == number:
        print("you guessed {}. That is correct! you win!".format(guess))
        isGuessRight = True   # ✅ ADDED THIS LINE
    else:
        print("you guessed {}. Sorrry that isn't it . Try again.".format(guess))

print("count to 10 !")
for x in range(0,11):
    print(x)
