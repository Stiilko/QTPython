from PySide2.QtWidgets import *

#structure minimale d'une appli PySide2

# app = QApplication([])# creer une instance qui gere la boucle d'evenement (obligatoire)

# label = QLabel("Bonjour PySide2") #affiche le label
# label.show()
# app.exec_() #demarre la boucle d'action d'utilisateur

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(" My Custome Window")

        
        
        #creation widget
        self.button = QPushButton("click me")
        self.button.clicked.connect(self.on_button_clicked)

        self.label = QLabel ("Default text")
        self.label.setAlignment()

        #creationd'un layout vertical
        _layout = QVBoxLayout()
        _layout.addWidget(self.label)
        _layout.addWidget(self.button)

        #création d'un widget central
        _central_widget = QWidget()
        _central_widget.setLayout(_layout)

        self.setCentralWidget(_central_widget)

    def on_button_clicked(self):
        print("clicked ! ")


        

app = QApplication([])
window = MainWindow()
window.showFullScreen()
app.exec_()

