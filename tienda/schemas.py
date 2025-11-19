from ninja import Schema,ModelSchema
from tienda.models import Tienda
from tienda.models import TiendaProveedor
from typing import Optional

class TiendaSchema(ModelSchema):
    class Meta:
        model = Tienda
        fields = '__all__'

class TiendaInSchema(Schema):
    nombre: str

class TiendaProveedorSchema(ModelSchema):
    tienda_nombre: Optional[str]
    proveedor_nombre: Optional[str]
    class Meta:
        model = TiendaProveedor
        fields = '__all__'
    @staticmethod
    def resolve_tienda_nombre(obj):
        return obj.tienda.nombre
    @staticmethod
    def resolve_proveedor_nombre(obj):
        return obj.proveedor.nombre

class TiendaProveedorInSchema(Schema):
    tienda_id: int
    proveedor_id: int