from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

# Base de datos de mascotas
mascotas_db = []

# Importar servicios_db desde el módulo de servicios
from routes.servicios import servicios_db


@router.post("/registrar-mascota")
def registrar_mascota(correo: str, nombre_mascota: str, tipo_servicio: str, fecha: str):
    """
    Registra una nueva mascota para un usuario.
    Recibe: correo del dueño, nombre de la mascota, tipo de servicio y fecha.
    """
    # Verificar que el servicio existe
    servicio = next((s for s in servicios_db if s["nombre"] == tipo_servicio), None)
    
    if not servicio:
        return {
            "mensaje": "El servicio especificado no existe",
            "servicios_disponibles": [s["nombre"] for s in servicios_db]
        }
    
    nueva_mascota = {
        "correo": correo,
        "nombre": nombre_mascota,
        "tipo_servicio": tipo_servicio,
        "precio_servicio": servicio["precio"],
        "fecha": fecha
    }
    mascotas_db.append(nueva_mascota)
    
    return {
        "mensaje": "¡Mascota registrada exitosamente!",
        "mascota": nueva_mascota
    }


@router.get("/mascotas/{correo}")
def listar_mascotas(correo: str):
    """
    Lista todas las mascotas y servicios registrados por un usuario.
    """
    mascotas_usuario = [m for m in mascotas_db if m["correo"] == correo]
    
    if not mascotas_usuario:
        return {
            "correo": correo,
            "mascotas": [],
            "mensaje": "Este usuario no tiene mascotas registradas"
        }
    
    return {
        "correo": correo,
        "cantidad_mascotas": len(mascotas_usuario),
        "mascotas": mascotas_usuario
    }


@router.get("/reporte/{correo}")
def reporte_usuario(correo: str):
    """
    Genera un reporte del usuario con cantidad de servicios, 
    tipos de servicios y gasto total.
    """
    mascotas_usuario = [m for m in mascotas_db if m["correo"] == correo]
    
    if not mascotas_usuario:
        return {
            "correo": correo,
            "cantidad_servicios": 0,
            "servicios_registrados": [],
            "gasto_total": 0,
            "mensaje": "Este usuario no tiene servicios registrados"
        }
    
    # Calcular servicios y gasto total
    servicios_registrados = [m["tipo_servicio"] for m in mascotas_usuario]
    gasto_total = sum(m["precio_servicio"] for m in mascotas_usuario)
    
    return {
        "correo": correo,
        "cantidad_servicios": len(mascotas_usuario),
        "servicios_registrados": servicios_registrados,
        "gasto_total": gasto_total,
        "mascotas": mascotas_usuario
    }
