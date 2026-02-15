import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QHBoxLayout, QVBoxLayout, QMessageBox

class Ventana(QWidget):

    def __init__(self):
        super().__init__()
        self.inicializarUI()
    
    def inicializarUI(self):
        self.setMinimumWidth(400)
        self.setMinimumHeight(235)
        self.setWindowTitle("reproductor")
        self.generar_formulario()
        self.show()

    def generar_formulario(self):
         
        boton1 = QPushButton("boton #1")
        boton2 = QPushButton("boton #2")
        boton3 = QPushButton("boton #3")
        boton4 = QPushButton("boton #4")
        
        boton1.clicked.connect(self.imprimir_nombre_boton)
        boton2.clicked.connect(self.imprimir_nombre_boton)
        boton3.clicked.connect(self.imprimir_nombre_boton)
        boton4.clicked.connect(self.imprimir_nombre_boton)
        

        layout = QVBoxLayout()
        layout.addWidget(boton1)
        layout.addWidget(boton2)
        layout.addWidget(boton3)
        layout.addWidget(boton4)
        
        self.setLayout(layout)

    def imprimir_nombre_boton(self):
        boton = self.sender()
        QMessageBox.information(self,
                                "boton press", 
                                f"se le dio click al boton {boton.text()}",
                                QMessageBox.StandardButton.Ok,
                                QMessageBox.StandardButton.Ok)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = Ventana()
    sys.exit(app.exec())

























