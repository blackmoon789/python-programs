class student :
    def __init__(self,name,rollno,age):
        self.name = name
        self.rollno = rollno
        self.age = age  
    def display(self):
        print("Name : ",self.name)
        print("Roll No : ",self.rollno)
        print("Age : ",self.age)
s1 = student("shinchan",420,5)
s1.display()