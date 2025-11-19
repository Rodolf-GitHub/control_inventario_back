from django.db import models
# Create your models here.
class Producto(models.Model):
    nombre = models.CharField(max_length=100,unique=True)
    def __str__(self):
        return self.nombre

class TiendaProductoProoveedor(models.Model):
    tienda = models.ForeignKey('tienda.Tienda', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    proveedor = models.ForeignKey('proveedor.Proveedor', on_delete=models.CASCADE)

    class Meta:
        unique_together = ('tienda', 'producto', 'proveedor')

    def __str__(self):
        return f"{self.tienda.nombre} - {self.producto.nombre} - {self.proveedor.nombre}"