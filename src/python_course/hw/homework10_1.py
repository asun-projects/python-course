#post-test
#tor stands for fac*TOR* 
number=int(input("Enter a number here: "))
tor=0

while True:
    tor=tor+1
    if number%tor==0: 
        print(tor)
    else: continue
    if tor>number: break

