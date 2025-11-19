from django.db import models
# Create your models here.
class Tienda(models.Model):
    nombre = models.CharField(max_length=100,unique=True)
    

    def __str__(self):
        return self.nombre

class TiendaProveedor(models.Model):
    tienda = models.ForeignKey(Tienda, on_delete=models.CASCADE)
    proveedor = models.ForeignKey('proveedor.Proveedor', on_delete=models.CASCADE)

    class Meta:
        unique_together = ('tienda', 'proveedor')

    def __str__(self):
        return f"{self.tienda.nombre} - {self.proveedor.nombre}"
