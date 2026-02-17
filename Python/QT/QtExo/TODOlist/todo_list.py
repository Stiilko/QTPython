class Todolist:
    def __init__(self, _first_name, _task, _duration):
        self.first_name = _first_name
        self.task = _task
        self.duration = _duration

    def __str__(self):
        return f"{self.first_name} - {self.task} - {self.duration}"