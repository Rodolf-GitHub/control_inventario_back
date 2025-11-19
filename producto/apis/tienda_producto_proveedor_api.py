from ninja import Router
from producto.schemas import TiendaProductoProveedorSchema, TiendaProductoProveedorInSchema
from producto.models import TiendaProductoProveedor
from tienda.models import Tienda
from proveedor.models import Proveedor
from typing import List
from django.shortcuts import get_object_or_404

tp_router = Router(tags=["Tienda-Producto-Proveedor"]) 

@tp_router.get("/tpplist/{tienda_id}/", response=List[TiendaProductoProveedorSchema])
def listar_por_tienda(request, tienda_id: int):
    qs = TiendaProductoProveedor.objects.filter(tienda_id=tienda_id).select_related('tienda','producto','proveedor')
    return qs

@tp_router.post("/tpplist/crear/", response=TiendaProductoProveedorSchema)
def crear_tp(request, tp_in: TiendaProductoProveedorInSchema):
    tienda = get_object_or_404(Tienda, id=tp_in.tienda_id)
    proveedor = get_object_or_404(Proveedor, id=tp_in.proveedor_id)
    tp = TiendaProductoProveedor.objects.create(tienda=tienda, producto_id=tp_in.producto_id, proveedor=proveedor)
    return tp

@tp_router.delete("/tpplist/eliminar/{tp_id}/")
def eliminar_tp(request, tp_id: int):
    obj = get_object_or_404(TiendaProductoProveedor, id=tp_id)
    obj.delete()
    return {"mensaje": "Registro eliminado correctamente"}
