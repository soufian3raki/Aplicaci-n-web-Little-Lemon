#!/usr/bin/env python
"""
Script de configuración para Little Lemon API
"""
import os
import sys
import subprocess
import django
from django.core.management import execute_from_command_line

def run_command(command, description):
    """Ejecutar comando y mostrar descripción"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completado")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error en {description}: {e}")
        print(f"Output: {e.stdout}")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🍋 Configurando Little Lemon API...")
    
    # Verificar si estamos en un entorno virtual
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("⚠️  Advertencia: No parece que estés en un entorno virtual.")
        print("   Se recomienda crear uno con: python -m venv venv")
        response = input("¿Continuar de todas formas? (y/N): ")
        if response.lower() != 'y':
            print("Configuración cancelada.")
            return
    
    # Instalar dependencias
    if not run_command("pip install -r requirements.txt", "Instalando dependencias"):
        return
    
    # Configurar variables de entorno
    env_file = ".env"
    if not os.path.exists(env_file):
        print("\n📝 Creando archivo de configuración .env...")
        with open(env_file, 'w') as f:
            f.write("""# Configuración de la base de datos
DB_NAME=littlelemon
DB_USER=root
DB_PASSWORD=tu_password_aqui
DB_HOST=localhost
DB_PORT=3306

# Configuración de Django
SECRET_KEY=django-insecure-change-this-in-production
DEBUG=True

# Configuración de CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
""")
        print("✅ Archivo .env creado. Por favor, edita las configuraciones de base de datos.")
    
    # Configurar Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'littlelemon.settings')
    django.setup()
    
    # Ejecutar migraciones
    if not run_command("python manage.py makemigrations", "Creando migraciones"):
        return
    
    if not run_command("python manage.py migrate", "Ejecutando migraciones"):
        return
    
    # Poblar datos de ejemplo
    if not run_command("python manage.py populate_data", "Poblando base de datos con datos de ejemplo"):
        return
    
    # Crear directorios necesarios
    os.makedirs("static", exist_ok=True)
    os.makedirs("media", exist_ok=True)
    os.makedirs("staticfiles", exist_ok=True)
    
    print("\n🎉 ¡Configuración completada!")
    print("\n📋 Próximos pasos:")
    print("1. Edita el archivo .env con tus configuraciones de base de datos")
    print("2. Crea un superusuario: python manage.py createsuperuser")
    print("3. Ejecuta el servidor: python manage.py runserver")
    print("4. Visita http://localhost:8000 para ver la aplicación")
    print("5. Usa Insomnia para probar la API (importa insomnia_collection.json)")
    
    print("\n🔗 Endpoints principales:")
    print("- http://localhost:8000/api/menu/ - Menú completo")
    print("- http://localhost:8000/api/bookings/ - Reservas")
    print("- http://localhost:8000/api/auth/users/ - Registro")
    print("- http://localhost:8000/api/auth/jwt/create/ - Login")

if __name__ == "__main__":
    main()
