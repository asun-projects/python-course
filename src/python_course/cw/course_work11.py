squared =[1, 4, 9, 1, 25,]
square_number = [1**2, 2**2, 3**2, 4**2, 5**2]
print(square_number)

print("============================================")

square = [None]*5
square[0]=1
square[1]=4
square[2]=9
square[3]=16
square[4]=25
print(square)

print("============================================")

square = []
square.append(1)
square.append(4)
square.append(9)
square.append(16)
square.append(25)
print(square)

print("============================================")

#17, 25, 45, 33, 23, 21, 49
ages = [None]*7
ages[0]=17
ages[1]=25
ages[2]=45
ages[3]=33
ages[4]=23
ages[5]=21
ages[6]=49
print(ages[0], ages[1], ages[2], )

print("============================================")
#      -7  -6  -5  -4  -3   -2  -1
ages = [17, 25, 45, 33, 23, 21, 49]
print(ages[-4], ages[-2], ages[-7], ages[-1], )

print("============================================")

ages = [17, 25, 35, 33, 23, 21]
ages[0]=18
ages[-2]=19
ages[5]=37
print(ages)
