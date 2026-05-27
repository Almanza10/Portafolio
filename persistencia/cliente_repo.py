# persistencia/cliente_repo.py
# CRUD de clientes en la base de datos

from persistencia.conexion import Conexion
from dominio.cliente import Cliente


class ClienteRepo:
    """
    Repositorio de Cliente: maneja todas las operaciones
    de base de datos relacionadas con clientes (CRUD).
    """

    def guardar(self, cliente: Cliente) -> int:
        """
        Inserta un nuevo cliente en la BD.
        Retorna el id generado.
        """
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        sql = "INSERT INTO clientes (nombre, telefono, direccion) VALUES (%s, %s, %s)"
        valores = (cliente.get_nombre(), cliente.get_telefono(), cliente.get_direccion())
        cursor.execute(sql, valores)
        conexion.commit()
        nuevo_id = cursor.lastrowid
        cursor.close()
        return nuevo_id

    def obtener_todos(self) -> list:
        """
        Obtiene todos los clientes de la BD.
        Retorna una lista de objetos Cliente.
        """
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, telefono, direccion FROM clientes")
        filas = cursor.fetchall()
        cursor.close()

        clientes = []
        for fila in filas:
            c = Cliente(
                nombre=fila[1],
                telefono=fila[2],
                direccion=fila[3],
                id=fila[0]
            )
            clientes.append(c)
        return clientes

    def obtener_por_id(self, id: int) -> Cliente:
        """
        Busca un cliente por su id.
        Retorna el objeto Cliente o None si no existe.
        """
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, telefono, direccion FROM clientes WHERE id = %s", (id,))
        fila = cursor.fetchone()
        cursor.close()

        if fila:
            return Cliente(nombre=fila[1], telefono=fila[2], direccion=fila[3], id=fila[0])
        return None

    def actualizar(self, cliente: Cliente):
        """Actualiza los datos de un cliente existente."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        sql = "UPDATE clientes SET nombre=%s, telefono=%s, direccion=%s WHERE id=%s"
        valores = (cliente.get_nombre(), cliente.get_telefono(), cliente.get_direccion(), cliente.get_id())
        cursor.execute(sql, valores)
        conexion.commit()
        cursor.close()

    def eliminar(self, id: int):
        """Elimina un cliente por su id."""
        conexion = Conexion.obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM clientes WHERE id = %s", (id,))
        conexion.commit()
        cursor.close()
