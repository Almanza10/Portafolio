# dominio/producto.py
# Clase que representa un producto del inventario

class Producto:
    """
    Representa un producto que puede ser vendido.
    Tiene encapsulamiento con atributos privados y métodos públicos.
    """

    def __init__(self, nombre: str, precio: float, stock: int, id: int = None):
        self.__id = id
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    # ---- Getters y Setters ----

    def get_id(self) -> int:
        return self.__id

    def set_id(self, id: int):
        self.__id = id

    def get_nombre(self) -> str:
        return self.__nombre

    def set_nombre(self, nombre: str):
        self.__nombre = nombre

    def get_precio(self) -> float:
        return self.__precio

    def set_precio(self, precio: float):
        self.__precio = precio

    def get_stock(self) -> int:
        return self.__stock

    def set_stock(self, stock: int):
        self.__stock = stock

    # ---- Métodos de negocio ----

    def actualizar_stock(self, cantidad: int):
        """
        Reduce el stock según la cantidad vendida.
        cantidad debe ser positivo (unidades vendidas).
        """
        self.__stock -= cantidad

    def hay_stock(self, cantidad: int) -> bool:
        """
        Verifica si hay suficiente stock para una cantidad pedida.
        Retorna True si hay suficiente, False si no.
        """
        return self.__stock >= cantidad

    def __str__(self):
        return (f"Producto [id={self.__id}] | "
                f"{self.__nombre} | "
                f"Precio: ${self.__precio:.2f} | "
                f"Stock: {self.__stock}")
