unit = (input("For converting farenheight, press 1. for converting celcius, press 2. "))
if unit=="1":
  f_temp = float(input("enter the temprature in Farenheight: "))
  print("the temprature is", round((f_temp-32)*(5/9), 2), "degrees celcius")

if unit=="2":
  c_temp = float(input("Enter your temprature in celcius: "))
  print("the temprature is", round(c_temp*(9/5)+32, 2), "degrees farenheight")

if unit!="1" and unit!="2":
  print("invalid unit")
  
unit = int(input("For converting farenheight, press 1. for converting celcius, press 2. "))
if unit==1:
  f_temp = float(input("enter the temprature in Farenheight: "))
  print("the temprature is", round((f_temp-32)*(5/9), 2), "degrees celcius")

