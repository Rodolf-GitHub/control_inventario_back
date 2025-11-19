from ninja import Schema,ModelSchema
from compra.models import Compra, DetalleCompra
from datetime import date

class CompraSchema(ModelSchema):
    class Meta:
        model = Compra
        fields = '__all__'

class CompraInSchema(Schema):
    fecha: date
    tienda_id: int
    proveedor_id: int

class DetalleCompraSchema(ModelSchema):
    class Meta:
        model = DetalleCompra
        fields = '__all__'

class DetalleCompraInSchema(Schema):
    compra_id: int
    producto_id: int
    cantidad_comprada: int
    inventario_previo: int
    