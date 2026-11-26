from PySide6.QtWidgets import QLineEdit, QListWidget, QPushButton, QVBoxLayout, QWidget
import bd
class VentanaTodo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TodoDI")
        self.resize(400, 300)
        self.campo = QLineEdit()
        self.campo.setStyleSheet("background-color: orange")
        self.boton = QPushButton("Añadir tarea")
        self.boton.setStyleSheet("color: white; background-color: blue")

        self.lista = QListWidget()
        self.lista.setStyleSheet("color: black; background-color: lightgray")
        capa = QVBoxLayout(self)
        capa.addWidget(self.campo)
        capa.addWidget(self.boton)
        capa.addWidget(self.lista)
        self.boton.clicked.connect(self.anadir_tarea)
        for texto in bd.obtener_tareas():
            self.lista.addItem(texto)
        
    def anadir_tarea(self):
        texto = self.campo.text().strip()
        if texto:
            bd.insertar_tarea(texto)
            self.lista.addItem(texto)
            self.campo.clear()