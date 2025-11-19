from ninja import Router
from proveedor.schemas import ProveedorSchema, ProveedorInSchema
from proveedor.models import Proveedor
from typing import List
from django.shortcuts import get_object_or_404

proveedor_router = Router(tags=["Proveedor"]) 

@proveedor_router.get("/proveedores/listar/", response=List[ProveedorSchema])
def listar_proveedores(request):
    proveedores = Proveedor.objects.all()
    return proveedores

@proveedor_router.post("/proveedores/crear/", response=ProveedorSchema)
def crear_proveedor(request, proveedor_in: ProveedorInSchema):
    proveedor = Proveedor.objects.create(**proveedor_in.dict())
    return proveedor

@proveedor_router.patch("/proveedores/actualizar/{proveedor_id}/", response=ProveedorSchema)
def actualizar_proveedor(request, proveedor_id: int, proveedor_in: ProveedorInSchema):
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    for attr, value in proveedor_in.dict().items():
        setattr(proveedor, attr, value)
    proveedor.save()
    return proveedor

@proveedor_router.delete("/proveedores/eliminar/{proveedor_id}/")
def eliminar_proveedor(request, proveedor_id: int):
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    proveedor.delete()
    return {"mensaje": "Proveedor eliminado correctamente"}
