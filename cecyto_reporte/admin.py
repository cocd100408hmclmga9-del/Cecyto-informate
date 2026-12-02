from django.contrib import admin
from .models import Sesion, Registro, Guardar, Eliminar, Consultando, Problemas
# Register your models here.
admin.site.register(Sesion)
admin.site.register(Registro)
admin.site.register(Guardar)
admin.site.register(Eliminar)
admin.site.register(Consultando)
admin.site.register(Problemas)