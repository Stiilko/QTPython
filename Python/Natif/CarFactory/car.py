from vehicle import Vehicle
class Car(Vehicle):

    def __init__(self, _wheel_number, _doors, _color, _brand):
        super().__init__(_wheel_number)
        self.doors = _doors
        self.color = _color
        self.brand = _brand

    def __str__(self):
        return f"This is a ar with {self.wheel_number} wheels" \
        f"and {self.doors} doors - {self.color} paint - with the {self.brand} logo"