#treasure Island
print("Welcome to my Island. Try to find the treasure. ")
l_r = str(input("There is a cross road. Do you want to go Left or Right? "))
if l_r=="right":
    print("You fell into a hole. Game over.")
elif l_r=="left":
  w_s = str(input("There is a lake with another island in the middle. Swim or wait for a boat. "))
    if w_s=="swim":
        print("You got attacked by angry fish. Game over.")
    elif w_s=="wait":
        ryb = str(input("You get to the island safely. There are 3 doors. Red, Yellow, and blue. Which door do you choose?"))
        if ryb=="red":
            print("There is a stack of algebra textbooks. Game over.")
        elif ryb=="yellow":
            print("There is a pack of 5000 pencils. Game over.")
        elif ryb=="blue":
            print("Yay! You found the treasure! YOU WIN!!")
        else:
            print("Invalid. Game over.")
      