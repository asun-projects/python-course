#pre-test
number=int(input("Enter a number here: "))
tor=0

while tor<number:
    tor=tor+1
    if number%tor==0:
        print(tor)
    else: continue