class python :
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks/2
    def mid1(self,marks):
        self.marks=self.marks + marks
    def mid2(self,marks):
        self.marks=self.marks + marks
    def activity(self,marks):
        self.marks=self.marks + marks
    def display(self):
        print("total python marks of",self.name,"is",self.marks)
kid = python("shinchan",70)
kid.mid1(10)
kid.mid2(20)
kid.activity(7)
kid.display()