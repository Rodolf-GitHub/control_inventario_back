from ninja import NinjaAPI

# Routers importados de las apps
from tienda.apis.tienda_api import tienda_router
from tienda.apis.tienda_proveedor_api import tienda_proveedor_router
from producto.apis.producto_api import producto_router
from producto.apis.tienda_producto_proveedor_api import tp_router
from proveedor.apis.proveedor_api import proveedor_router
from proveedor.apis.proveedor_producto_api import pp_router
from compra.apis.compra_api import compra_router
from compra.apis.detallecompra_api import detalle_router

api = NinjaAPI(title="Control Inventario API")

# Registrar routers
api.add_router('/tienda/', tienda_router)
api.add_router('/tienda/', tienda_proveedor_router)
api.add_router('/producto/', producto_router)
api.add_router('/producto/', tp_router)
api.add_router('/proveedor/', proveedor_router)
api.add_router('/proveedor/', pp_router)
api.add_router('/compra/', compra_router)
api.add_router('/compra/', detalle_router)

