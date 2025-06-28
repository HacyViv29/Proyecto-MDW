# Importaciones
from pymongo import MongoClient

# Configuración de la conexión a la base de datos
client = MongoClient("mongodb://localhost:27017/")
# Selección de la base de datos y colección
db = client["Tienda_Articulos"]
lista_articulos = db["Articulos"]
lista_empleados = db["Usuarios"]

# Password para la base de datos: password_proyecto