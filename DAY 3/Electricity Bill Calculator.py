units=int(input("enter the units:"))
if units < 0:
    print("Invalid units")
if units<=100:
    print("free")
elif units<=200:
    bill = units * 2
    print("Bill:", bill)
else:
    bill = units * 5
    print("Bill:", bill)