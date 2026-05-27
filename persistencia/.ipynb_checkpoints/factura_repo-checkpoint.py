# persistencia/factura_repo.py
# CRUD de facturas en la base de datos

from persistencia.conexion import Conexion
from persistencia.pedido_repo import PedidoRepo
from dominio.factura import Factura


class FacturaRepo:
    """
    Repositorio de Factura: operaciones CRUD en MySQL.
    """

    def __init__(self):
        self.__pedido_repo = PedidoRepo()

    def guardar(self, factura: Factura) -> int:
        """
        Guarda una factura en la BD.
        Retorna el id generado.
        """
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        sql = "INSERT INTO facturas (pedido_id, total) VALUES (%s, %s)"
        cursor.execute(sql, (factura.get_pedido().get_id(), factura.get_total()))
        conexion.commit()
        nuevo_id = cursor.lastrowid
        cursor.close()
        return nuevo_id

    def obtener_todos(self) -> list:
        """Retorna todas las facturas."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, pedido_id, fecha, total FROM facturas ORDER BY fecha DESC")
        filas = cursor.fetchall()
        cursor.close()

        facturas = []
        for fila in filas:
            pedido = self.__pedido_repo.obtener_por_id(fila[1])
            f = Factura(pedido=pedido, id=fila[0], fecha=fila[2], total=float(fila[3]) if fila[3] else 0.0)
            facturas.append(f)
        return facturas

    def obtener_por_id(self, id: int) -> Factura:
        """Busca una factura por su id."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, pedido_id, fecha, total FROM facturas WHERE id = %s", (id,))
        fila = cursor.fetchone()
        cursor.close()

        if fila:
            pedido = self.__pedido_repo.obtener_por_id(fila[1])
            return Factura(pedido=pedido, id=fila[0], fecha=fila[2], total=float(fila[3]) if fila[3] else 0.0)
        return None

    def existe_para_pedido(self, pedido_id: int) -> bool:
        """Verifica si ya existe una factura para un pedido dado."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT id FROM facturas WHERE pedido_id = %s", (pedido_id,))
        fila = cursor.fetchone()
        cursor.close()
        return fila is not None
