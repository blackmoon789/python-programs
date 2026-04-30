class animal :
    def sound(self) :
        print("animals make sound")
class mammal(animal):
    def make_sound(self):
        print("mammals make sound")
class bird(animal):
    def do_sound(self):
        print("birds make sound")
class bat(mammal,bird):
    pass
obj = bat()
obj.make_sound()
obj.sound()
obj.do_sound()