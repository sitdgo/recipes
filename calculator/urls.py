from django.urls import path
from .views import recipe_view

urlpatterns = [
    # Динамический маршрут для обработки рецептов
    path('<str:recipe_name>/', recipe_view, name='recipe'),
]