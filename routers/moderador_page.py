# Importaciones
from fastapi import APIRouter, Request, status, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

# Definición del router
moderador_page = APIRouter()

# Instancia de Templates
templates = Jinja2Templates(directory="templates")

# Ruta para la página del moderador
@moderador_page.get("/moderador", response_class=HTMLResponse, tags=["Página del moderador"])
async def get_moderador_page(request: Request):
    """
    Renderiza la página del moderador.
    """
    usuario_actual = request.state.user
    
    if not usuario_actual:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token caducado. Debes iniciar sesión para acceder a esta página."
        )
    
    if not usuario_actual.get("rango", "") == "moderador":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permisos para acceder a esta página."
        )
    
    if not usuario_actual.get("activo", False):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tu cuenta no está activa."
        )
        
    return templates.TemplateResponse("moderador.html", {"request": request, "user": usuario_actual})