from django.urls import path
from . import views

urlpatterns = [
    path('', views.sesion, name='sesion'),
    path("reporte/", views.reportes, name="reporte"),
    path("registro/", views.registro, name="registro"),
    
    
]