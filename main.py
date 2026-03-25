from fastapi import FastAPI
from routes.auth import router as auth_router
from routes.servicios import router as servicios_router
from routes.mascotas import router as mascotas_router

app = FastAPI(title="Pet Care API", version="1.0.0")

# Rutas de saludo
@app.get("/")
def saludar():
    return {"mensaje": "¡Hola! Bienvenido a mi API"}


@app.get("/bienvenido/{nombre}")
def saludar_persona(nombre: str):
    return {"mensaje": f"Hola {nombre}, ¡qué bueno verte por aquí!"}


# Incluir los routers de los módulos
app.include_router(auth_router, tags=["Autenticación"])
app.include_router(servicios_router, tags=["Servicios"])
app.include_router(mascotas_router, tags=["Mascotas"])
