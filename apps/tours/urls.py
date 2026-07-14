from django.urls import path
# Импортируем index вместо home
from apps.tours.views import index, search_tours_view, catalog_view, tour_detail_view, about_view, contacts_view, reviews_view

urlpatterns = [
    # Используем index здесь
    path('', index, name='home'), 
    path('search/', search_tours_view, name='search_tours'),
    path('catalog/', catalog_view, name='catalog'),
    path('tour/<int:pk>/', tour_detail_view, name='tour_detail'),
    path('about/', about_view, name='about'),
    path('contacts/', contacts_view, name='contacts'),
    path('reviews/', reviews_view, name='reviews'),
]