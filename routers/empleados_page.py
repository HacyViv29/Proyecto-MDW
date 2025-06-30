# Importaciones
from fastapi import APIRouter, Request, status, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates


# Definición del router
empleados_page = APIRouter()

# Instancia de Templates
templates = Jinja2Templates(directory="templates")

# Ruta para la página de usuarios
@empleados_page.get("/empleado", response_class=HTMLResponse, tags=["Página de un empleado"])
async def get_product_page(request: Request, empleado_id: int):
    """
    Renderiza la página de usuarios.
    """
    usuario_actual = request.state.user
    
    if not usuario_actual:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token caducado. Debes iniciar sesión para acceder a esta página."
        )
    
    if not usuario_actual.get("activo", False):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tu cuenta no está activa."
        )
        
    return templates.TemplateResponse("empleados.html", {"request": request, "user": usuario_actual, "empleado_id": empleado_id})

# Ruta para modificar un empleado en visual.
@empleados_page.get("/empleado/modificar/", response_class=HTMLResponse, tags=["Página de modificación de empleado"])
async def get_update_product_page(request: Request, empleado_id: int):
    """
    Renderiza la página para modificar la información de un empleado.
    """
    usuario_actual = request.state.user
    
    if not usuario_actual:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token caducado. Debes iniciar sesión para acceder a esta página."
        )
    
    if not usuario_actual.get("activo", False):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tu cuenta no está activa."
        )

    
    return templates.TemplateResponse("modificar_empleados.html", {"request": request, "user": usuario_actual, "empleado_id": empleado_id})

# Ruta para crear un empleado en visual.
@empleados_page.get("/empleado/agregar", response_class=HTMLResponse, tags=["Página de creación de empleado"])
async def get_create_product_page(request: Request):
    """
    Renderiza la página para crear un nuevo empleado.
    """
    usuario_actual = request.state.user
    
    if not usuario_actual:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token caducado. Debes iniciar sesión para acceder a esta página."
        )
    
    if not usuario_actual.get("activo", False):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tu cuenta no está activa."
        )

    return templates.TemplateResponse("modificar_empleados.html", {"request": request, "user": usuario_actual, "empleado_id": 0})