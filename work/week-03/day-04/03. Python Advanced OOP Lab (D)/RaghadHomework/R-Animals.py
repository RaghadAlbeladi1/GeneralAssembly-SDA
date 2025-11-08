class Animal:

    def __init__(self, name, color, stuff_in_belly=[], position=0):
        self.name = name 
        self.color = color
        self.stuff_in_belly = stuff_in_belly 
        self.position = position

    def talk(self, sound=None): 
        if sound is not None:
            print(f"{self.name} says: {sound}")
        else:
            print(f"{self.name} has nothing to say right now.")

    def walk(self, walk_increment):
        self.position += walk_increment
        print(f"{self.name} walked {walk_increment} steps and is now at position {self.position}.")

    def run(self, run_increment):
        self.position += run_increment
        print(f"{self.name} ran {run_increment} steps and is now at position {self.position}!")

    def is_hungry(self):
        return len(self.stuff_in_belly) < 4

    def eat(self, food):
        if self.is_hungry():
            self.stuff_in_belly.append(food)
            print(f"{self.name} ate {food}. Yum!")
        else:
            print(f"{self.name} doesn't want to eat {food} right now.")

class Dog(Animal):
    def __init__(self, name, color, food):
        super().__init__(name, color, food)
    
    def talk(self, sound="Bark Bark!"):
        super().talk(sound)

    def fetch(self, item):
        print(f"{self.name} brought {item} and is eager for your approval.")

class Sheep(Animal):
    def __init__(self, name, color, stuff_in_belly=None, position=0, is_shorn=False):
        super().__init__(name, color, stuff_in_belly, position)
        self.is_shorn = is_shorn

    def talk(self, sound="Baaah Baaah!"):
        super().talk(sound)

    def shear(self):
        if not self.is_shorn:
            self.is_shorn = True
            print(f"{self.name} is now naked, and you have a basket full of wool.")
        else:
            print(f"{self.name} has already been shorn!")


class Pig(Animal):
    def __init__(self, name, color, stuff_in_belly=None, position=0, filthiness=0):
        super().__init__(name, color, stuff_in_belly, position)
        self.filthiness = filthiness

    def talk(self, sound="Oink Oink!"):
        super().talk(sound)

    def wallow(self):
        if self.filthiness >= 5:
            print(f"{self.name} is already as dirty as a li'l piggy could possibly be!")
        else:
            self.filthiness += 1
            print(f"{self.name} rolled in the muck and is now at filthiness level {self.filthiness}.")

sparky = Dog('Sparky', 'brown', ["dog food", "McDonald's wrapper"])
print(type(sparky)) 
dog = Dog("Blitzer", "yellow", ["taco", "sushi"])
print(f"Our dog's name is {dog.name}. He has {dog.color} fur.")
sparky = Animal("Sparky", "brown")
sparky.talk()
sparky.talk("Grrrrrrrrrrrrrr")
sparky.walk(2)
sparky.run(8)
sparky.eat("leftovers")
sparky.eat("socks")
sparky.eat("garbage")
dog.talk()
dog.talk('whimper whimper')
dog.fetch('a stick')
dog.walk(4)
dog.run(16)
dog.eat('pie')
dog.eat('dead woodchuck')
dog.eat('pretzels')

#-------------------------------------------------------------
if dog.is_hungry:
    print("He's still hungry!")
else:
    print("He's stuffed!")

dog.eat('bugs')
dog.eat('dog food')

sheep = Sheep("Shaun", "white")
sheep.shear()
sheep.run(12)

pig = Pig("Carl", "pink")
pig.wallow()
pig.talk()
pig.wallow()
pig.wallow()
pig.talk('I am so happy!')
pig.wallow()
pig.wallow()
pig.wallow()