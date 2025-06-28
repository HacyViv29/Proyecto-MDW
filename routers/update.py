# Importaciones
from fastapi import APIRouter, HTTPException, status
from schemas.productos import Producto
from schemas.empleados import Usuario
from data.database import lista_articulos, lista_empleados

# Instancia del router
update = APIRouter()

# Actualizar Producto
@update.put("/productos/", tags=["Actualizar Producto"])
async def put_producto(producto: Producto):
    found = lista_articulos.find_one({"id": producto.id})
    
    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": f"El producto con el id {producto.id} no existe."}
        )
    else:
        lista_articulos.update_one({"id": producto.id}, {"$set": producto.dict()})
        raise HTTPException(
            status_code=status.HTTP_200_OK,
            detail={"message": f"Producto {producto.nombre} con id {producto.id} actualizado exitosamente."}
        )

# Actualizar Usuario
@update.put("/usuarios/", tags=["Actualizar Usuario"])
async def put_usuario(usuario: Usuario):
    found = lista_empleados.find_one({"id": usuario.id})
    
    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": f"El empleado con el id {usuario.id} no existe."}
        )
    else:
        lista_empleados.update_one({"id": usuario.id}, {"$set": usuario.dict()})
        raise HTTPException(
            status_code=status.HTTP_200_OK,
            detail={"message": f"Empleado {usuario.nombre} con id {usuario.id} actualizado exitosamente."}
        )