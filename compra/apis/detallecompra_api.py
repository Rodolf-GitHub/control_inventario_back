from ninja import Router
from compra.schemas import DetalleCompraSchema, DetalleCompraInSchema
from compra.models import DetalleCompra, Compra
from producto.models import Producto
from typing import List
from django.shortcuts import get_object_or_404

detalle_router = Router(tags=["DetalleCompra"]) 

@detalle_router.get("/detalle-compras/{compra_id}/", response=List[DetalleCompraSchema])
def listar_detalles_por_compra(request, compra_id: int):
    qs = DetalleCompra.objects.filter(compra_id=compra_id).select_related('producto')
    return qs

@detalle_router.post("/detalle-compras/crear/", response=DetalleCompraSchema)
def crear_detalle(request, detalle_in: DetalleCompraInSchema):
    compra = get_object_or_404(Compra, id=detalle_in.compra_id)
    producto = get_object_or_404(Producto, id=detalle_in.producto_id)
    detalle = DetalleCompra.objects.create(
        compra=compra,
        producto=producto,
        cantidad_comprada=detalle_in.cantidad_comprada,
        inventario_previo=detalle_in.inventario_previo
    )
    return detalle

@detalle_router.delete("/detalle-compras/eliminar/{detalle_id}/")
def eliminar_detalle(request, detalle_id: int):
    obj = get_object_or_404(DetalleCompra, id=detalle_id)
    obj.delete()
    return {"mensaje": "DetalleCompra eliminado correctamente"}
