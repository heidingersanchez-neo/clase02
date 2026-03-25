from fastapi import APIRouter

router = APIRouter()

# Lista temporal que simula una base de datos de usuarios
usuarios_db = []


@router.post("/login")
def login(correo: str, contraseña: str):
    """
    Endpoint para login de usuarios.
    Recibe correo y contraseña y verifica en la base de datos.
    """
    usuario = next((u for u in usuarios_db if u["correo"] == correo), None)
    
    if usuario and usuario["contraseña"] == contraseña:
        return {
            "mensaje": "¡Login exitoso!",
            "correo": correo,
            "datos": usuario
        }
    else:
        return {
            "mensaje": "Correo o contraseña incorrectos",
            "correo": correo
        }


@router.post("/register")
def register(correo: str, contraseña: str):
    """
    Endpoint para registrar nuevos usuarios.
    Recibe correo y contraseña y los almacena en la base de datos.
    """
    usuario_existente = next((u for u in usuarios_db if u["correo"] == correo), None)
    
    if usuario_existente:
        return {
            "mensaje": "El correo ya está registrado",
            "correo": correo
        }
    
    nuevo_usuario = {
        "correo": correo,
        "contraseña": contraseña
    }
    usuarios_db.append(nuevo_usuario)
    
    return {
        "mensaje": "¡Registro exitoso!",
        "correo": correo,
        "datos": nuevo_usuario
    }
