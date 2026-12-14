balance=int(input("Enter balance:"))
withdraw=int(input("Enter withdraw amount:"))
if withdraw<=0:
    print("invalid input")
elif withdraw<balance:
    balance=balance-withdraw
    print("withdraw successful")
    print("remaining balance:",balance)

else:
    print("insufficient balance")