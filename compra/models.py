from django.db import models
from django.utils import timezone
# Create your models here.
class Compra(models.Model):
    fecha = models.DateField(default=timezone.now)
    tienda = models.ForeignKey('tienda.Tienda', on_delete=models.CASCADE)
    proveedor = models.ForeignKey('proveedor.Proveedor', on_delete=models.CASCADE)

    def __str__(self):
        return f"Compra {self.id} - {self.tienda.nombre} - {self.proveedor.nombre} - {self.fecha}"

class DetalleCompra(models.Model):
    compra = models.ForeignKey(Compra, on_delete=models.CASCADE)
    producto = models.ForeignKey('producto.Producto', on_delete=models.CASCADE)
    cantidad_comprada = models.PositiveIntegerField()
    inventario_previo = models.PositiveIntegerField()
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['compra', 'producto'], name='unique_compra_producto')
        ]

    def __str__(self):
        return f"Detalle Compra {self.id} - {self.producto.nombre} - Cantidad: {self.cantidad_comprada}"
    