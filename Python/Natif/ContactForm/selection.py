class Selection : 

    def __init__(self, title, callback):
        self.title = title
        self.callback = callback

    def __str__(self):
        return self.title
        