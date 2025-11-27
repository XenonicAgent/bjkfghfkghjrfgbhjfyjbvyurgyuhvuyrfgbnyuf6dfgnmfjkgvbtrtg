# Parent class
class dad:

    def __init__(self, eyes, aggressive):
        self.eyes = eyes
        self.aggressive = aggressive

    def display(self):
        print("Your eye color is", self.eyes)
        print("You are aggressive:", self.aggressive)

# Child class
class son(dad):
    
    def __init__(self, eyes, aggressive, name, age):
        self.name = name
        self.eyes = eyes


        # invoking the __init__ of parent class
        # to access attributes 
        dad.__init__(self, eyes, aggressive)

# Object creation
obj = son("blue", True, "Penguin", 8)

# calling method display
obj.display()
    