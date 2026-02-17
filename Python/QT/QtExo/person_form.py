from PySide2.QtWidgets import*
from person import Person

class PersonInfoWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Person Info Window")
        self.all_person = []
    
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.first_name_label = QLabel("First Name :")
        self.last_name_label = QLabel("Last Name :")
        self.age_label = QLabel("Age :")

        self.first_name_line_edit = QLineEdit()
        self.last_name_line_edit = QLineEdit()
        self.age_line_edit = QLineEdit()

        self.first_name_line_edit.textChanged.connect(self.set_fname)

        global_layout = QHBoxLayout()
        main_layout = QVBoxLayout()
        first_name_layout = QVBoxLayout()
        last_name_layout = QVBoxLayout()
        age_layout = QVBoxLayout()


        first_name_layout.addWidget(self.first_name_label)
        first_name_layout.addWidget(self.first_name_line_edit)

        last_name_layout.addWidget(self.last_name_label)
        last_name_layout.addWidget(self.last_name_line_edit)

        age_layout.addWidget(self.age_label)
        age_layout.addWidget(self.age_line_edit)


        main_layout.addLayout(first_name_layout)
        main_layout.addLayout(last_name_layout)
        main_layout.addLayout(age_layout)

        button_layout = QHBoxLayout()
        self.add_person_button = QPushButton("Add person")
        self.display_person = QPushButton("Display All")

        button_layout.addWidget(self.add_person_button)
        button_layout.addWidget(self.display_person)
        main_layout.addLayout(button_layout)

        self.add_person_button.clicked.connect(self.register_person)
        self.display_person.clicked.connect(self.update_list_view)

        global_layout.addLayout(main_layout)
        self.list_widget = QListWidget()
        global_layout.addWidget(self.list_widget)

        central_widget.setLayout(global_layout)

        

    def register_person(self):
        _fname = self.first_name_line_edit.text()
        _lname = self.last_name_line_edit.text()
        _age = int(self.age_line_edit.text())

        self.all_person.append(Person(_fname, _lname, _age))
        self.clear_form()


    def clear_form(self):
        self.first_name_line_edit.clear()
        self.last_name_line_edit.clear()
        self.age_line_edit.clear()

    def display_all_person(self):
        for _person in self.all_person:
            self.list_widget.addItem()

    def set_fname(self, _text):
        print(_text)

    def update_list_view(self):
        self.list_widget.clear()
        _count = 0
        for _person in self.all_person:
            _count += 1
            self.list_widget.addItem(f"[{_count}] => {_person}")

    





app = QApplication([])
window = PersonInfoWindow()
window.show()
app.exec_()