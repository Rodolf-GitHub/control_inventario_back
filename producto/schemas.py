from ninja import Schema,ModelSchema
from producto.models import Producto
from producto.models import TiendaProductoProveedor
from typing import Optional
class ProductoSchema(ModelSchema):
    class Meta:
        model = Producto
        fields = '__all__'

class ProductoInSchema(Schema):
    nombre: str

class TiendaProductoProveedorSchema(ModelSchema):
    nombre_tienda: Optional[str]
    nombre_producto: Optional[str]
    nombre_proveedor: Optional[str]
    class Meta:
        model = TiendaProductoProveedor
        fields = '__all__'
    @staticmethod
    def resolve_nombre_tienda(obj):
        return obj.tienda.nombre
    @staticmethod
    def resolve_nombre_producto(obj):
        return obj.producto.nombre
    @staticmethod
    def resolve_nombre_proveedor(obj):
        return obj.proveedor.nombre

class TiendaProductoProveedorInSchema(Schema):
    tienda_id: int
    producto_id: int
    proveedor_id: int
    