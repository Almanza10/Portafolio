# persistencia/producto_repo.py
# CRUD de productos en la base de datos

from persistencia.conexion import Conexion
from dominio.producto import Producto


class ProductoRepo:
    """
    Repositorio de Producto: operaciones CRUD en MySQL.
    """

    def guardar(self, producto: Producto) -> int:
        """Inserta un nuevo producto. Retorna el id generado."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        sql = "INSERT INTO productos (nombre, precio, stock) VALUES (%s, %s, %s)"
        valores = (producto.get_nombre(), producto.get_precio(), producto.get_stock())
        cursor.execute(sql, valores)
        conexion.commit()
        nuevo_id = cursor.lastrowid
        cursor.close()
        return nuevo_id

    def obtener_todos(self) -> list:
        """Retorna todos los productos como lista de objetos Producto."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, precio, stock FROM productos")
        filas = cursor.fetchall()
        cursor.close()

        productos = []
        for fila in filas:
            p = Producto(nombre=fila[1], precio=float(fila[2]), stock=fila[3], id=fila[0])
            productos.append(p)
        return productos

    def obtener_por_id(self, id: int) -> Producto:
        """Busca un producto por su id."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, precio, stock FROM productos WHERE id = %s", (id,))
        fila = cursor.fetchone()
        cursor.close()

        if fila:
            return Producto(nombre=fila[1], precio=float(fila[2]), stock=fila[3], id=fila[0])
        return None

    def actualizar(self, producto: Producto):
        """Actualiza los datos de un producto."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        sql = "UPDATE productos SET nombre=%s, precio=%s, stock=%s WHERE id=%s"
        valores = (producto.get_nombre(), producto.get_precio(), producto.get_stock(), producto.get_id())
        cursor.execute(sql, valores)
        conexion.commit()
        cursor.close()

    def actualizar_stock(self, id: int, nuevo_stock: int):
        """Actualiza únicamente el stock de un producto."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("UPDATE productos SET stock=%s WHERE id=%s", (nuevo_stock, id))
        conexion.commit()
        cursor.close()

    def eliminar(self, id: int):
        """Elimina un producto por su id."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM productos WHERE id = %s", (id,))
        conexion.commit()
        cursor.close()
