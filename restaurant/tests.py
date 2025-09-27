from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Category, MenuItem, Booking


class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Entradas",
            slug="entradas"
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Entradas")
        self.assertEqual(self.category.slug, "entradas")

    def test_category_str(self):
        self.assertEqual(str(self.category), "Entradas")


class MenuItemModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Platos Principales",
            slug="platos-principales"
        )
        self.menu_item = MenuItem.objects.create(
            title="Pasta Carbonara",
            price=15.99,
            category=self.category,
            description="Pasta con salsa carbonara"
        )

    def test_menu_item_creation(self):
        self.assertEqual(self.menu_item.title, "Pasta Carbonara")
        self.assertEqual(self.menu_item.price, 15.99)
        self.assertEqual(self.menu_item.category, self.category)

    def test_menu_item_str(self):
        self.assertEqual(str(self.menu_item), "Pasta Carbonara")


class BookingModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.booking = Booking.objects.create(
            user=self.user,
            name="Juan Pérez",
            email="juan@example.com",
            phone="123456789",
            date="2024-01-15",
            time="19:00",
            guests=4
        )

    def test_booking_creation(self):
        self.assertEqual(self.booking.name, "Juan Pérez")
        self.assertEqual(self.booking.user, self.user)
        self.assertEqual(self.booking.guests, 4)


class MenuItemAPITest(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Bebidas",
            slug="bebidas"
        )
        self.menu_item = MenuItem.objects.create(
            title="Café Americano",
            price=3.50,
            category=self.category
        )

    def test_get_menu_items(self):
        url = reverse('menu-items')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_single_menu_item(self):
        url = reverse('single-item', kwargs={'pk': self.menu_item.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Café Americano")


class BookingAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.token = RefreshToken.for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token.access_token}')

    def test_create_booking(self):
        url = reverse('bookings')
        data = {
            'name': 'María García',
            'email': 'maria@example.com',
            'phone': '987654321',
            'date': '2024-01-20',
            'time': '20:00',
            'guests': 2
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)

    def test_get_user_bookings(self):
        Booking.objects.create(
            user=self.user,
            name="Test Booking",
            email="test@example.com",
            phone="123456789",
            date="2024-01-15",
            time="19:00",
            guests=2
        )
        url = reverse('bookings')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class AuthenticationTest(APITestCase):
    def test_unauthorized_access(self):
        url = reverse('bookings')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authorized_access(self):
        user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        token = RefreshToken.for_user(user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token.access_token}')
        
        url = reverse('bookings')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
