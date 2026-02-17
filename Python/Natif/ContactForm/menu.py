from selection import Selection
from repertory import Repertory
import time 
import os

class Menu:

    selections = []
    repertory = None

    def __init__ (self, _repertory):
        self._repertory = _repertory
        self.init(_repertory)
        self.show_menu()

    def init(self, _repertory):
        self.selections.append(Selection("Add Contact", _repertory.add_contact))
        self.selections.append(Selection("Remove Contact", self.remove))
        self.selections.append(Selection("Display Contact", _repertory.display_all_contacts))
        self.selections.append(Selection("Exit", self.exit_menu))

    def show_menu(self):
        os.system('cls')
        _count = 0 
        for i in self.selections:
            _count += 1 
            print (f"{_count} - {i}")
        _str_index = input("enter the index of the selected menu option : ")
        _is_valid = _str_index.isdigit()

        if not _is_valid:
            print("Invalid entry, retry")
            time.sleep(2)
            self.show_menu()
            return
    
        self.select(int(_str_index))


    def select(self, _index):
        if _index <= 0 or _index > len(self.selections):
            self.show_menu()
            return
        self.selections[_index - 1].callback()
        self.show_menu()

    def remove(self):
        if len(self.repertory.all_contacts) > 1:
            print("No contact Found, return to menu")
            time.sleep(2)
            return
        os.system('cls')
        self.repertory.display_all_contacts(False)
        _index_to_remove = input("enter the index of the contact to remove : ")
        _is_valid = _index_to_remove.isdigit()
        if not _is_valid:
            print("Invalid index, retry")
            time.sleep(2)
            self.remove()
            return
        _index = int(_index_to_remove)
        self.repertory.remove_contact(_index)

    def exit_menu(self):
        quit()