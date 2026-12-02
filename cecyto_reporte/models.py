from django.db import models

# Create your models here.
from django.db import models

class Sesion(models.Model):
    correo = models.EmailField()
    contrasena = models.CharField(max_length=30)

    def __str__(self):
        return self.correo

class Registro(models.Model):
    nombre = models.CharField(max_length=30)
    correo_institucional = models.EmailField()
    contrasena = models.CharField(max_length=30)

    def __str__(self):
        return self.nombre

class Guardar(models.Model):
    nombre_estudiante = models.CharField(max_length=30)
    nombre_docente = models.CharField(max_length=30)
    contrasena = models.CharField(max_length=30)
    correo_institucional = models.EmailField()
    grupos = models.IntegerField()

    def __str__(self):
        return self.nombre_estudiante

class Eliminar(models.Model):
    nombre_estudiante = models.CharField(max_length=30)
    nombre_docente = models.CharField(max_length=30)
    contrasena = models.CharField(max_length=30)
    correo_institucional = models.EmailField()
    grupos = models.IntegerField()

    def __str__(self):
        return self.nombre_estudiante

class Consultando(models.Model):
    historial_alumno = models.CharField(max_length=50)
    numero_alumnos = models.IntegerField()
    numero_grupos = models.IntegerField()
    inasistencias = models.CharField(max_length=20)
    inasistencias_actuales = models.CharField(max_length=20)
    asistencias = models.CharField(max_length=20)
    asistencias_actuales = models.IntegerField()
    justificantes = models.CharField(max_length=20)
    justificantes_recibidos = models.IntegerField()

    def __str__(self):
        return self.historial_alumno

class Problemas(models.Model):
    problema = models.CharField(max_length=500)
    sugerencia = models.CharField(max_length=500)

    def __str__(self):
        return self.problema

