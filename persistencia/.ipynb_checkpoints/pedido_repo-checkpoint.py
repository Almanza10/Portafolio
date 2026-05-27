# persistencia/pedido_repo.py
# CRUD de pedidos y sus detalles en la base de datos

from persistencia.conexion import Conexion
from persistencia.cliente_repo import ClienteRepo
from persistencia.producto_repo import ProductoRepo
from dominio.pedido import Pedido
from dominio.detalle_pedido import DetallePedido


class PedidoRepo:
    """
    Repositorio de Pedido: maneja pedidos y sus detalles en MySQL.
    """

    def __init__(self):
        self.__cliente_repo = ClienteRepo()
        self.__producto_repo = ProductoRepo()

    def guardar(self, pedido: Pedido) -> int:
        """
        Guarda un pedido completo: primero el pedido, luego sus detalles.
        Retorna el id del pedido creado.
        """
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()

        # 1. Insertar el pedido principal
        sql_pedido = "INSERT INTO pedidos (cliente_id, total) VALUES (%s, %s)"
        pedido.calcular_total()
        cursor.execute(sql_pedido, (pedido.get_cliente().get_id(), pedido.get_total()))
        pedido_id = cursor.lastrowid

        # 2. Insertar cada detalle del pedido
        sql_detalle = """INSERT INTO detalle_pedidos (pedido_id, producto_id, cantidad, subtotal)
                         VALUES (%s, %s, %s, %s)"""
        for detalle in pedido.get_detalles():
            subtotal = detalle.calcular_subtotal()
            cursor.execute(sql_detalle, (
                pedido_id,
                detalle.get_producto().get_id(),
                detalle.get_cantidad(),
                subtotal
            ))
            # Descontamos del stock en la BD
            producto = detalle.get_producto()
            nuevo_stock = producto.get_stock() - detalle.get_cantidad()
            self.__producto_repo.actualizar_stock(producto.get_id(), nuevo_stock)

        conexion.commit()
        cursor.close()
        return pedido_id

    def obtener_todos(self) -> list:
        """Retorna todos los pedidos (sin detalles, para listados)."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT p.id, p.cliente_id, p.fecha, p.total
            FROM pedidos p
            ORDER BY p.fecha DESC
        """)
        filas = cursor.fetchall()
        cursor.close()

        pedidos = []
        for fila in filas:
            cliente = self.__cliente_repo.obtener_por_id(fila[1])
            p = Pedido(cliente=cliente, id=fila[0], fecha=fila[2], total=float(fila[3]) if fila[3] else 0.0)
            pedidos.append(p)
        return pedidos

    def obtener_por_id(self, id: int) -> Pedido:
        """Retorna un pedido completo con sus detalles."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()

        # Obtener pedido
        cursor.execute("SELECT id, cliente_id, fecha, total FROM pedidos WHERE id = %s", (id,))
        fila = cursor.fetchone()
        if not fila:
            cursor.close()
            return None

        cliente = self.__cliente_repo.obtener_por_id(fila[1])
        pedido = Pedido(cliente=cliente, id=fila[0], fecha=fila[2], total=float(fila[3]) if fila[3] else 0.0)

        # Obtener detalles del pedido
        cursor.execute("""
            SELECT dp.id, dp.producto_id, dp.cantidad, dp.subtotal
            FROM detalle_pedidos dp
            WHERE dp.pedido_id = %s
        """, (id,))
        filas_det = cursor.fetchall()
        cursor.close()

        detalles = []
        for fd in filas_det:
            producto = self.__producto_repo.obtener_por_id(fd[1])
            det = DetallePedido(producto=producto, cantidad=fd[2], id=fd[0], pedido_id=id)
            det.calcular_subtotal()
            detalles.append(det)

        pedido.set_detalles(detalles)
        return pedido

    def eliminar(self, id: int):
        """Elimina un pedido (los detalles se eliminan en cascada)."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM pedidos WHERE id = %s", (id,))
        conexion.commit()
        cursor.close()
