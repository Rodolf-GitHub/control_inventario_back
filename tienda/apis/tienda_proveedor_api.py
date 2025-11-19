from ninja import Router
from tienda.schemas import TiendaProveedorSchema, TiendaProveedorInSchema
from tienda.models import Tienda,TiendaProveedor
from proveedor.models import Proveedor
from typing import List
from django.shortcuts import get_object_or_404

tienda_proveedor_router = Router(tags=["Tienda-Proveedor"])

@tienda_proveedor_router.get("/tienda-proveedores/{tienda_id}/", response=List[TiendaProveedorSchema])
def listar_tienda_proveedores(request, tienda_id: int):
    tienda_proveedores = TiendaProveedor.objects.filter(tienda_id=tienda_id)
    return tienda_proveedores

@tienda_proveedor_router.post("/tienda-proveedores/crear/", response=TiendaProveedorSchema)
def crear_tienda_proveedor(request, tienda_proveedor_in: TiendaProveedorInSchema):
    tienda = get_object_or_404(Tienda, id=tienda_proveedor_in.tienda_id)
    proveedor = get_object_or_404(Proveedor, id=tienda_proveedor_in.proveedor_id)
    tienda_proveedor = TiendaProveedor.objects.create(tienda=tienda, proveedor=proveedor)
    return tienda_proveedor

@tienda_proveedor_router.delete("/tienda-proveedores/eliminar/{tienda_proveedor_id}/")
def eliminar_tienda_proveedor(request, tienda_proveedor_id: int):
    tienda_proveedor = get_object_or_404(TiendaProveedor, id=tienda_proveedor_id)
    tienda_proveedor.delete()
    return {"mensaje": "Tienda-Proveedor eliminada correctamente"}