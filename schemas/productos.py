# Importaciones
from pydantic import BaseModel

# Modelo de Producto
class Producto(BaseModel):
    id: int
    nombre: str
    marca: str
    precio: float
    descripcion: str
    stock: int
    categoria: str
    imagen: str
    reabasto: bool