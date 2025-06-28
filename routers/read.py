from fastapi import APIRouter, HTTPException, status, Depends
from data.database import lista_articulos, lista_empleados

# Definición del router
read = APIRouter()

# Obtener todos los artículos
@read.get("/articulos", tags=["Obtener Artículos"])
async def get_articulos():
    return list(lista_articulos.find({},{"_id": 0}))

# Obtener un artículo por ID
@read.get("/articulos/id", tags=["Obtener Artículo"])
async def get_articulo_by_id(id: int):
    articulo = list(lista_articulos.find({"id": id}, {"_id": 0}))
    if not articulo:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = {"message": f"Artículo con ID {id} no encontrado."}
        )
    else:
        return list(articulo)[0]

# Obtener todos los empleados
@read.get("/empleados", tags=["Obtener Empleados"])
async def get_empleados():
    return list(lista_empleados.find({}, {"_id": 0}))

# Obtener un empleado por ID
@read.get("/empleados/id", tags=["Obtener Empleado"])
async def get_empleado_by_id(id: int):
    empleado = list(lista_empleados.find({"id": id}, {"_id": 0}))
    if not empleado:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = {"message": f"Empleado con ID {id} no encontrado."}
        )
    else:
        return list(empleado)[0]