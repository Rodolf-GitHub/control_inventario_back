from ninja import Router
from tienda.schemas import TiendaSchema, TiendaInSchema
from tienda.models import Tienda
from typing import List
from django.shortcuts import get_object_or_404

tienda_router = Router(tags=["Tienda"])

@tienda_router.get("/tiendas/listar/", response=List[TiendaSchema])
def listar_tiendas(request):
    tiendas = Tienda.objects.all()
    return tiendas

@tienda_router.post("/tiendas/crear/", response=TiendaSchema)
def crear_tienda(request, tienda_in: TiendaInSchema):
    tienda = Tienda.objects.create(**tienda_in.dict())
    return tienda

@tienda_router.patch("/tiendas/actualizar/{tienda_id}/", response=TiendaSchema)
def actualizar_tienda(request, tienda_id: int, tienda_in: TiendaInSchema):
    tienda = get_object_or_404(Tienda, id=tienda_id)
    for attr, value in tienda_in.dict().items():
        setattr(tienda, attr, value)
    tienda.save()
    return tienda

@tienda_router.delete("/tiendas/eliminar/{tienda_id}/")
def eliminar_tienda(request, tienda_id: int):
    tienda = get_object_or_404(Tienda, id=tienda_id)
    tienda.delete()
    return {"mensaje": "Tienda eliminada correctamente"}



