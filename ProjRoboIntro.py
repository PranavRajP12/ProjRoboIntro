
class Robot:
    def __init__(self,name):
        self.name = name
        
    def intro(self):
        print("My name is",self.name+".")

tom=Robot("Tom")
jerry=Robot("Jerry")

tom.intro()
jerry.intro()