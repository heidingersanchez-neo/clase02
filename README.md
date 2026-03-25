# Pet Care API 🐾

Una API FastAPI modular para gestionar servicios de cuidado de mascotas, incluyendo autenticación de usuarios, registro de mascotas y reportes de gastos.

## 📋 Características

✅ **Autenticación**: Login y registro de usuarios  
✅ **Gestión de Servicios**: Listar y agregar servicios disponibles  
✅ **Registro de Mascotas**: Registrar mascotas con servicios asociados  
✅ **Reportes**: Consultar mascotas y gastos totales por usuario  
✅ **Arquitectura Modular**: Código organizado con APIRouter  

## 🏗️ Estructura del Proyecto

```
clase02/
├── main.py                 # Aplicación principal
├── routes/                 # Módulos de rutas
│   ├── __init__.py
│   ├── auth.py            # Autenticación (login/register)
│   ├── servicios.py       # Gestión de servicios
│   └── mascotas.py        # Registro y reportes de mascotas
├── pyproject.toml         # Configuración del proyecto
└── README.md              # Este archivo
```

## 🚀 Instalación y Ejecución

### Requisitos
- Python 3.8+
- FastAPI
- Uvicorn

### Pasos

1. **Clonar o descargar el proyecto**
```bash
cd clase02
```

2. **Crear un entorno virtual** (opcional pero recomendado)
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. **Instalar dependencias**
```bash
pip install fastapi uvicorn
```

4. **Ejecutar la aplicación**
```bash
uvicorn main:app --reload
```

La API estará disponible en: `http://localhost:8000`  
Documentación interactiva (Swagger UI): `http://localhost:8000/docs`

## 📚 Endpoints

### 🏠 Rutas Base
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Mensaje de bienvenida |
| GET | `/bienvenido/{nombre}` | Saludo personalizado |

### 🔐 Autenticación (`/auth`)
| Método | Ruta | Parámetros | Descripción |
|--------|------|-----------|-------------|
| POST | `/register` | correo, contraseña | Registrar nuevo usuario |
| POST | `/login` | correo, contraseña | Iniciar sesión |

**Ejemplo de Registro:**
```bash
curl -X POST "http://localhost:8000/register?correo=juan@email.com&contraseña=123"
```

**Respuesta:**
```json
{
  "mensaje": "¡Registro exitoso!",
  "correo": "juan@email.com",
  "datos": {
    "correo": "juan@email.com",
    "contraseña": "123"
  }
}
```

### 🛠️ Servicios (`/servicios`)
| Método | Ruta | Parámetros | Descripción |
|--------|------|-----------|-------------|
| GET | `/servicios` | — | Listar todos los servicios |
| POST | `/agregar-servicio` | nombre, precio | Agregar nuevo servicio |

**Servicios Disponibles por Defecto:**
- Consulta: $50
- Baño: $60
- Corte: $100

**Ejemplo - Listar Servicios:**
```bash
curl -X GET "http://localhost:8000/servicios"
```

**Respuesta:**
```json
{
  "servicios": [
    {"nombre": "consulta", "precio": 50},
    {"nombre": "baño", "precio": 60},
    {"nombre": "corte", "precio": 100}
  ]
}
```

**Ejemplo - Agregar Servicio:**
```bash
curl -X POST "http://localhost:8000/agregar-servicio?nombre=peluquería&precio=120"
```

### 🐕 Mascotas (`/mascotas`)
| Método | Ruta | Parámetros | Descripción |
|--------|------|-----------|-------------|
| POST | `/registrar-mascota` | correo, nombre_mascota, tipo_servicio, fecha | Registrar nueva mascota |
| GET | `/mascotas/{correo}` | correo (URL) | Listar mascotas de un usuario |
| GET | `/reporte/{correo}` | correo (URL) | Reporte de servicios y gastos |

**Ejemplo - Registrar Mascota:**
```bash
curl -X POST "http://localhost:8000/registrar-mascota?correo=juan@email.com&nombre_mascota=Max&tipo_servicio=baño&fecha=2026-03-25"
```

**Respuesta:**
```json
{
  "mensaje": "¡Mascota registrada exitosamente!",
  "mascota": {
    "correo": "juan@email.com",
    "nombre": "Max",
    "tipo_servicio": "baño",
    "precio_servicio": 60,
    "fecha": "2026-03-25"
  }
}
```

**Ejemplo - Listar Mascotas:**
```bash
curl -X GET "http://localhost:8000/mascotas/juan@email.com"
```

**Respuesta:**
```json
{
  "correo": "juan@email.com",
  "cantidad_mascotas": 1,
  "mascotas": [
    {
      "correo": "juan@email.com",
      "nombre": "Max",
      "tipo_servicio": "baño",
      "precio_servicio": 60,
      "fecha": "2026-03-25"
    }
  ]
}
```

**Ejemplo - Reporte de Usuario:**
```bash
curl -X GET "http://localhost:8000/reporte/juan@email.com"
```

**Respuesta:**
```json
{
  "correo": "juan@email.com",
  "cantidad_servicios": 1,
  "servicios_registrados": ["baño"],
  "gasto_total": 60,
  "mascotas": [
    {
      "correo": "juan@email.com",
      "nombre": "Max",
      "tipo_servicio": "baño",
      "precio_servicio": 60,
      "fecha": "2026-03-25"
    }
  ]
}
```

## 🔄 Flujo de Uso Completo

```bash
# 1. Registrar un nuevo usuario
curl -X POST "http://localhost:8000/register?correo=maria@email.com&contraseña=pass123"

# 2. Iniciar sesión (login)
curl -X POST "http://localhost:8000/login?correo=maria@email.com&contraseña=pass123"

# 3. Ver servicios disponibles
curl -X GET "http://localhost:8000/servicios"

# 4. Registrar primera mascota
curl -X POST "http://localhost:8000/registrar-mascota?correo=maria@email.com&nombre_mascota=Luna&tipo_servicio=consulta&fecha=2026-03-25"

# 5. Registrar segunda mascota con otro servicio
curl -X POST "http://localhost:8000/registrar-mascota?correo=maria@email.com&nombre_mascota=Bella&tipo_servicio=corte&fecha=2026-03-26"

# 6. Ver todas las mascotas del usuario
curl -X GET "http://localhost:8000/mascotas/maria@email.com"

# 7. Ver reporte de gastos
curl -X GET "http://localhost:8000/reporte/maria@email.com"
```

## 💾 Almacenamiento de Datos

Actualmente, la API utiliza listas en memoria para simular una base de datos:

- **usuarios_db**: Lista temporal de usuarios registrados (routes/auth.py)
- **servicios_db**: Lista de servicios disponibles (routes/servicios.py)
- **mascotas_db**: Lista de mascotas registradas (routes/mascotas.py)

⚠️ **Nota**: Los datos se pierden cuando se reinicia la aplicación. Para persistencia, es necesario integrar una base de datos real (SQLite, PostgreSQL, etc.)

## 🔧 Tecnologías Utilizadas

- **FastAPI**: Framework web moderno y rápido para Python
- **Uvicorn**: Servidor ASGI para ejecutar FastAPI
- **Python 3.8+**: Lenguaje de programación

## 📖 Documentación Interactiva

FastAPI genera automáticamente documentación interactiva:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🤝 Contribuciones

Este es un proyecto educativo. Siéntete libre de modificar y extender las funcionalidades.

## 📝 Licencia

Proyecto de código abierto - Uso libre para fines educativos.
