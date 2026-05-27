# servicios/cliente_service.py
# Capa de servicios: lógica de negocio para clientes

from dominio.cliente import Cliente
from persistencia.cliente_repo import ClienteRepo


class ClienteService:
    """
    Servicio de Cliente: orquesta la lógica de negocio.
    Intermedia entre la GUI y el repositorio.
    """

    def __init__(self):
        self.__repo = ClienteRepo()

    def registrar_cliente(self, nombre: str, telefono: str, direccion: str) -> Cliente:
        """
        Crea y guarda un nuevo cliente.
        Valida los datos antes de guardar.
        Lanza ValueError si los datos son inválidos.
        """
        cliente = Cliente(nombre, telefono, direccion)

        if not cliente.validar():
            raise ValueError("El nombre del cliente no puede estar vacío.")

        nuevo_id = self.__repo.guardar(cliente)
        cliente.set_id(nuevo_id)
        return cliente

    def obtener_todos(self) -> list:
        """Retorna la lista de todos los clientes."""
        return self.__repo.obtener_todos()

    def obtener_por_id(self, id: int) -> Cliente:
        """Busca un cliente por id. Retorna None si no existe."""
        return self.__repo.obtener_por_id(id)

    def actualizar_cliente(self, id: int, nombre: str, telefono: str, direccion: str):
        """Actualiza los datos de un cliente existente."""
        cliente = Cliente(nombre, telefono, direccion, id)
        if not cliente.validar():
            raise ValueError("El nombre del cliente no puede estar vacío.")
        self.__repo.actualizar(cliente)

    def eliminar_cliente(self, id: int):
        """Elimina un cliente por su id."""
        self.__repo.eliminar(id)
