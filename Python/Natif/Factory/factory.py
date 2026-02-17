from car import Car

class Factory:
    all_cars = []
    def __init__(self):
        pass

    def add_car(self):
        self.all_cars.append(self.create_contact())

    def remove_car(self, _index):
        if(_index <= 0 or _index > len(self.all_contacts)):
            return
        self.all_cars.pop(_index - 1)

    def display_all_contacts(self):
        _count = 0
        for i in self.all_contacts:
            _count += 1
            print (f"{_count} - {i}")


    def create_car(self):
        _car_color = input("Enter a color : ")
        _is_valid = False
        while not _is_valid:
            _door_number = input("Enter Door number :")
            _is_valid = _door_number.isdigit()
            if not _is_valid:
                print("Inalid entry, please retry \n")
            else:
                _valid_age =int(_door_number)
        return Car(_car_color, _door_number)