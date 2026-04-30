class cartoon:
    name = "shinchan"
    genre = "comedy"
    language = "japanese"
    def display(self):
        print("name:",self.name)
        print("genre:",self.genre)
        print("language:",self.language)
c1 = cartoon()
#acessing the class variables
print(c1.name)
#accessing the class method
c1.display()