# persistencia/conexion.py
# Maneja la conexión a la base de datos MySQL

import mysql.connector
from mysql.connector import Error


class Conexion:
    """
    Clase que gestiona la conexión a la base de datos MySQL.
    Patrón Singleton básico: solo una conexión activa a la vez.
    """

    # Datos de conexión - ajusta según tu configuración local
    HOST = "localhost"
    USUARIO = "root"
    CONTRASENA = "Epsilon1010"       # <- Cambia por tu contraseña de MySQL
    BASE_DATOS = "gestion_pedidos"

    _conexion = None  # Atributo de clase para el singleton

    @classmethod
    def obtener_conexion(cls):
        """
        Retorna una conexión activa a la base de datos.
        Si no existe, la crea.
        """
        try:
            if cls._conexion is None or not cls._conexion.is_connected():
                cls._conexion = mysql.connector.connect(
                    host=cls.HOST,
                    user=cls.USUARIO,
                    password=cls.CONTRASENA,
                    database=cls.BASE_DATOS
                )
                print("✅ Conexión a MySQL establecida")
            return cls._conexion
        except Error as e:
            print(f"❌ Error al conectar a MySQL: {e}")
            raise e

    @classmethod
    def cerrar_conexion(cls):
        """Cierra la conexión si está abierta."""
        if cls._conexion and cls._conexion.is_connected():
            cls._conexion.close()
            print("🔌 Conexión cerrada")
