# Ref

from django.urls import path
from . import views  # Importamos las vistas de la app

urlpatterns = [
    path("", views.lista_reservas, name='lista_reservas'),
    path('nueva/', views.nueva_reserva, name='nueva_reserva'),
    path('cancelar/<int:id>/', views.cancelar_reserva, name='cancelar_reserva'),
]


