class Custom:
    def __init__(self, _color, _door_number):
        self.color = _color
        self.door_number = _door_number

    def __str__(self):
        return f"Voiture de couleur {self.color} \n nombre de porte {self.door_number}"