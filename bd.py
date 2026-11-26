# bd.py (nuevo)
import sqlite3
RUTA = "tareas.db"
def ejecutar_sql(sql, valores=()):
    # Abre la conexión con la base de datos (si el archivo no existe, lo crea)
    conexion = sqlite3.connect(RUTA)
    # Ejecuta la consulta, con los valores en el lugar de los ?
    cursor = conexion.execute(sql, valores)#.fetchall()  
    # Lee todas las filas del resultado ([] si la consulta no devuelve filas)
    filas = cursor.fetchall()
    # Confirma los cambios: sin esto, no se guardan
    conexion.commit()
    # Cierra la conexión
    conexion.close()
    return filas
def crear_bd():
    ejecutar_sql("CREATE TABLE IF NOT EXISTS tareas (id INTEGER PRIMARY KEY AUTOINCREMENT, texto TEXT NOT NULL)")
def insertar_tarea(texto):
    ejecutar_sql("INSERT INTO tareas (texto) VALUES (?)", (texto,))
def obtener_tareas():
    filas = ejecutar_sql("SELECT texto FROM tareas ORDER BY id")
    return [fila[0] for fila in filas]