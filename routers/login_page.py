# Importaciones
from fastapi import APIRouter, Request, Response, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

# Definicion del router
login_page = APIRouter()

# Instancia de Templates
templates = Jinja2Templates(directory="templates")

# Ruta para la pagina de login
@login_page.get("/login", response_class=HTMLResponse, tags=["Pagina de Login"])
async def get_login_page(request: Request):
    """
    Renderiza la pagina de login.
    """
    return templates.TemplateResponse("login.html", {"request": request})