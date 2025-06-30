# Importaciones
from fastapi import APIRouter, Request, status, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates


# Definición del router
productos_page = APIRouter()

# Instancia de Templates
templates = Jinja2Templates(directory="templates")

# Ruta para la página de productos
@productos_page.get("/producto", response_class=HTMLResponse, tags=["Página de un producto"])
async def get_product_page(request: Request, product_id: int):
    """
    Renderiza la página de productos.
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
        
    return templates.TemplateResponse("productos.html", {"request": request, "user": usuario_actual, "product_id": product_id})

# Ruta para modificar un producto en visual.
@productos_page.get("/producto/modificar/", response_class=HTMLResponse, tags=["Página de modificación de producto"])
async def get_update_product_page(request: Request, product_id: int):
    """
    Renderiza la página para modificar un producto.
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

    
    return templates.TemplateResponse("modificar_producto.html", {"request": request, "user": usuario_actual, "product_id": product_id})

# Ruta para crear un producto en visual.
@productos_page.get("/producto/agregar", response_class=HTMLResponse, tags=["Página de creación de producto"])
async def get_create_product_page(request: Request):
    """
    Renderiza la página para crear un producto.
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

    return templates.TemplateResponse("modificar_producto.html", {"request": request, "user": usuario_actual, "product_id": 0})