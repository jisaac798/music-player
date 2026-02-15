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
        mensaje_principal = QLabel("Por favor ingrese sus datos")  
        nombre_label = QLabel("nombre:")
        nombre_label.setFixedWidth(60)
        self.nombre_label = QLineEdit()
        apellido_label = QLabel("apellido:")
        apellido_label.setFixedWidth(60)
        self.apellido_label = QLineEdit()
        edad_label = QLabel("edad:")
        edad_label.setFixedWidth(60)
        self.edad_label = QLineEdit()
        correo_label = QLabel("correo:")
        correo_label.setFixedWidth(60)
        self.correo_label = QLineEdit()
        direccion_label = QLabel("Direccion:")
        direccion_label.setFixedWidth(60)
        self.direccion_label = QLineEdit()
        telefono_label = QLabel("telefono:")
        telefono_label.setFixedWidth(60)
        self.telefono_label = QLineEdit()
        enviar_boton = QPushButton("enviar")

        vertical_layout_main = QVBoxLayout()
        layout_h1 = QHBoxLayout()
        layout_h2 = QHBoxLayout()
        layout_h3 = QHBoxLayout()
        
        
        layout_h1.addWidget(nombre_label)
        layout_h1.addWidget(self.nombre_label)
        layout_h1.addWidget(apellido_label)
        layout_h1.addWidget(self.apellido_label)

        layout_h2.addWidget(edad_label)
        layout_h2.addWidget(self.edad_label)
        layout_h2.addWidget(correo_label)
        layout_h2.addWidget(self.correo_label)

        layout_h3.addWidget(direccion_label)
        layout_h3.addWidget(self.direccion_label)
        layout_h3.addWidget(telefono_label)
        layout_h3.addWidget(self.telefono_label)

        vertical_layout_main.addWidget(mensaje_principal)
        vertical_layout_main.addLayout(layout_h1)
        vertical_layout_main.addLayout(layout_h2)
        vertical_layout_main.addLayout(layout_h3)
        vertical_layout_main.addWidget(enviar_boton)

        self.setLayout(vertical_layout_main)


        

       


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = Ventana()
    sys.exit(app.exec())

























