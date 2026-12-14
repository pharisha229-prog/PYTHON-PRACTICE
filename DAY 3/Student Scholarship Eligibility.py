marks=int(input("Enter marks:"))
family_income=int(input("Enter family income:"))
if(marks>=80):
  if(family_income<=200000):
    print("eligible for scholorship")
  else:
    print("not eligible for scholorship")
else:
  print("marks less than 80")