import random 
print("Welcome to the guess my number game")
print("Your goal is to guess my number beetween 1 and 100")
num = random.randint(1,100)
userNum = int(input("Enter your number here: "))
numberGuesses = 1
while True:
  if userNum>num:
    print("Too big, you need a smaller number.")
    userNum = int(input("Enter another number: "))
    numberGuesses+=1
  if userNum<num:
    print("Too small, you need a bigger number.")
    userNum = int(input("Enter another number: "))
    numberGuesses+=1
  if userNum==num: 
    print("Yay! you guessed my number")
    break
print("The number is", num)
print("You took", numberGuesses, "times to find out the answer.")
  