from PySide6.QtWidgets import QApplication
from ventana import VentanaTodo
import bd

bd.crear_bd()
app = QApplication()
ventana = VentanaTodo()
ventana.show()
app.exec()
