try :
    marks =25
    result=25/0
    print(result)
except ZeroDivisionError :
    print("idhi tappu")
try :
    list1=[5,6,7]
    print(list1[9])
except IndexError :
    print("tappu tappe tappu tappe pedda tappe sudda tappe")
try :
    f=open("ola","r")
    print(f.read())
except FileNotFoundError :
    print("burrundha neeku ")
x=-7
if x<0 :
    raise Exception("less than 0 not excepted")