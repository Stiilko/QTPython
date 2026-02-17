class Parent:
    name = "test" #attribut de classe #protected (convention)

    def __init__(self, _age):
        self.age = _age #attribut d'instance (unique a chaque instance)
        self.__secret = "secret" #normalement concidéré comme du privé

    def greet(self):
        print(f"hello I am {self.name}")

    def get_secret(self): #par convention on devrait faire ca, (en théorie)
        return self.__secret
    
class Child(Parent):
    
    def __init__(self, _name, _age):
        super().__init__(_age) #call parent constructor 
        self.name = _name
        print("this is a child class")

    def display_attributes(self):
        print(self.age)
        #print(self.__secret) #pas accessible, génère une erreur, car le name mangling fait que le child ne possède pas la variable 
        print(self._Parent__secret) #fonctionne car on cherche le nom déformé par le private __ hérité du parent (_classname_Varname)

    def test(self):
        super().greet()
        