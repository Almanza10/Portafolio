# gui/factura_view.py
# Vista para generar y consultar facturas

import tkinter as tk
from tkinter import ttk, messagebox
from servicios.factura_service import FacturaService
from servicios.pedido_service import PedidoService


class FacturaView(tk.Frame):
    """
    Vista para generar facturas y ver las existentes.
    Selecciona un pedido y genera su factura con IVA.
    """

    def __init__(self, master):
        super().__init__(master)
        self.__factura_service = FacturaService()
        self.__pedido_service = PedidoService()

        self.__construir_ui()
        self.__cargar_datos()

    def __construir_ui(self):
        """Construye la interfaz de la vista de facturas."""

        tk.Label(self, text="Gestión de Facturas", font=("Arial", 14, "bold")).grid(
            row=0, column=0, columnspan=4, pady=10)

        # ---- Selección de pedido para facturar ----
        tk.Label(self, text="Seleccionar Pedido:").grid(row=1, column=0, sticky="e", padx=5)
        self.__combo_pedido = ttk.Combobox(self, width=35, state="readonly")
        self.__combo_pedido.grid(row=1, column=1, columnspan=2, pady=6, sticky="w")

        tk.Button(self, text="Generar Factura", bg="#9C27B0", fg="white",
                  command=self.__generar_factura).grid(row=2, column=1, pady=8, sticky="w")

        # ---- Área de visualización de la factura ----
        tk.Label(self, text="Vista previa:", font=("Arial", 10, "bold")).grid(
            row=3, column=0, columnspan=4, pady=(10, 2))

        self.__text_factura = tk.Text(self, width=55, height=14, font=("Courier", 10),
                                      state="disabled", bg="#f9f9f9")
        self.__text_factura.grid(row=4, column=0, columnspan=4, padx=10, pady=5)

        # ---- Tabla de facturas registradas ----
        ttk.Separator(self, orient="horizontal").grid(
            row=5, column=0, columnspan=4, sticky="ew", pady=10)

        tk.Label(self, text="Facturas Emitidas", font=("Arial", 12, "bold")).grid(
            row=6, column=0, columnspan=4)

        columnas = ("ID Factura", "ID Pedido", "Cliente", "Fecha", "Total")
        self.__tabla = ttk.Treeview(self, columns=columnas, show="headings", height=7)
        for col in columnas:
            self.__tabla.heading(col, text=col)
            self.__tabla.column(col, width=120)
        self.__tabla.column("ID Factura", width=70)
        self.__tabla.column("ID Pedido", width=70)
        self.__tabla.grid(row=7, column=0, columnspan=4, padx=10, pady=5)

        tk.Button(self, text="🔄 Actualizar", command=self.__cargar_facturas).grid(
            row=8, column=0, columnspan=4, pady=5)

    def __cargar_datos(self):
        """Carga los pedidos disponibles para facturar."""
        pedidos = self.__pedido_service.obtener_todos()
        self.__pedidos_map = {
            f"#{p.get_id()} - {p.get_cliente().get_nombre()} (${p.get_total():.2f})": p.get_id()
            for p in pedidos
        }
        self.__combo_pedido["values"] = list(self.__pedidos_map.keys())
        self.__cargar_facturas()

    def __generar_factura(self):
        """Genera una factura para el pedido seleccionado."""
        seleccion = self.__combo_pedido.get()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un pedido para facturar.")
            return

        pedido_id = self.__pedidos_map[seleccion]

        try:
            factura = self.__factura_service.generar_factura(pedido_id)
            # Mostrar la factura en el área de texto
            self.__mostrar_factura(factura)
            messagebox.showinfo("Éxito", f"Factura #{factura.get_id()} generada correctamente.")
            self.__cargar_facturas()
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error inesperado", str(e))

    def __mostrar_factura(self, factura):
        """Muestra el contenido de la factura en el área de texto."""
        self.__text_factura.config(state="normal")
        self.__text_factura.delete("1.0", tk.END)
        self.__text_factura.insert(tk.END, str(factura))
        self.__text_factura.config(state="disabled")

    def __cargar_facturas(self):
        """Carga todas las facturas desde la BD en la tabla."""
        for fila in self.__tabla.get_children():
            self.__tabla.delete(fila)

        facturas = self.__factura_service.obtener_todas()
        for f in facturas:
            self.__tabla.insert("", "end", values=(
                f.get_id(),
                f.get_pedido().get_id(),
                f.get_pedido().get_cliente().get_nombre(),
                f.get_fecha().strftime("%Y-%m-%d %H:%M"),
                f"${f.get_total():.2f}"
            ))
