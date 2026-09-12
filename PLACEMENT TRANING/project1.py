# Inheritance 
# class Parent_organism():
#     def __init__(self,living_thing , growth, respiration ):
    
         
#         self.living_thing = living_thing
#         self.growth = growth
#         self.respiration = respiration

#     def show(self):
#         print("living_things" , self.living_things)
#         print("growth" , self.growth)
#         print("respiration" , self.respiration)

# class plant(Parent_organism):
#     def __init__(self, living_thing, growth, respiration):
#         super().__init__(living_thing, growth, respiration , cant_move)

#         self.cant_move = cant_move

#         def show(self):
#            print("cant_move",self.cant_move)

# class Animal(Parent_organism):
#     def __init__(self, living_thing, growth, respiration):
#         super().__init__(living_thing, growth, respiration, move)
#         self.move = move

#         def show(self):
#             print("move" , self.move)

class Organism:
    def __init__(self, name):
        self.name = name
        
    def show(self):
        print("Name:", self.name)
        


class Plant(Organism):
    def __init__(self, name, type):
        super().__init__(name)   # call parent constructor
        self.type = type

    def display(self):
        print(self.name, "is a plant of type", self.type)



class Animal(Organism):
    def __init__(self, name, habitat):
        super().__init__(name)
        self.habitat = habitat

    def info(self):
        print(self.name, "lives in", self.habitat)



class Herbivore(Animal):
    def __init__(self, name, habitat):
        super().__init__(name, habitat)

    def eat(self):
        print(self.name, "eats plants")


class Carnivore(Animal):
    def __init__(self, name, habitat):
        super().__init__(name, habitat)

    def eat(self):
        print(self.name, "eats meat")

P = Plant("Rose", "Flower")
h = Herbivore("Cow", "land")
c = Carnivore("Lion", "Forest")

P.show()
P.display()

h.info()
h.eat()

c.info()
c.eat()

# encapsulation :- Hide the energy level of organism . It should only decrease over time . 
        



    
