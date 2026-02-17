from parent_class import Parent
from typing import overload

class child_surcharge(Parent):

    def __init__(self, _age):
        super().__init__(_age)

    def greet(self): #pas besoin de mot clé pour override une fonction ni de virtual ou autre
                     #tant qu'elle est accessible on peut le recréer ce qui l'override
        print("new override")

    @overload
    def check_id(self, _id: int):
        print("int id ")

    @overload
    def check_id(self, _id: str):
        print("str id")

    def check_id(self, _id):
        print(_id)