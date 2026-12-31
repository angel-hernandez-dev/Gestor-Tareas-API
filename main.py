from fastapi import FastAPI,HTTPException
import database
import models
from exceptions import ErrorBaseDeDatos
import uvicorn


app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "Mi primera API con FastAPI"}
    
@app.post("/tareas",response_model=models.TareaCreadaResponse,status_code=201)
def crear_tarea(tarea: models.Tarea):
    try:
        id_tarea = database.crear_tareas(tarea.titulo)
    except ErrorBaseDeDatos:
         raise HTTPException(
            status_code=500,
            detail="Internal database error")
         
         
    mensaje = 'Tarea creada con exito'
    return {
    "mensaje" : mensaje,
    "id": id_tarea,
    "titulo": tarea.titulo,
    "completada" : tarea.completada

}

@app.get("/tareas",response_model=list[models.TareaResponse])
def obtener_tareas():
    try:
        tareas = database.obtener_tareas()
    except ErrorBaseDeDatos:
         raise HTTPException(
            status_code=500,
            detail="Internal database error")
          
    retorno = []
    for i in tareas:
        retorno.append({'id' : i[0], 'titulo' : i[1], 'completada' : bool(i[2])})
    
    return(retorno)
@app.get('/tareas/{id_tarea}', response_model=models.TareaResponse)
def obtener_tareas_id(id_tarea : int):
    try:
        tarea = database.obtener_tarea(id_tarea)
    except ErrorBaseDeDatos:
         raise HTTPException(
            status_code=500,
            detail="Internal database error")
         
    if tarea is None:
        raise HTTPException(status_code=404,detail='La terea no fue encontrada')
    return {
        'id' : tarea[0],
        'titulo' : tarea[1],
        'completada' : bool(tarea[2])
    }  
    
@app.put('/tareas/{id_tarea}')
def actualizar_tarea(id_tarea : int, tarea : models.Tarea):
    try:
        codigo = database.actualizar_tarea(id_tarea,tarea.titulo,tarea.completada)
    except ErrorBaseDeDatos:
         raise HTTPException(
            status_code=500,
            detail="Internal database error")
         
    if codigo == 0:
        raise HTTPException(status_code=404,detail='No se encontro el id')
    return{
        'Mensaje' : 'Tarea actulizada con exito'
    }

@app.delete('/tareas/{id_tarea}',status_code=204)
def eliminar_tarea(id_tarea : int):
    try:
        codigo = database.eliminar_tarea(id_tarea)
    except ErrorBaseDeDatos:
         raise HTTPException(
            status_code=500,
            detail="Internal database error")
         
    if codigo == 0:
        raise HTTPException(status_code=404,detail='No se encontro el id')
    
    return
        
    

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
