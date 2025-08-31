class Tree:
    def __init__(self, name, age, height, health, hydration, basehitpoints):
        self.name = name
        self.age = age
        self.height = height
        self.health = health
        self.hydration = hydration
        self.basehitpoints = basehitpoints
        


#Test tree
tree1 = Tree('Old Man Oak',82,20,.7,.8,80)
truehealth = tree1.health * tree1.hydration * tree1.basehitpoints

#Tree functions
def status():
        print(f'Current Health: {truehealth}pts')


def introduction():
        print(f'My name is {tree1.name}, and I am {tree1.age} years old!. Im nearly {tree1.height} meters tall.')

def __str__ (self):
        return (
            "The tree is :\n"
            f"Name: {self.name}\n"
            f"Age: {self.age}\n"
            f"Height: {self.height}\n"
            f"Health: {self.health}\n"
            f"Hydration: {self.hydration}\n"
            f"Base Hitpoints: {self.basehitpoints}\n"
            f"_________________________________________________________________"
        )
#Test Cases
status()
introduction()
print(tree1)