class Person:
    def __init__(self, _first_name, _last_name, _age):
        self.first_name = _first_name
        self._last_name = _last_name
        self.age = _age

    def __str__(self):
        return f"{self.first_name} - {self._last_name} - {self.age} years old"
        