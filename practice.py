'''
y=20
print(y)
def change (): 
    #global y 
    y=10
    print(y)
change()
print(y)

'''
'''
def add(a,b):
    return a+b
x=int(input("a:"))
y=int(input("b:"))
print(add(x,y))
'''
'''
nums = [1,2,3,4,5,6]
print(list(map(lambda x:x*2,nums)))

nums=[2,3,5,4,8,9,10]
print(list(filter(lambda x:x%2!=0,nums)))

from functools import reduce
l =[1,2,3,4,5]
print(reduce(lambda x,y:x+y,l))
'''
'''
class animal ():
    def sound (self):
        print("soound")
class dog (animal):
    def sound (self):
        print("bark")
class cat (animal):
    def sound (self):
        print("meow")
c =  dog()
c.sound()
'''
class vechicles:
    def move(self):
        print("vechicles are moves")
class car(vechicles):
    def drive(self):
        print("drive from one place to another")
class bike(vechicles):
    def ride(self):
        print("bike rides")
c=car()
b=bike()
c.drive()
c.ride()
b.drive()
b.ride()