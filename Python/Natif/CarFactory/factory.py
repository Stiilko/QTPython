import utils

class Factory:
    def __init__(self, _name):
        self.stock = []
        self._name = _name

    def display_stock(self):
        _count = 0
        for i in self.stock:
            _count += 1
            print(f"[{_count}] - {i}")
            utils.wait_any_key()

    def create(self):
        print("start creation process")