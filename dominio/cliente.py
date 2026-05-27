# dominio/cliente.py
# Cliente hereda de Persona (herencia de POO)

from dominio.persona import Persona


class Cliente(Persona):
    """
    Representa un cliente del sistema.
    Hereda de Persona: tiene nombre, teléfono y dirección.
    Agrega un id propio de la base de datos.
    """

    def __init__(self, nombre: str, telefono: str, direccion: str, id: int = None):
        # Llamamos al constructor de la clase padre (Persona)
        super().__init__(nombre, telefono, direccion)
        self.__id = id  # El id viene de la BD (puede ser None si aún no se guarda)

    # ---- Getters y Setters del id ----

    def get_id(self) -> int:
        return self.__id

    def set_id(self, id: int):
        self.__id = id

    def validar(self) -> bool:
        """
        Valida que el cliente tenga al menos nombre.
        Retorna True si es válido, False si no.
        """
        if not self.get_nombre() or self.get_nombre().strip() == "":
            return False
        return True

    def __str__(self):
        return (f"Cliente [id={self.__id}] | "
                f"Nombre: {self.get_nombre()} | "
                f"Tel: {self.get_telefono()} | "
                f"Dir: {self.get_direccion()}")
