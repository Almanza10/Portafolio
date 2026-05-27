# gui/main_window.py
# Ventana principal de la aplicación con pestañas

import tkinter as tk
from tkinter import ttk, messagebox
from gui.cliente_view import ClienteView
from gui.pedido_view import PedidoView
from gui.factura_view import FacturaView


class MainWindow:
    """
    Ventana principal de la aplicación.
    Usa un Notebook (pestañas) para navegar entre las secciones:
    - Clientes
    - Pedidos
    - Facturas
    """

    def __init__(self):
        # Crear la ventana raíz
        self.__root = tk.Tk()
        self.__root.title("Sistema de Gestión de Pedidos y Facturación")
        self.__root.geometry("750x700")
        self.__root.resizable(True, True)

        self.__construir_ui()

    def __construir_ui(self):
        """Construye la interfaz principal con pestañas."""

        # Encabezado
        tk.Label(
            self.__root,
            text="📦 Sistema de Gestión de Pedidos",
            font=("Arial", 16, "bold"),
            bg="#3F51B5", fg="white"
        ).pack(fill="x", pady=0, ipady=8)

        # Notebook (pestañas)
        self.__notebook = ttk.Notebook(self.__root)
        self.__notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Pestaña Clientes
        tab_clientes = tk.Frame(self.__notebook)
        self.__notebook.add(tab_clientes, text="👤 Clientes")
        ClienteView(tab_clientes).pack(fill="both", expand=True)

        # Pestaña Pedidos
        tab_pedidos = tk.Frame(self.__notebook)
        self.__notebook.add(tab_pedidos, text="🛒 Pedidos")
        PedidoView(tab_pedidos).pack(fill="both", expand=True)

        # Pestaña Facturas
        tab_facturas = tk.Frame(self.__notebook)
        self.__notebook.add(tab_facturas, text="🧾 Facturas")
        FacturaView(tab_facturas).pack(fill="both", expand=True)

        # Pie de página
        tk.Label(
            self.__root,
            text="Proyecto POO - Universidad",
            font=("Arial", 8), fg="gray"
        ).pack(pady=4)

    def iniciar(self):
        """Lanza el loop principal de la interfaz."""
        self.__root.mainloop()
