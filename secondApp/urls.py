from django.urls import path
from .views import saludo  # Importa las vistas de esta app

urlpatterns = [
    path("saludo/", saludo),
]