from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

#creamos la clase libro como modelo
class Libro(BaseModel):
    id: Optional[int] = None
    titulo: Optional[str] = None
    categoria: str
    disponible: Optional[bool] = False

biblioteca_db = []

#post para crear libros, recibe un libro y lo agrega a la base de datos simulada
@app.post("/libros/")
async def agregar_libro(libro: Libro):
    biblioteca_db.append(libro)
    return {"mensaje": "Libro agregado exitosamente", "libro": libro.titulo}

#obtener_libros es un get que devuelve la lista de libros en la base de datos simulada
@app.get("/libros/")
async def obtener_libros():
    return biblioteca_db


#obtener_libro es un get que recibe un id de libro y devuelve el libro correspondiente si se encuentra en la base de datos simulada
# o un mensaje de error si no se encuentra
@app.get("/libros/{libro_id}")
async def obtener_libro(libro_id: int):
    for libro in biblioteca_db:
        if libro.id == libro_id:
            return libro
    return {"mensaje": "Libro no encontrado"}

#actualizar_libro es un put que recibe un id de libro y un libro actualizado, busca el libro correspondiente en la base de datos simulada y 
#lo actualiza con los nuevos datos, o devuelve un mensaje de error si no se encuentra el libro
@app.put("/libros/{libro_id}")
async def actualizar_libro(libro_id: int, libro_actualizado: Libro):
    for index, libro in enumerate(biblioteca_db):
        if libro.id == libro_id:
            biblioteca_db[index] = Libro(
                id=libro.id,  # Preserve the original ID
                titulo=libro_actualizado.titulo,
                categoria=libro_actualizado.categoria,
                disponible=libro_actualizado.disponible
            )
            return {"mensaje": "Libro actualizado exitosamente", "libro": libro_actualizado.titulo}
    return {"mensaje": "Libro no encontrado"}

#actualizar_disponibilidad es un put que recibe un id de libro y un booleano de disponibilidad
@app.put("/libros/{libro_id}/disponibilidad")
async def actualizar_disponibilidad(libro_id: int, disponible: bool):
    for libro in biblioteca_db:
        if libro.id == libro_id:
            libro.disponible = disponible
            estado = "disponible" if disponible else "no disponible"
            return {"mensaje": "Disponibilidad actualizada exitosamente", "libro": libro.titulo, "estado": estado}
    return {"mensaje": "Libro no encontrado"}

#eliminar_libro es un delete que recibe un id de libro, busca el libro correspondiente en la base de datos simulada y lo elimina si se encuentra,
# o devuelve un mensaje de error si no se encuentra
@app.delete("/libros/{libro_id}")
async def eliminar_libro(libro_id: int):
    for index, libro in enumerate(biblioteca_db):
        if libro.id == libro_id:
            biblioteca_db.pop(index)
            return {"mensaje": "Libro eliminado exitosamente"}
    return {"mensaje": "Libro no encontrado"}

#probar ruleset