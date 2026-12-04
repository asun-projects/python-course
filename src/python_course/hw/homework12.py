numbers = [40, 162, 74, 85, 19, 113, 184, 188, 95, 186, 48, 197, 141, 18, 185, 148, 147, 192, 116, 12]

max_num = numbers[0]

for a in numbers:
    if a>=max_num:
        max_num=a
        print(max_num)

print("The largest number in the list is", max_num)