# Type validation
age=input("enter age : ")
if age.isdigit() :
    age=int(age)
    print("valid age")
else :
    print("invalid age")
# Range validation
n=int(input("enter a number between 1 to 10 : "))
if 1<n<10 :
    print("valid")
else :
    print("invalid")
# Format validation
gmail=input("input mail : ")
if "@gmail.com" in gmail :
    print("valid gmail")
else :
    print("invalid gmail")
# length validation
p=input("enter password (must be greater than 8 characters) : ")
if len(p)>=8 :
    print("strong password")
else :
    print("weak password")