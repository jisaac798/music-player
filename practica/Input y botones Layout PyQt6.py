import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QHBoxLayout

class Ventana(QWidget):

    def __init__(self):
        super().__init__()
        self.inicializarUI()
    
    def inicializarUI(self):
        self.setMinimumWidth(400)
        self.setWindowTitle("reproductor")
        self.generar_formulario()
        self.show()

    def generar_formulario(self):
         
        correo_label = QLabel('Correo Electrónico:')
        correo_input = QLineEdit()
        enviar_button = QPushButton("Enviar")
        layout = QHBoxLayout()
        layout.addWidget(correo_label)
        layout.addWidget(correo_input)
        layout.addWidget(enviar_button)
        self.setLayout(layout)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = Ventana()
    sys.exit(app.exec())

























