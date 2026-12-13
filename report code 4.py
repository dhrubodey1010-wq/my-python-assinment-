class Student:
    def __init__(self, name):
        self.name = name
    def show (self):
        print( "name:",self.name)
s1 = Student( "Dhrubo dey")
s2 = Student( "Avoy dey")
s1.show()
s2.show()