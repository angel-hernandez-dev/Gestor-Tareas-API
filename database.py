import sqlite3
from exceptions import ErrorBaseDeDatos

def obtener_conexion():
    try:
        return sqlite3.connect("tareas.db")
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        raise ErrorBaseDeDatos("Error connecting to database")

    


def crear_tareas(titulo):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        
        cursor.execute(
        "INSERT INTO Tareas (titulo) VALUES (?)",
        (titulo,))
        id = cursor.lastrowid
        conexion.commit()
    except sqlite3.Error as e:
            print(f"Database error: {e}")
            raise ErrorBaseDeDatos('Error de conexion con la base de datos')
    finally:
        if conexion is not None:
            conexion.close()
    return id


def obtener_tareas():
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute('select * from Tareas')
        tareas = cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        raise ErrorBaseDeDatos('Error de conexion con la base de datos')
        
    finally:
        if conexion is not None:
            conexion.close()
    return tareas

def obtener_tarea(id_tarea):
    conexion = None
    try:
        tarea = None
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute('Select * from Tareas where id = ? ',
        (id_tarea,)
        )
        tarea = cursor.fetchone()
    except sqlite3.Error as e:
            print(f"Database error: {e}")
            raise ErrorBaseDeDatos('Error de conexion con la base de datos')
    finally:
        if conexion is not None:
            conexion.close()
        
        
    return tarea


def actualizar_tarea(id_tarea,titulo,completada):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute('Update Tareas set titulo = ?, completada = ? where id = ?',(titulo,completada,id_tarea))
        filas_actualizadas = cursor.rowcount
        conexion.commit()
    except sqlite3.Error as e:
            print(f"Database error: {e}")
            raise ErrorBaseDeDatos('Error de conexion con la base de datos')
    finally:
        if conexion is not None:
            conexion.close()
        
    return filas_actualizadas


def eliminar_tarea(id_tarea):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute('DELETE FROM Tareas WHERE id = ?', (id_tarea,))
        fue_borrado = cursor.rowcount
        conexion.commit()
    except sqlite3.Error as e:
            print(f"Database error: {e}")
            raise ErrorBaseDeDatos('Error de conexion con la base de datos')
    finally:
        if conexion is not None:
            conexion.close()
        
    return fue_borrado
    

        