from ninja import Schema,ModelSchema
from proveedor.models import Proveedor
from proveedor.models import ProveedorProducto
from typing import Optional
class ProveedorSchema(ModelSchema):
    class Meta:
        model = Proveedor
        fields = '__all__'

class ProveedorInSchema(Schema):
    nombre: str

class ProveedorProductoSchema(ModelSchema):
    proveedor_nombre: Optional[str]
    producto_nombre: Optional[str]
    class Meta:
        model = ProveedorProducto
        fields = '__all__'
    @staticmethod
    def resolve_proveedor_nombre(obj):
        return obj.proveedor.nombre
    @staticmethod
    def resolve_producto_nombre(obj):
        return obj.producto.nombre

class ProveedorProductoInSchema(Schema):
    proveedor_id: int
    producto_id: int