# Importaciones
from fastapi import APIRouter, HTTPException, status
from data.database import lista_productos, lista_empleados

# Instancia del router
delete = APIRouter()

# Eliminar Producto
@delete.delete("/productos/{id_producto}", tags=["Eliminar Producto"])
async def delete_producto(id: int):
    found = lista_productos.find_one({"id": id})
    
    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": f"El producto con el id {id} no existe."}
        )
    else:
        lista_productos.delete_one({"id": id})
        raise HTTPException(
            status_code=status.HTTP_200_OK,
            detail={"message": f"Producto con id {id} eliminado exitosamente."}
        )

# Eliminar Usuario
@delete.delete("/usuarios/{id_usuario}", tags=["Eliminar Usuario"])
async def delete_usuario(id: int):
    found = lista_empleados.find_one({"id": id})
    
    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": f"El empleado con el id {id} no existe."}
        )
    else:
        lista_empleados.delete_one({"id": id})
        raise HTTPException(
            status_code=status.HTTP_200_OK,
            detail={"message": f"Empleado con id {id} eliminado exitosamente."}
        )