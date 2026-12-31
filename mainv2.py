from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel
import sqlite3

clientes = []
app = FastAPI()

class Cliente(BaseModel):
    nombre : str
    edad : int
    sexo : str
    


# Funciones de la database
def insertar_clientes(id_cliente,nombre,edad,sexo):
    conexion = sqlite3.connect('clientes.db')
    cursor = conexion.cursor()
    cursor.execute('''Insert into clientes (id,nombre,edad,sexo)
                      Values ((?),(?),(?),(?))''',(id_cliente,nombre,edad,sexo))
    conexion.commit()
    conexion.close()
    
def obtener_clientes():
    conexion = sqlite3.connect('clientes.db')
    cursor = conexion.cursor()
    cursor.execute('Select * from clientes')
    clientes = cursor.fetchall()
    conexion.close()
    return clientes
##
@app.get("/")
def inicio():
    return {"mensaje": "Mi primera API con FastAPI"}

@app.post('/cliente/{id_cliente}')
def crear_cliente(id_cliente : int, cliente: Cliente):
    insertar_clientes(id_cliente,cliente.nombre,cliente.edad,cliente.sexo)
    
    return {
        'message' : 'Cliente creado con exito',
        'id' : id_cliente,
        'nombre' : cliente.nombre,
        'edad' : cliente.edad,
        'sexo' : cliente.sexo
    }
    
@app.get('/cliente')
def obtener_cliente():
    clientes = []
    iterable = obtener_clientes()
    for i in iterable:
        clientes.append({'id' : i[0], 'nombre' : i[1], 'edad' : i[2], 'sexo' : i[3]})
    return {
        'Clientes' : clientes
    }
    
    
    
if __name__ == "__main__":
    uvicorn.run("mainv2:app", host="127.0.0.1", port=8000, reload=True)