from fastapi import FastAPI, HTTPException, status
from typing import List
from database2 import obtene_coneccion,inicializar_db
from schema import EquipoCrear, Equiporespuesta
import sqlite3

app = FastAPI(title="API con SQULite nativo")

inicializar_db()

@app.get("/")
def ruta_raiz():
    return{"mensaje ": "API conectada a la bd"}

@app.get("/aprendices", response_model =List[Equiporespuesta])
def obtener_aprendices():
    """
    obtener todos los equipos usando select
    """
    with obtene_coneccion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM equipo")
        filas = cursor.fetchall()
        return [dict(fila) for fila in filas]

@app.post("/aprendices", response_model=Equiporespuesta, 
status_code= status.HTTP_201_CREATED)
def crear_equipo(equipo: EquipoCrear):
    with obtene_coneccion() as conexion:
        cursor = conexion.cursor()
        try:
            query="INSERT INTO equipo (nombe,documento,programa)VALUES (?,?,?)"
            cursor.execute(query, (equipo.nombre , equipo.documento,
            equipo.programa))
            conexion.commit()

            #obtener el id del nuevo equipo
            nuevo_id = cursor.Lastrowid

            return{**equipo.model_dump(), "id": nuevo_id}

        except sqlite3.IntegrityError:
            raise HTTPException(
                status_code=400, 
                detail="el documento ingresado ya existe" 
            )


    

