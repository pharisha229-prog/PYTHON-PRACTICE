n=int(input("Enter an armstrong number: "))
sum=0
temp=n
while temp>0:
    digit=temp%10
    sum+=digit**3
    temp//=10
if sum==n:
    print("Armstrong number")
else:
    print("Not an armstrong number")