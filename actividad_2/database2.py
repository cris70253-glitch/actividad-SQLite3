import sqlite3
DATABASE_NAME='equipos.db'

def obtene_coneccion():
    """
       crear una coneccion con la base de datos y retonarla en forma de 
       diccionario
    """

    conexion = sqlite3.connect(DATABASE_NAME)
    conexion.row_factory =sqlite3.Row
    return conexion

def inicializar_db():
    """crear las tablas necesarias si es que no existen"""
    with obtene_coneccion() as conexion:
        cursor = conexion.cursor() 
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS aprendiz(
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              titulo TEXT NOT NULL,
               lenjuage UNIQUE NOT NULL,
              horas TEXTO NOT NULL,
              disponible BOOLEAN DEFAULT 1
            )
        """ )
