from ninja import Router
from proveedor.schemas import ProveedorProductoSchema, ProveedorProductoInSchema
from proveedor.models import ProveedorProducto
from proveedor.models import Proveedor
from producto.models import Producto
from typing import List
from django.shortcuts import get_object_or_404

pp_router = Router(tags=["Proveedor-Producto"]) 

@pp_router.get("/proveedor-productos/{proveedor_id}/", response=List[ProveedorProductoSchema])
def listar_por_proveedor(request, proveedor_id: int):
    qs = ProveedorProducto.objects.filter(proveedor_id=proveedor_id).select_related('proveedor','producto')
    return qs

@pp_router.post("/proveedor-productos/crear/", response=ProveedorProductoSchema)
def crear_pp(request, pp_in: ProveedorProductoInSchema):
    proveedor = get_object_or_404(Proveedor, id=pp_in.proveedor_id)
    producto = get_object_or_404(Producto, id=pp_in.producto_id)
    pp = ProveedorProducto.objects.create(proveedor=proveedor, producto=producto)
    return pp

@pp_router.delete("/proveedor-productos/eliminar/{pp_id}/")
def eliminar_pp(request, pp_id: int):
    obj = get_object_or_404(ProveedorProducto, id=pp_id)
    obj.delete()
    return {"mensaje": "Registro eliminado correctamente"}
