class Menu_Selection:
    
    def __init__(self, _label, _callback):
        self.label = _label
        self.callback = _callback
    
    def __str__(self):
        return self.label

    def execute(self):
        self.callback()