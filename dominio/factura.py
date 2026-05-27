# dominio/factura.py
# Clase Factura: asociada a un Pedido

from datetime import datetime
from dominio.pedido import Pedido

# Tasa de impuesto (IVA Colombia = 19%)
IVA = 0.19


class Factura:
    """
    Representa una factura generada a partir de un pedido.
    Asociación con Pedido: una factura corresponde a un pedido.
    """

    def __init__(self, pedido: Pedido, id: int = None, fecha: datetime = None, total: float = 0.0):
        self.__id = id
        self.__pedido = pedido              # Asociación con Pedido
        self.__fecha = fecha if fecha else datetime.now()
        self.__total = total

    # ---- Getters ----

    def get_id(self) -> int:
        return self.__id

    def set_id(self, id: int):
        self.__id = id

    def get_pedido(self) -> Pedido:
        return self.__pedido

    def get_fecha(self) -> datetime:
        return self.__fecha

    def get_total(self) -> float:
        return self.__total

    # ---- Métodos de negocio ----

    def calcular_impuestos(self) -> float:
        """
        Calcula el IVA sobre el total del pedido.
        IVA = 19% (Colombia)
        """
        return self.__pedido.get_total() * IVA

    def generar_factura(self):
        """
        Genera la factura calculando el total con impuestos.
        Total factura = subtotal pedido + IVA
        """
        subtotal = self.__pedido.get_total()
        iva = self.calcular_impuestos()
        self.__total = subtotal + iva

    def __str__(self):
        subtotal = self.__pedido.get_total()
        iva = self.calcular_impuestos()
        return (f"========== FACTURA ==========\n"
                f"Factura No: {self.__id}\n"
                f"Fecha: {self.__fecha.strftime('%Y-%m-%d %H:%M')}\n"
                f"Cliente: {self.__pedido.get_cliente().get_nombre()}\n"
                f"Pedido No: {self.__pedido.get_id()}\n"
                f"-----------------------------\n"
                f"Subtotal:  ${subtotal:.2f}\n"
                f"IVA (19%): ${iva:.2f}\n"
                f"TOTAL:     ${self.__total:.2f}\n"
                f"=============================")
