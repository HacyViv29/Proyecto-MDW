# Importaciones
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import JSONResponse
from data.database import lista_articulos, lista_empleados

# Instancia del router
delete = APIRouter()

# Eliminar Producto
@delete.delete("/productos/{id_producto}", tags=["Eliminar Producto"])
async def delete_producto(id_producto: int):
    found = lista_articulos.find_one({"id": id_producto})
    
    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": f"El producto con el id {id_producto} no existe."}
        )
    else:
        lista_articulos.delete_one({"id": id_producto})
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": f"Producto con id {id_producto} eliminado exitosamente."}
        )

# Eliminar Usuario
@delete.delete("/usuarios/{id_usuario}", tags=["Eliminar Usuario"])
async def delete_usuario(id_usuario: int):
    found = lista_empleados.find_one({"id": id_usuario})
    
    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": f"El empleado con el id {id_usuario} no existe."}
        )
    else:
        lista_empleados.delete_one({"id": id_usuario})
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": f"Empleado con id {id_usuario} eliminado exitosamente."}
        )