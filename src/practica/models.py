from django.db import models

# Create your models here.
class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre
    
class Participante(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='participantes')
    nombre = models.CharField(max_length=100)
    monto_aportado = models.DecimalField(max_digits=10, decimal_places=2, default=0) # type: ignore

    def __str__(self):
        return f"{self.nombre} en {self.evento.nombre}"
    
    