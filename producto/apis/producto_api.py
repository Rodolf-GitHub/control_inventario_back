from ninja import Router
from producto.schemas import ProductoSchema, ProductoInSchema
from producto.models import Producto
from typing import List
from django.shortcuts import get_object_or_404

producto_router = Router(tags=["Producto"]) 

@producto_router.get("/productos/listar/", response=List[ProductoSchema])
def listar_productos(request):
    productos = Producto.objects.all()
    return productos

@producto_router.post("/productos/crear/", response=ProductoSchema)
def crear_producto(request, producto_in: ProductoInSchema):
    producto = Producto.objects.create(**producto_in.dict())
    return producto

@producto_router.patch("/productos/actualizar/{producto_id}/", response=ProductoSchema)
def actualizar_producto(request, producto_id: int, producto_in: ProductoInSchema):
    producto = get_object_or_404(Producto, id=producto_id)
    for attr, value in producto_in.dict().items():
        setattr(producto, attr, value)
    producto.save()
    return producto

@producto_router.delete("/productos/eliminar/{producto_id}/")
def eliminar_producto(request, producto_id: int):
    producto = get_object_or_404(Producto, id=producto_id)
    producto.delete()
    return {"mensaje": "Producto eliminado correctamente"}
