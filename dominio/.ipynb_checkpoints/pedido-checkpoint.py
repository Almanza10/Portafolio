# dominio/pedido.py
# Clase Pedido: composición con DetallePedido, asociación con Cliente

from datetime import datetime
from dominio.cliente import Cliente
from dominio.producto import Producto
from dominio.detalle_pedido import DetallePedido


class Pedido:
    """
    Representa un pedido hecho por un cliente.
    - Asociación con Cliente (un pedido pertenece a un cliente)
    - Composición con DetallePedido (el pedido contiene detalles)
    """

    def __init__(self, cliente: Cliente, id: int = None, fecha: datetime = None, total: float = 0.0):
        self.__id = id
        self.__cliente = cliente            # Asociación con Cliente
        self.__detalles = []               # Lista de DetallePedido (composición)
        self.__total = total
        self.__fecha = fecha if fecha else datetime.now()

    # ---- Getters y Setters ----

    def get_id(self) -> int:
        return self.__id

    def set_id(self, id: int):
        self.__id = id

    def get_cliente(self) -> Cliente:
        return self.__cliente

    def get_detalles(self) -> list:
        return self.__detalles

    def set_detalles(self, detalles: list):
        self.__detalles = detalles

    def get_total(self) -> float:
        return self.__total

    def get_fecha(self) -> datetime:
        return self.__fecha

    # ---- Métodos de negocio ----

    def agregar_producto(self, producto: Producto, cantidad: int):
        """
        Agrega un producto al pedido creando un DetallePedido.
        Calcula el subtotal automáticamente.
        """
        detalle = DetallePedido(producto, cantidad)
        detalle.calcular_subtotal()
        self.__detalles.append(detalle)

    def calcular_total(self) -> float:
        """
        Suma todos los subtotales de los detalles del pedido.
        Retorna el total del pedido.
        """
        self.__total = sum(d.calcular_subtotal() for d in self.__detalles)
        return self.__total

    def validar(self) -> bool:
        """
        Valida que el pedido tenga cliente y al menos un producto.
        """
        if self.__cliente is None:
            return False
        if len(self.__detalles) == 0:
            return False
        return True

    def __str__(self):
        lineas = [f"Pedido [id={self.__id}] | Cliente: {self.__cliente.get_nombre()} | "
                  f"Fecha: {self.__fecha.strftime('%Y-%m-%d %H:%M')} | Total: ${self.__total:.2f}"]
        for d in self.__detalles:
            lineas.append(str(d))
        return "\n".join(lineas)
