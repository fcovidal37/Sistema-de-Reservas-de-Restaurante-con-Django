
from django.db import models

# Create your models here.



class Reserva(models.Model):
	nombre_cliente = models.CharField(max_length=100)
	fecha = models.DateField()
	hora = models.TimeField()
	personas = models.IntegerField()
	creada_en = models.DateTimeField(auto_now_add=True)

def __str__(self):
	return f"{self.nombre_cliente} - {self.fecha} {self.hora}"

#class Mesa(models.Model):
#	reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE, related_name="mesas")
#	titulo = models.CharField(max_length=150)
#	hecho = models.BooleanField(default=False)
