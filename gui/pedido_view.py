# gui/pedido_view.py
# Vista para crear y ver pedidos

import tkinter as tk
from tkinter import ttk, messagebox
from servicios.pedido_service import PedidoService
from persistencia.cliente_repo import ClienteRepo
from persistencia.producto_repo import ProductoRepo


class PedidoView(tk.Frame):
    """
    Vista para crear nuevos pedidos y ver los existentes.
    Permite seleccionar cliente, agregar productos y guardar el pedido.
    """

    def __init__(self, master):
        super().__init__(master)
        self.__service = PedidoService()
        self.__cliente_repo = ClienteRepo()
        self.__producto_repo = ProductoRepo()
        self.__items_pedido = []  # Lista de (producto_id, nombre, precio, cantidad)

        self.__construir_ui()
        self.__cargar_datos()

    def __construir_ui(self):
        """Construye la interfaz del formulario de pedidos."""

        tk.Label(self, text="Crear Nuevo Pedido", font=("Arial", 14, "bold")).grid(
            row=0, column=0, columnspan=5, pady=10)

        # ---- Selección de cliente ----
        tk.Label(self, text="Cliente:").grid(row=1, column=0, sticky="e", padx=5)
        self.__combo_cliente = ttk.Combobox(self, width=30, state="readonly")
        self.__combo_cliente.grid(row=1, column=1, columnspan=2, pady=4, sticky="w")

        # ---- Selección de producto ----
        tk.Label(self, text="Producto:").grid(row=2, column=0, sticky="e", padx=5)
        self.__combo_producto = ttk.Combobox(self, width=30, state="readonly")
        self.__combo_producto.grid(row=2, column=1, columnspan=2, pady=4, sticky="w")

        tk.Label(self, text="Cantidad:").grid(row=3, column=0, sticky="e", padx=5)
        self.__entry_cantidad = tk.Entry(self, width=10)
        self.__entry_cantidad.grid(row=3, column=1, sticky="w", pady=4)

        tk.Button(self, text="+ Agregar producto", bg="#FF9800", fg="white",
                  command=self.__agregar_producto).grid(row=3, column=2, padx=5)

        # ---- Tabla de items del pedido actual ----
        tk.Label(self, text="Productos en este pedido:", font=("Arial", 10, "bold")).grid(
            row=4, column=0, columnspan=5, pady=(10, 2))

        columnas_items = ("Producto", "Precio Unit.", "Cantidad", "Subtotal")
        self.__tabla_items = ttk.Treeview(self, columns=columnas_items, show="headings", height=6)
        for col in columnas_items:
            self.__tabla_items.heading(col, text=col)
            self.__tabla_items.column(col, width=130)
        self.__tabla_items.grid(row=5, column=0, columnspan=5, padx=10, pady=5)

        # ---- Total y botón guardar ----
        self.__label_total = tk.Label(self, text="Total: $0.00", font=("Arial", 11, "bold"))
        self.__label_total.grid(row=6, column=0, columnspan=3, pady=5)

        frame_btn = tk.Frame(self)
        frame_btn.grid(row=7, column=0, columnspan=5, pady=8)
        tk.Button(frame_btn, text="Guardar Pedido", bg="#4CAF50", fg="white",
                  command=self.__guardar_pedido).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Limpiar",
                  command=self.__limpiar).pack(side="left", padx=5)

        # ---- Separador y tabla de pedidos guardados ----
        ttk.Separator(self, orient="horizontal").grid(row=8, column=0, columnspan=5, sticky="ew", pady=10)
        tk.Label(self, text="Pedidos Registrados", font=("Arial", 12, "bold")).grid(
            row=9, column=0, columnspan=5)

        columnas_ped = ("ID", "Cliente", "Fecha", "Total")
        self.__tabla_pedidos = ttk.Treeview(self, columns=columnas_ped, show="headings", height=6)
        for col in columnas_ped:
            self.__tabla_pedidos.heading(col, text=col)
            self.__tabla_pedidos.column(col, width=150)
        self.__tabla_pedidos.column("ID", width=50)
        self.__tabla_pedidos.grid(row=10, column=0, columnspan=5, padx=10, pady=5)

        tk.Button(self, text="🔄 Actualizar lista", command=self.__cargar_pedidos_guardados).grid(
            row=11, column=0, columnspan=5, pady=5)

    def __cargar_datos(self):
        """Carga los combos de clientes y productos desde la BD."""
        # Clientes
        clientes = self.__cliente_repo.obtener_todos()
        self.__clientes_map = {f"{c.get_id()} - {c.get_nombre()}": c.get_id() for c in clientes}
        self.__combo_cliente["values"] = list(self.__clientes_map.keys())

        # Productos
        productos = self.__producto_repo.obtener_todos()
        self.__productos_map = {
            f"{p.get_id()} - {p.get_nombre()} (${p.get_precio():.2f})": p
            for p in productos
        }
        self.__combo_producto["values"] = list(self.__productos_map.keys())

        self.__cargar_pedidos_guardados()

    def __agregar_producto(self):
        """Agrega un producto a la lista del pedido actual."""
        seleccion = self.__combo_producto.get()
        cantidad_str = self.__entry_cantidad.get().strip()

        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un producto.")
            return
        if not cantidad_str.isdigit() or int(cantidad_str) <= 0:
            messagebox.showwarning("Aviso", "Ingresa una cantidad válida (número entero > 0).")
            return

        producto = self.__productos_map[seleccion]
        cantidad = int(cantidad_str)

        if not producto.hay_stock(cantidad):
            messagebox.showwarning("Stock insuficiente",
                                   f"Solo hay {producto.get_stock()} unidades disponibles.")
            return

        subtotal = producto.get_precio() * cantidad
        self.__items_pedido.append((producto.get_id(), producto.get_nombre(),
                                    producto.get_precio(), cantidad))

        # Mostrar en la tabla
        self.__tabla_items.insert("", "end", values=(
            producto.get_nombre(),
            f"${producto.get_precio():.2f}",
            cantidad,
            f"${subtotal:.2f}"
        ))

        self.__actualizar_total()
        self.__entry_cantidad.delete(0, tk.END)

    def __actualizar_total(self):
        """Recalcula y muestra el total del pedido."""
        total = sum(precio * cant for _, _, precio, cant in self.__items_pedido)
        self.__label_total.config(text=f"Total: ${total:.2f}")

    def __guardar_pedido(self):
        """Valida y guarda el pedido completo."""
        seleccion_cliente = self.__combo_cliente.get()

        if not seleccion_cliente:
            messagebox.showwarning("Aviso", "Selecciona un cliente.")
            return
        if not self.__items_pedido:
            messagebox.showwarning("Aviso", "Agrega al menos un producto al pedido.")
            return

        cliente_id = self.__clientes_map[seleccion_cliente]
        items = [(pid, cant) for pid, _, _, cant in self.__items_pedido]

        try:
            pedido = self.__service.crear_pedido(cliente_id, items)
            messagebox.showinfo("Éxito",
                                f"Pedido #{pedido.get_id()} creado. Total: ${pedido.get_total():.2f}")
            self.__limpiar()
            self.__cargar_pedidos_guardados()
        except ValueError as e:
            messagebox.showerror("Error de validación", str(e))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def __cargar_pedidos_guardados(self):
        """Recarga la tabla de pedidos desde la BD."""
        for fila in self.__tabla_pedidos.get_children():
            self.__tabla_pedidos.delete(fila)

        pedidos = self.__service.obtener_todos()
        for p in pedidos:
            self.__tabla_pedidos.insert("", "end", values=(
                p.get_id(),
                p.get_cliente().get_nombre(),
                p.get_fecha().strftime("%Y-%m-%d %H:%M"),
                f"${p.get_total():.2f}"
            ))

    def __limpiar(self):
        """Limpia el formulario de nuevo pedido."""
        self.__items_pedido = []
        for fila in self.__tabla_items.get_children():
            self.__tabla_items.delete(fila)
        self.__combo_cliente.set("")
        self.__combo_producto.set("")
        self.__entry_cantidad.delete(0, tk.END)
        self.__label_total.config(text="Total: $0.00")
        # Recargar combos para actualizar stock
        self.__cargar_datos()
