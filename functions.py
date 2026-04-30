# without arguments without return values
def sum():
    a=20
    b=30
    print(a+b)
sum()
# with arguments without return values
def product(a,b):
    print(a*b)
product(5,4)
# without arguments with return values
def square():
    a=30
    return(a*a)
print(square())
# with arguments with return values 
def difference(a,b):
    return(abs(a-b))
print(difference(20,30))