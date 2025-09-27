#!/usr/bin/env python
"""
Script para ejecutar el servidor de desarrollo de Little Lemon
"""
import os
import sys
import django
from django.core.management import execute_from_command_line

def main():
    # Configurar Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'littlelemon.settings')
    django.setup()
    
    print("🍋 Iniciando servidor de desarrollo de Little Lemon...")
    print("📍 URL: http://localhost:8000")
    print("🔗 API: http://localhost:8000/api/")
    print("📚 Admin: http://localhost:8000/admin/")
    print("\nPresiona Ctrl+C para detener el servidor\n")
    
    # Ejecutar servidor
    execute_from_command_line(['manage.py', 'runserver'])

if __name__ == "__main__":
    main()
