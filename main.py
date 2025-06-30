from fastapi import FastAPI
from routers import create, read, update, delete, login_auth, login_page, admin_page, productos_page, empleados_page, moderador_page, ventas_page
from fastapi.staticfiles import StaticFiles
from middleware.token_refresh import TokenRefreshMiddleware

# Instanciación de la aplicación
app = FastAPI(
    title="API de Administración de articulos de computo",
    description="API para la administración de artículos de computo, incluyendo operaciones CRUD y autenticación.",
    version="1.0.0",
)

# Configuración del middleware para la renovación de tokens
app.add_middleware(TokenRefreshMiddleware)

# Inclusión de los routers
app.include_router(read.read)
app.include_router(create.create)
app.include_router(update.update)
app.include_router(delete.delete)
app.include_router(login_auth.login_auth)
app.include_router(login_page.login_page)
app.include_router(admin_page.admin_page)
app.include_router(productos_page.productos_page)
app.include_router(empleados_page.empleados_page)
app.include_router(moderador_page.moderador_page)
app.include_router(ventas_page.ventas_page)

# Configuración de archivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")