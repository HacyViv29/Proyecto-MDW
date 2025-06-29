from fastapi import Request, Response
from fastapi.middleware import Middleware
from starlette.middleware.base import BaseHTTPMiddleware
from jose import jwt, JWTError
from datetime import datetime, timedelta
from data.database import lista_empleados

# Configuración de seguridad
ALG = "HS256"
TK_DURACION = 15  # minutos
SECRET = "password_proyecto"

class TokenRefreshMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        token = request.cookies.get("token_cookie")
        usuario_actual = None
        renovar_token = False
        
        if token:
            try:
                payload = jwt.decode(token, SECRET, algorithms=[ALG])
                correo = payload.get("sub")
                
                if correo:
                    # Busca el usuario
                    usuario = lista_empleados.find_one({"correo": correo}, {"_id": 0, "password": 0})
                    if usuario:
                        usuario_actual = usuario
                    else:
                        usuario_actual = None
                
                exp = datetime.utcfromtimestamp(payload.get("exp"))
                now = datetime.utcnow()
                
                # si quedan menos de 5 minutos para la expiración, renovar el token
                if exp - now < timedelta(minutes=5):
                    renovar_token = True
                    nueva_exp = now + timedelta(minutes=TK_DURACION)
                    nuevo_token = jwt.encode({"sub": payload.get("sub"), "exp": nueva_exp, "rango": payload.get("rango", "usuario")}, SECRET, algorithm=ALG)
                    
            except JWTError:
                usuario_actual = None
            
        request.state.user = usuario_actual
        
        response = await call_next(request)
        
        if token and renovar_token:
            response.set_cookie(
                key="token_cookie",
                value=nuevo_token,
                httponly=True,
                max_age=TK_DURACION * 60,
                expires=TK_DURACION * 60,
                samesite="Lax",
                path="/",
            )
            
        return response