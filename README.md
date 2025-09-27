# Little Lemon - API REST

## Descripción
API REST para el restaurante Little Lemon desarrollada con Django REST Framework. 
Incluye gestión de menú, reservas, autenticación de usuarios y sistema de pedidos.

## Instalación

1. Crear un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Configurar variables de entorno:
```bash
cp env.example .env
# Editar .env con tus configuraciones de base de datos
```

4. Configurar la base de datos MySQL:
- Crear una base de datos llamada 'littlelemon'
- Configurar usuario y contraseña en el archivo .env

5. Ejecutar migraciones:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Crear superusuario:
```bash
python manage.py createsuperuser
```

7. Ejecutar el servidor:
```bash
python manage.py runserver
```

## Endpoints de la API

### Autenticación
- POST /api/auth/users/ - Registro de usuario
- POST /api/auth/jwt/create/ - Iniciar sesión (obtener token)
- POST /api/auth/jwt/refresh/ - Renovar token
- POST /api/auth/jwt/verify/ - Verificar token

### Menú
- GET /api/menu/ - Obtener todos los elementos del menú
- GET /api/menu-items/ - Lista completa de platos (con filtros)
- GET /api/menu-items/{id}/ - Obtener plato específico
- POST /api/menu-items/ - Crear nuevo plato (requiere autenticación)

### Categorías
- GET /api/categories/ - Obtener todas las categorías
- POST /api/categories/ - Crear nueva categoría (requiere autenticación)

### Reservas
- GET /api/bookings/ - Ver reservas del usuario
- POST /api/bookings/ - Crear nueva reserva (requiere autenticación)
- PUT /api/bookings/{id}/ - Actualizar reserva
- DELETE /api/bookings/{id}/ - Eliminar reserva

### Carrito
- GET /api/cart/ - Ver carrito del usuario
- POST /api/cart/ - Agregar elemento al carrito (requiere autenticación)
- PUT /api/cart/{id}/ - Actualizar cantidad
- DELETE /api/cart/{id}/ - Eliminar del carrito

### Órdenes
- GET /api/orders/ - Ver órdenes del usuario
- POST /api/orders/ - Crear nueva orden (requiere autenticación)

## Uso con Insomnia

1. Importar la colección de Insomnia (si está disponible)
2. Configurar la URL base: http://localhost:8000
3. Para endpoints que requieren autenticación:
   - Primero registra un usuario: POST /api/auth/users/
   - Luego inicia sesión: POST /api/auth/jwt/create/
   - Usa el token en el header: Authorization: Bearer {tu_token}

## Ejemplos de uso

### Obtener menú completo
```bash
curl -X GET http://localhost:8000/api/menu/
```

### Crear reserva (con autenticación)
```bash
curl -X POST http://localhost:8000/api/bookings/ \
  -H "Authorization: Bearer tu_token_aqui" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Pérez",
    "email": "juan@example.com",
    "phone": "123456789",
    "date": "2024-01-15",
    "time": "19:00",
    "guests": 4
  }'
```

### Filtrar menú por categoría
```bash
curl -X GET "http://localhost:8000/api/menu-items/?category=entradas"
```

## Pruebas

Ejecutar las pruebas unitarias:
```bash
python manage.py test
```

## Características implementadas

```
✅ Aplicación web Django que sirve contenido HTML estático
✅ Conexión a base de datos MySQL
✅ APIs de menú y reservas implementadas
✅ Sistema de registro y autenticación de usuarios
✅ Pruebas unitarias incluidas
✅ API testeable con Insomnia
✅ Repositorio Git configurado
```

## Tecnologías utilizadas

- Django 4.2.7
- Django REST Framework 3.14.0
- MySQL
- JWT Authentication
- CORS Headers
- Python Decouple

## Estructura del proyecto

```
littlelemon/
├── littlelemon/          # Configuración principal
├── restaurant/           # Aplicación principal
├── templates/           # Plantillas HTML
├── static/              # Archivos estáticos
├── requirements.txt     # Dependencias
├── manage.py           # Script de gestión
└── README.txt          # Este archivo
```
