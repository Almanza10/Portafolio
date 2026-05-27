# servicios/factura_service.py
# Capa de servicios: lógica de negocio para facturas

from dominio.factura import Factura
from persistencia.factura_repo import FacturaRepo
from persistencia.pedido_repo import PedidoRepo


class FacturaService:
    """
    Servicio de Factura: genera facturas a partir de pedidos.
    """

    def __init__(self):
        self.__factura_repo = FacturaRepo()
        self.__pedido_repo = PedidoRepo()

    def generar_factura(self, pedido_id: int) -> Factura:
        """
        Genera una factura para un pedido existente.
        Lanza ValueError si el pedido no existe o ya tiene factura.
        """
        # Verificar que el pedido existe
        pedido = self.__pedido_repo.obtener_por_id(pedido_id)
        if pedido is None:
            raise ValueError(f"No existe el pedido con id {pedido_id}")

        # Verificar que no tenga factura ya generada
        if self.__factura_repo.existe_para_pedido(pedido_id):
            raise ValueError(f"El pedido {pedido_id} ya tiene una factura generada.")

        # Crear y calcular la factura
        factura = Factura(pedido)
        factura.generar_factura()

        # Guardar en BD
        nuevo_id = self.__factura_repo.guardar(factura)
        factura.set_id(nuevo_id)
        return factura

    def obtener_todas(self) -> list:
        """Retorna todas las facturas."""
        return self.__factura_repo.obtener_todos()

    def obtener_por_id(self, id: int) -> Factura:
        """Retorna una factura por su id."""
        return self.__factura_repo.obtener_por_id(id)
