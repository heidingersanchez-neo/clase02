from fastapi import APIRouter

router = APIRouter()

# Base de datos de servicios
servicios_db = [
    {"nombre": "consulta", "precio": 50},
    {"nombre": "baño", "precio": 60},
    {"nombre": "corte", "precio": 100}
]


@router.get("/servicios")
def listar_servicios():
    """
    Lista todos los servicios disponibles.
    """
    return {
        "servicios": servicios_db
    }


@router.post("/agregar-servicio")
def agregar_servicio(nombre: str, precio: float):
    """
    Agrega un nuevo servicio a la base de datos.
    """
    nuevo_servicio = {
        "nombre": nombre,
        "precio": precio
    }
    servicios_db.append(nuevo_servicio)
    
    return {
        "mensaje": "¡Servicio guardado!",
        "servicio": nuevo_servicio
    }
