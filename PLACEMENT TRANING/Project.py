from abc import ABC, abstractmethod


class Organism(ABC):
    def __init__(self, name, energy):
        self.name = name
        self.__energy = energy   # it make private of energy . 

    def get_energy(self):
        return self.__energy

    def change_energy(self, val):
        self.__energy += val

    @abstractmethod     # every organism must be act 
    def act(self, world):
        pass

    @abstractmethod    
    def move(self):
        pass

class Plant(Organism):
    def act(self, world):
        self.change_energy(1)  # grows

    def move(self):
        pass   # no movement

class Animal(Organism):
    def move(self):
        print(self.name, "moves")

    def act(self, world):
        self.move()
        self.change_energy(-1)



class Herbivore(Animal):
    def act(self, world):
        super().act(world)

        for org in world:
            if isinstance(org, Plant):
                print(self.name, "eats", org.name)
                org.change_energy(-2)
                self.change_energy(+2)
                break



class Carnivore(Animal):
    def act(self, world):
        super().act(world)

        for org in world:
            if isinstance(org, Herbivore):
                print(self.name, "hunts", org.name)
                org.change_energy(-3)
                self.change_energy(+3)
                break

world = [
    Plant("Grass", 5),
    Herbivore("Deer", 10),
    Carnivore("Lion", 15)
]

for turn in range(3):
    print("\nTurn", turn+1)

    for org in world:
        org.act(world)

    for org in world:
        print(org.name, "Energy:", org.get_energy())