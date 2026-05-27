# dominio/detalle_pedido.py
# Representa una línea dentro de un pedido (producto + cantidad)

from dominio.producto import Producto


class DetallePedido:
    """
    Representa un detalle (ítem) dentro de un pedido.
    Asociación con Producto: cada detalle tiene un producto.
    """

    def __init__(self, producto: Producto, cantidad: int, id: int = None, pedido_id: int = None):
        self.__id = id
        self.__pedido_id = pedido_id
        self.__producto = producto      # Asociación con Producto
        self.__cantidad = cantidad
        self.__subtotal = 0.0

    # ---- Getters ----

    def get_id(self) -> int:
        return self.__id

    def get_pedido_id(self) -> int:
        return self.__pedido_id

    def set_pedido_id(self, pedido_id: int):
        self.__pedido_id = pedido_id

    def get_producto(self) -> Producto:
        return self.__producto

    def get_cantidad(self) -> int:
        return self.__cantidad

    def get_subtotal(self) -> float:
        return self.__subtotal

    # ---- Métodos de negocio ----

    def calcular_subtotal(self) -> float:
        """
        Calcula el subtotal: precio del producto * cantidad.
        Guarda y retorna el resultado.
        """
        self.__subtotal = self.__producto.get_precio() * self.__cantidad
        return self.__subtotal

    def __str__(self):
        return (f"  Detalle: {self.__producto.get_nombre()} x{self.__cantidad} "
                f"= ${self.calcular_subtotal():.2f}")
