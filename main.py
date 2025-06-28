from fastapi import FastAPI
from routers import create, read, update, delete, login_auth
from fastapi.staticfiles import StaticFiles

# Instanciación de la aplicación
app = FastAPI(
    title="API de Administración de articulos de computo",
    description="API para la administración de artículos de computo, incluyendo operaciones CRUD y autenticación.",
    version="1.0.0",
)

# Inclusión de los routers
app.include_router(read.read)
app.include_router(create.create)
app.include_router(update.update)
app.include_router(delete.delete)
app.include_router(login_auth.login_auth)

# Configuración de archivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")