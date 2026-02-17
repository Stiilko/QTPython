from contact import Contact #Du fichier contact j'importe ma class Contact
import msvcrt

class Repertory:
    all_contacts = []
    def __init__(self):
        pass

    def add_contact(self):
        self.all_contacts.append(self.create_contact())

    def remove_contact(self, _index):
        if(_index <= 0 or _index > len(self.all_contacts)):
            return
        self.all_contacts.pop(_index - 1)

    def display_all_contacts(self, _use_validation_to_pass = True):
        _count = 0
        for i in self.all_contacts:
            _count += 1
            print (f"{_count} - {i}")
            if _use_validation_to_pass:
                print("Press any key to continue.")
                msvcrt.getch()


    def create_contact(self):
        _contact_first_name = input("Enter new contact first name : ")
        _contact_last_name = input("Enter new contact last name : ")
        _contact_mail = input("Enter new contact mail : ")
        _is_valid = False
        while not _is_valid:
            _contact_age = input("Enter new contact age :")
            _is_valid = _contact_age.isdigit()
            if not _is_valid:
                print("Inalid entry, please retry \n")
            else:
                _valid_age =int(_contact_age)
        return Contact(_contact_first_name, _contact_last_name, _contact_age, _contact_mail)