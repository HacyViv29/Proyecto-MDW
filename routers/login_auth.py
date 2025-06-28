# Importaciones
from fastapi import APIRouter, Depends, HTTPException, status, requests, Response
from fastapi import Cookie
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from passlib.context import CryptContext
from datetime import datetime, timedelta
from schemas.productos import Producto
from schemas.empleados import Usuario, UsuariosDB
from data.database import lista_empleados, lista_articulos
from utils.procesado_texto import limpiar_texto

# Instancia del router
login_auth = APIRouter()
crypt = CryptContext(schemes="bcrypt")

# Configuración de seguridad
ALG = "HS256"
TK_DURACION = 15  # minutos
SECRET = "password_proyecto"
oauth2 = OAuth2PasswordBearer(tokenUrl="login")

################ Funciones de autenticación ################
# Buscar Usuario BD
def buscar_usuario_bd(correo: str):
    usuario = lista_empleados.find_one({"correo": correo})
    if usuario:
        return UsuariosDB(**usuario)
    return None

# Buscar Usuario
def buscar_usuario(correo: str):
    usuario = lista_empleados.find_one({"correo": correo})
    if usuario:
        return Usuario(**usuario)

# Crear Token
async def auth_usuario(token: str = Depends(oauth2)):
    try:
        correo = jwt.decode(token, SECRET, algorithms=[ALG]).get("sub")
        if correo is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"message":"Token inválido"},
            )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"message":"Token inválido"},
        )
    
    usuario = buscar_usuario_bd(correo)
    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"message":"Usuario no encontrado"},
        )
    return usuario

async def current_user(usuario: Usuario = Depends(auth_usuario)):
    return usuario

##################### Endpoint de Login #####################
@login_auth.post("/login", tags=["Auntenticación del Login"])
async def login_user(form: OAuth2PasswordRequestForm = Depends()):
    usuarios = buscar_usuario_bd(form.username)
    
    if not usuarios:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": "Usuario no encontrado"},
        )
    
    if not crypt.verify(form.password, usuarios.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"message": "Contraseña incorrecta"},
        )
    
    TK_EXPIRES = timedelta(minutes=TK_DURACION)
    expire = datetime.utcnow() + TK_EXPIRES
    
    access_token = {"sub": usuarios.correo, "exp": expire}
    
    return {
        "access_token": jwt.encode(access_token, SECRET, algorithm=ALG),
        "token_type": "bearer"
    }

# Endpoint para obtener el usuario actual
@login_auth.get("/me", response_model=Usuario, tags=["Auntenticación del Login"])
async def get_usuario_actual(request: requests.Request, token_cookie: str | None = Cookie(None)):
    auth_header = request.headers.get("Authorization")
    token = None
    
    # Verificar si el token está en la cabecera o en la cookie
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]
    elif token_cookie:
        token = token_cookie
    
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"message": "Token no proporcionado"},
        )
    
    try:
        payload = jwt.decode(token, SECRET, algorithms=[ALG])
        correo = payload.get("sub")
        if correo is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"message": "Token inválido"},
            )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"message": "Token inválido"},
        )
    
    usuarios = lista_empleados.find({}, {"_id": 0, "password": 0})
    usuario = [u for u in usuarios if limpiar_texto(u.get("correo", "")) == limpiar_texto(correo)]
    
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": "Usuario no encontrado"},
        )
    
    return Usuario(**usuario[0])

# Endpoint para cerrar sesión
@login_auth.post("/logout", tags=["Auntenticación del Login"])
async def logout_user(response: Response):
    response.delete_cookie("token")
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"message": "Sesión cerrada correctamente"}
    )