class Student:
    def __init__(self, name):
        self.name = name
    def show (self):
        print("Student name is:", self.name)

student1 = Student("Dhrubo dey")
student1.show()
