from PySide2.QtWidgets import *
from repertory import Repertory



class MainWindow(QMainWindow):



    def __init__(self):
        super().__init__()
        self.setWindowTitle(" Class room window")

        
        
        #creation widget
        self.button_display = QPushButton("display list")
        #self.button_display.clicked.connect(self.on_button_clicked)
        self.Label_name = QLabel("Name")
        self.Label_last_name = QLabel("Last Name")
        self.Label_age = QLabel("Age")
        self.line_edit_name = QLineEdit()
        self.line_edit_age = QLineEdit()
        self.line_edit_last_name = QLineEdit()
        self.button_register = QPushButton("Register new person")
        self.button_register.clicked.connect(self.register)
        self.button_create = QPushButton("Create new person")
        self.button_create.clicked.connect(self.create)

        

        #creationd'un layout vertical
        _layout = QVBoxLayout()
        _layout.addWidget(self.Label_name)
        _layout.addWidget(self.line_edit_name)
        _layout.addWidget(self.Label_last_name)
        _layout.addWidget(self.line_edit_last_name)
        _layout.addWidget(self.Label_age)
        _layout.addWidget(self.line_edit_age)
        _layout.addWidget(self.button_create)
        _layout.addWidget(self.button_register)
        _layout.addWidget(self.button_display)

        #création d'un widget central
        _central_widget = QWidget()
        _central_widget.setLayout(_layout)

        self.setCentralWidget(_central_widget)

    def on_button_clicked(self):
        print()

    def create(self):
        print("create")

    def register(self):
        print("register")

        

app = QApplication([])
window = MainWindow()
window.show()
app.exec_()