from pydantic import BaseModel

class Tarea(BaseModel):
    titulo: str
    completada: bool = False
    
class TareaResponse(BaseModel):
    id :  int
    titulo : str
    completada : bool
    
class TareaCreadaResponse(BaseModel):
    mensaje: str
    id: int
    titulo: str
    completada: bool
