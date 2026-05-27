# dominio/persona.py
# Clase base abstracta que representa una persona
# Se usa herencia: Cliente hereda de Persona

class Persona:
    """
    Clase base que representa una persona genérica.
    Aplica el principio de herencia de la POO.
    """

    def __init__(self, nombre: str, telefono: str, direccion: str):
        # Atributos privados con encapsulamiento
        self.__nombre = nombre
        self.__telefono = telefono
        self.__direccion = direccion

    # ---- Getters y Setters (encapsulamiento) ----

    def get_nombre(self) -> str:
        return self.__nombre

    def set_nombre(self, nombre: str):
        self.__nombre = nombre

    def get_telefono(self) -> str:
        return self.__telefono

    def set_telefono(self, telefono: str):
        self.__telefono = telefono

    def get_direccion(self) -> str:
        return self.__direccion

    def set_direccion(self, direccion: str):
        self.__direccion = direccion

    def __str__(self):
        return f"Persona: {self.__nombre} | Tel: {self.__telefono}"
