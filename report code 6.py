class cat :
    def sound(self):
        print("Meow")

class dog :
    def sound(self):
        print("Woof")
for animal in (cat(), dog()):
    animal.sound()
    