from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'categories', views.CategoryViewSet, basename='category')
router.register(r'menu-items', views.MenuItemViewSet, basename='menuitem')
router.register(r'bookings', views.BookingViewSet, basename='booking')
router.register(r'cart', views.CartViewSet, basename='cart')
router.register(r'orders', views.OrderViewSet, basename='order')

urlpatterns = [
    path('', include(router.urls)),
    path('menu/', views.menu_items, name='menu-items'),
    path('menu/<int:pk>/', views.single_item, name='single-item'),
    path('bookings/', views.bookings, name='bookings'),
    path('cart/', views.cart, name='cart'),
    path('orders/', views.orders, name='orders'),
]
