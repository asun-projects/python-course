numbers = [12, 33, 56, 21, 45, 23, 90, 77, 45, 51, 77, 99, 22, 33, -34, 111, 67, 88, 90, -31, -1, -5, 8]  

index = 0
length = len(numbers)
s = 0
while True:
    s+=numbers[index]
    index+=1
    if index>=length: break

print(s)
print("--------------------------------------")

print("Check the result with the sum() function: ", sum(numbers))
