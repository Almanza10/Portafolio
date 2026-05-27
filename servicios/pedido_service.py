# servicios/pedido_service.py
# Capa de servicios: lógica de negocio para pedidos

from dominio.pedido import Pedido
from persistencia.pedido_repo import PedidoRepo
from persistencia.cliente_repo import ClienteRepo
from persistencia.producto_repo import ProductoRepo


class PedidoService:
    """
    Servicio de Pedido: orquesta la creación y gestión de pedidos.
    Verifica stock, construye el objeto Pedido y lo persiste.
    """

    def __init__(self):
        self.__pedido_repo = PedidoRepo()
        self.__cliente_repo = ClienteRepo()
        self.__producto_repo = ProductoRepo()

    def crear_pedido(self, cliente_id: int, items: list) -> Pedido:
        """
        Crea un pedido completo.

        Parámetros:
            cliente_id: id del cliente que hace el pedido
            items: lista de tuplas (producto_id, cantidad)

        Retorna el objeto Pedido creado con su id asignado.
        Lanza ValueError si hay problemas de validación.
        """
        # 1. Obtener el cliente
        cliente = self.__cliente_repo.obtener_por_id(cliente_id)
        if cliente is None:
            raise ValueError(f"No existe el cliente con id {cliente_id}")

        # 2. Crear el pedido vacío
        pedido = Pedido(cliente)

        # 3. Agregar cada producto al pedido
        for producto_id, cantidad in items:
            producto = self.__producto_repo.obtener_por_id(producto_id)
            if producto is None:
                raise ValueError(f"No existe el producto con id {producto_id}")
            if not producto.hay_stock(cantidad):
                raise ValueError(f"Stock insuficiente para '{producto.get_nombre()}'. "
                                 f"Disponible: {producto.get_stock()}, solicitado: {cantidad}")
            pedido.agregar_producto(producto, cantidad)

        # 4. Validar que el pedido tenga al menos un producto
        if not pedido.validar():
            raise ValueError("El pedido debe tener al menos un producto.")

        # 5. Guardar en la base de datos
        nuevo_id = self.__pedido_repo.guardar(pedido)
        pedido.set_id(nuevo_id)
        return pedido

    def obtener_todos(self) -> list:
        """Retorna todos los pedidos."""
        return self.__pedido_repo.obtener_todos()

    def obtener_por_id(self, id: int) -> Pedido:
        """Retorna un pedido con todos sus detalles."""
        return self.__pedido_repo.obtener_por_id(id)

    def eliminar_pedido(self, id: int):
        """Elimina un pedido por su id."""
        self.__pedido_repo.eliminar(id)
