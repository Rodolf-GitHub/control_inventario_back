from ninja import Router
from compra.schemas import CompraSchema, CompraInSchema
from compra.models import Compra
from typing import List
from django.shortcuts import get_object_or_404

compra_router = Router(tags=["Compra"]) 

@compra_router.get("/compras/listar/", response=List[CompraSchema])
def listar_compras(request):
    qs = Compra.objects.select_related('tienda','proveedor').all()
    return qs

@compra_router.post("/compras/crear/", response=CompraSchema)
def crear_compra(request, compra_in: CompraInSchema):
    compra = Compra.objects.create(**compra_in.dict())
    return compra

@compra_router.patch("/compras/actualizar/{compra_id}/", response=CompraSchema)
def actualizar_compra(request, compra_id: int, compra_in: CompraInSchema):
    compra = get_object_or_404(Compra, id=compra_id)
    for attr, value in compra_in.dict().items():
        setattr(compra, attr, value)
    compra.save()
    return compra

@compra_router.delete("/compras/eliminar/{compra_id}/")
def eliminar_compra(request, compra_id: int):
    compra = get_object_or_404(Compra, id=compra_id)
    compra.delete()
    return {"mensaje": "Compra eliminada correctamente"}
