from django.urls import path
from .views import display, displayDateTime  # Importa las vistas de esta app

urlpatterns = [
    path("hola/", display),
    path("ahora/", displayDateTime),
]