from django.core.management.base import BaseCommand
from restaurant.models import Category, MenuItem


class Command(BaseCommand):
    help = 'Poblar la base de datos con datos de ejemplo'

    def handle(self, *args, **options):
        # Crear categorías
        categories_data = [
            {'name': 'Entradas', 'slug': 'entradas'},
            {'name': 'Platos Principales', 'slug': 'platos-principales'},
            {'name': 'Postres', 'slug': 'postres'},
            {'name': 'Bebidas', 'slug': 'bebidas'},
            {'name': 'Ensaladas', 'slug': 'ensaladas'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={'name': cat_data['name']}
            )
            if created:
                self.stdout.write(f'Categoría creada: {category.name}')

        # Crear elementos del menú
        menu_items_data = [
            # Entradas
            {
                'title': 'Bruschetta Clásica',
                'price': 8.50,
                'category': 'entradas',
                'description': 'Pan tostado con tomate fresco, albahaca y aceite de oliva',
                'featured': True
            },
            {
                'title': 'Carpaccio de Salmón',
                'price': 12.00,
                'category': 'entradas',
                'description': 'Láminas finas de salmón con rúcula y parmesano',
                'featured': False
            },
            {
                'title': 'Antipasto Italiano',
                'price': 15.00,
                'category': 'entradas',
                'description': 'Selección de embutidos, quesos y vegetales encurtidos',
                'featured': True
            },
            
            # Platos Principales
            {
                'title': 'Pasta Carbonara',
                'price': 16.50,
                'category': 'platos-principales',
                'description': 'Pasta con salsa carbonara, panceta y parmesano',
                'featured': True
            },
            {
                'title': 'Risotto de Hongos',
                'price': 18.00,
                'category': 'platos-principales',
                'description': 'Arroz cremoso con hongos porcini y trufa',
                'featured': False
            },
            {
                'title': 'Osso Buco',
                'price': 24.00,
                'category': 'platos-principales',
                'description': 'Estofado de ternera con verduras y vino tinto',
                'featured': True
            },
            {
                'title': 'Pizza Margherita',
                'price': 14.00,
                'category': 'platos-principales',
                'description': 'Pizza clásica con tomate, mozzarella y albahaca',
                'featured': False
            },
            
            # Ensaladas
            {
                'title': 'Ensalada Caprese',
                'price': 11.00,
                'category': 'ensaladas',
                'description': 'Tomate, mozzarella fresca y albahaca con aceite de oliva',
                'featured': False
            },
            {
                'title': 'Ensalada Mediterránea',
                'price': 13.50,
                'category': 'ensaladas',
                'description': 'Mezcla de vegetales frescos con aceitunas y queso feta',
                'featured': True
            },
            
            # Postres
            {
                'title': 'Tiramisú',
                'price': 7.50,
                'category': 'postres',
                'description': 'Postre italiano con café, mascarpone y cacao',
                'featured': True
            },
            {
                'title': 'Panna Cotta',
                'price': 6.50,
                'category': 'postres',
                'description': 'Crema italiana con frutos rojos',
                'featured': False
            },
            {
                'title': 'Gelato Artesanal',
                'price': 5.00,
                'category': 'postres',
                'description': 'Helado artesanal en sabores variados',
                'featured': False
            },
            
            # Bebidas
            {
                'title': 'Café Espresso',
                'price': 2.50,
                'category': 'bebidas',
                'description': 'Café espresso italiano auténtico',
                'featured': False
            },
            {
                'title': 'Cappuccino',
                'price': 3.50,
                'category': 'bebidas',
                'description': 'Café con leche espumosa y cacao',
                'featured': False
            },
            {
                'title': 'Vino Tinto de la Casa',
                'price': 8.00,
                'category': 'bebidas',
                'description': 'Vino tinto italiano seleccionado',
                'featured': True
            },
            {
                'title': 'Agua Mineral',
                'price': 2.00,
                'category': 'bebidas',
                'description': 'Agua mineral natural',
                'featured': False
            },
        ]

        for item_data in menu_items_data:
            category = Category.objects.get(slug=item_data['category'])
            menu_item, created = MenuItem.objects.get_or_create(
                title=item_data['title'],
                defaults={
                    'price': item_data['price'],
                    'category': category,
                    'description': item_data['description'],
                    'featured': item_data['featured']
                }
            )
            if created:
                self.stdout.write(f'Elemento del menú creado: {menu_item.title}')

        self.stdout.write(
            self.style.SUCCESS('¡Datos de ejemplo creados exitosamente!')
        )
