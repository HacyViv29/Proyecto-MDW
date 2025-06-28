# Importaciones
from pydantic import BaseModel

# Modelo de Usuarios
class Usuario(BaseModel):
    id: int
    nombre: str
    apellido: str
    email: str
    telefono: str
    direccion: str
    imagen: str
    rango: str
    activo: bool

class UsuariosDB(Usuario):
    password: str