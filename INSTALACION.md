# 🍋 Little Lemon - Guía de Instalación

## Requisitos Previos

- Python 3.8 o superior
- MySQL 5.7 o superior
- Git (opcional, para control de versiones)

## Instalación Rápida

### 1. Clonar el repositorio (si usas Git)
```bash
git clone <url-del-repositorio>
cd "Aplicación web Little Lemon"
```

### 2. Crear entorno virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar base de datos MySQL
1. Crear una base de datos llamada `littlelemon`
2. Crear un usuario con permisos sobre la base de datos
3. Copiar `env.example` a `.env` y configurar las credenciales:
```bash
cp env.example .env
```

Editar `.env`:
```env
DB_NAME=littlelemon
DB_USER=tu_usuario
DB_PASSWORD=tu_password
DB_HOST=localhost
DB_PORT=3306
SECRET_KEY=tu-secret-key-aqui
DEBUG=True
```

### 5. Configurar la aplicación
```bash
# Opción 1: Usar el script automático
python setup.py

# Opción 2: Configuración manual
python manage.py makemigrations
python manage.py migrate
python manage.py populate_data
python manage.py createsuperuser
```

### 6. Ejecutar el servidor
```bash
python manage.py runserver
# o
python run_server.py
```

## Verificación de la Instalación

### 1. Verificar que el servidor funciona
- Visita: http://localhost:8000
- Deberías ver la página principal de Little Lemon

### 2. Verificar la API
- Visita: http://localhost:8000/api/menu/
- Deberías ver una lista JSON con elementos del menú

### 3. Verificar el panel de administración
- Visita: http://localhost:8000/admin/
- Inicia sesión con el superusuario creado

## Probar la API con Insomnia

### 1. Instalar Insomnia
- Descargar desde: https://insomnia.rest/

### 2. Importar colección
- Abrir Insomnia
- File → Import Data
- Seleccionar `insomnia_collection.json`

### 3. Configurar variables
- En el workspace, ir a "Manage Environments"
- Configurar `base_url` como `http://localhost:8000`

### 4. Probar endpoints
1. **Registro**: POST `/api/auth/users/`
2. **Login**: POST `/api/auth/jwt/create/`
3. **Menú**: GET `/api/menu/`
4. **Reservas**: POST `/api/bookings/` (requiere autenticación)

## Estructura del Proyecto

```
littlelemon/
├── littlelemon/          # Configuración principal de Django
│   ├── __init__.py
│   ├── settings.py       # Configuración de la aplicación
│   ├── urls.py          # URLs principales
│   ├── wsgi.py          # Configuración WSGI
│   └── asgi.py          # Configuración ASGI
├── restaurant/           # Aplicación principal
│   ├── models.py        # Modelos de datos
│   ├── views.py         # Vistas de la API
│   ├── serializers.py   # Serializadores
│   ├── urls.py          # URLs de la API
│   ├── admin.py         # Panel de administración
│   ├── tests.py         # Pruebas unitarias
│   └── management/      # Comandos personalizados
├── templates/           # Plantillas HTML
│   └── index.html       # Página principal
├── static/              # Archivos estáticos
├── media/               # Archivos de medios
├── requirements.txt     # Dependencias de Python
├── manage.py           # Script de gestión de Django
├── setup.py            # Script de configuración automática
├── run_server.py       # Script para ejecutar servidor
├── insomnia_collection.json # Colección de Insomnia
├── README.txt          # Documentación principal
└── INSTALACION.md      # Esta guía
```

## Solución de Problemas

### Error de conexión a MySQL
- Verificar que MySQL esté ejecutándose
- Verificar credenciales en `.env`
- Verificar que la base de datos `littlelemon` existe

### Error de migraciones
```bash
python manage.py makemigrations --empty restaurant
python manage.py migrate
```

### Error de permisos
- Verificar que el usuario de MySQL tenga permisos sobre la base de datos
- En MySQL: `GRANT ALL PRIVILEGES ON littlelemon.* TO 'usuario'@'localhost';`

### Error de dependencias
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## Características Implementadas

✅ **Aplicación web Django** que sirve contenido HTML estático
✅ **Conexión a base de datos MySQL**
✅ **APIs de menú y reservas** completamente implementadas
✅ **Sistema de registro y autenticación** con JWT
✅ **Pruebas unitarias** incluidas
✅ **API testeable con Insomnia**
✅ **Repositorio Git** configurado
✅ **Panel de administración** funcional
✅ **Datos de ejemplo** incluidos

## Endpoints de la API

### Públicos (sin autenticación)
- `GET /api/menu/` - Menú completo
- `GET /api/menu-items/` - Lista de platos
- `GET /api/categories/` - Categorías del menú

### Privados (requieren autenticación)
- `POST /api/auth/users/` - Registro
- `POST /api/auth/jwt/create/` - Login
- `GET/POST /api/bookings/` - Gestión de reservas
- `GET/POST /api/cart/` - Gestión del carrito
- `GET/POST /api/orders/` - Gestión de órdenes

## Soporte

Si encuentras problemas:
1. Verifica que todos los requisitos estén instalados
2. Revisa los logs del servidor Django
3. Verifica la configuración de la base de datos
4. Ejecuta las pruebas: `python manage.py test`
