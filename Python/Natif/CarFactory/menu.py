import utils
from menu_selection import Menu_Selection

class Menu:

    def __init__(self, _owner):
        self.owner = _owner
        self.content = []
        self.current_selection = None

    def add_menu_selection(self, _menu_selection):
        self.content.append(_menu_selection)

    def init_menu(self):
        self.add_menu_selection(Menu_Selection("Create Car", self.owner.create))
        self.add_menu_selection(Menu_Selection("Display stock", self.owner.display_stock))
        self.add_menu_selection(Menu_Selection("Exit", quit))

    def display_menu(self):
        utils.clear_screen()
        _count = 0
        for _selection in self.content:
            _count += 1
            print (f"{_count} - {_selection}")
        self.select_option()


    def select_option(self):
        _index = utils.input_int("Enter the option you want to execute : ") -1
        if _index < 0 or _index >= len(self.content):
            print("invalid index")
            self.select_option()
            return
        self.current_selection = self.content[_index]
        self.current_selection.execute()
        print("Returning to menu... Please wait !")
        utils.wait(2)
        self.display_menu()

    def run(self):
        self.display_menu()

    