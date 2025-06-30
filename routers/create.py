# Importaciones
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import JSONResponse
from schemas.productos import Producto
from schemas.empleados import UsuariosDB
from data.database import lista_articulos, lista_empleados

# Instancia del router
create = APIRouter()

# Añadir Producto
@create.post("/productos/", tags=["Agregar Producto"])
async def post_new_producto(producto: Producto):
    found = lista_articulos.find_one({"id": producto.id})
    
    if found:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"message": f"El producto con el id {producto.id} ya existe."}
        )
    else:
        lista_articulos.insert_one(producto.dict())
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={"message": f"Producto {producto.nombre} con id {producto.id} añadido exitosamente."}
        )

# Añadir Usuario
@create.post("/usuarios/", tags=["Agregar Usuario"])
async def post_new_usuario(usuario: UsuariosDB):
    found = lista_empleados.find_one({"id": usuario.id})
    
    if found:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"message": f"El empleado con el id {usuario.id} ya existe."}
        )
    else:
        lista_empleados.insert_one(usuario.dict())
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={"message": f"Empleado {usuario.nombre} con id {usuario.id} añadido exitosamente."}
        )