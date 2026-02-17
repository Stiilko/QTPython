from factory import Factory
from car import Car
import utils
from enum import Enum, auto, unique

class Color(Enum):
    BLACK = 0
    GREEN = 1
    RED = 2
    BLUE = 3
    GREY = 4
    MAX = auto()

@unique # assure qu'aucun index d'enum n'est en double
class Brand(Enum):
    MERCEDES = 0
    BMW = 1
    AUDI = 2
    PEUGEOT = 3
    CITROEN = 4
    RENAULT = 5
    MAX = auto()


class Car_Factory(Factory):

    factoryid = 0
    def __init__(self, _name):
        super().__init__(_name)

    def create(self):
        super().create()
        _doors = self.select_door_amouth()
        _color = self.select_color()
        _brand = self.select_brand()
        print("Crafting completed")
        _car = Car(4, _doors, _color, _brand)
        self.stock.append(_car)
        return _car


    def select_door_amouth(self):
        _doors = utils.input_int("Enter the door amouth for the car : ")
        _doors = utils.ternary_clamp(3, 5, _doors)
        return _doors

    def select_color(self):
        for i in Color:
            if i.value >= Color.MAX.value:
                break
            print(f"{i.value + 1} - {i.name}")
        _index  = utils.input_int("Choose the car's color : ") - 1
        _index = utils.ternary_clamp(0, Color.MAX.value -1, _index)
        return Color(_index).name

    def select_brand(self):
        for _brand in Brand:
            if _brand.value != Brand.MAX.value:
                print(f"{_brand.value + 1} - {_brand.name}")
        #[print(f"{_brand.value + 1} - {_brand.name}") for _brand in Brand if _brand.value != Brand.MAX.value]  
        # #affichage de l'enum en une seule ligne (créé une liste inutile)
        _index  = utils.input_int("Choose the car's brand : ") - 1
        _index = utils.ternary_clamp(0, Brand.MAX.value -1, _index)
        return Brand(_index).name

    # car_number = 0 #attribut de classe

    # def __init__(self, _name):
    #     super().__init__(_name)
    #     Car_Factory.car_number += 1

    # @classmethod est dans le parent mais cls recupere le type et je peux l'utiliser dans les enfants
    # def display_car_number(cls):
    #     print(f"car number : {cls.car_number}") 

    # @staticmethod
    # def addition(a, b):
    #     return a + b

#     @property
#     def name(self):
#         return self._name + "slt"
    

#     @name.setter
#     def name(self, _value):
#         if len(_value) > 4:
#             self._name = "toto"
#             return
#         self._name = "this is a name"


# f = Car_Factory("Factory")
# print(f.name)
# f.name = "long name"
# print(f.name)
# f.name = "slt"
# print(f.name)