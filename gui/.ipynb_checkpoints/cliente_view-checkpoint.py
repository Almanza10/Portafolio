# gui/cliente_view.py
# Vista para gestionar clientes usando Tkinter

import tkinter as tk
from tkinter import ttk, messagebox
from servicios.cliente_service import ClienteService


class ClienteView(tk.Frame):
    """
    Ventana/Frame para el CRUD de clientes.
    Muestra un formulario y una tabla con todos los clientes.
    """

    def __init__(self, master):
        super().__init__(master)
        self.__service = ClienteService()
        self.__id_seleccionado = None  # id del cliente seleccionado en la tabla

        self.__construir_ui()
        self.__cargar_clientes()

    def __construir_ui(self):
        """Construye todos los widgets de la interfaz."""

        # ---- Título ----
        tk.Label(self, text="Gestión de Clientes", font=("Arial", 14, "bold")).grid(
            row=0, column=0, columnspan=4, pady=10)

        # ---- Formulario ----
        tk.Label(self, text="Nombre:").grid(row=1, column=0, sticky="e", padx=5, pady=4)
        self.__entry_nombre = tk.Entry(self, width=30)
        self.__entry_nombre.grid(row=1, column=1, pady=4)

        tk.Label(self, text="Teléfono:").grid(row=2, column=0, sticky="e", padx=5, pady=4)
        self.__entry_telefono = tk.Entry(self, width=30)
        self.__entry_telefono.grid(row=2, column=1, pady=4)

        tk.Label(self, text="Dirección:").grid(row=3, column=0, sticky="e", padx=5, pady=4)
        self.__entry_direccion = tk.Entry(self, width=30)
        self.__entry_direccion.grid(row=3, column=1, pady=4)

        # ---- Botones ----
        frame_botones = tk.Frame(self)
        frame_botones.grid(row=4, column=0, columnspan=4, pady=8)

        tk.Button(frame_botones, text="Guardar", bg="#4CAF50", fg="white",
                  command=self.__guardar).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Actualizar", bg="#2196F3", fg="white",
                  command=self.__actualizar).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Eliminar", bg="#f44336", fg="white",
                  command=self.__eliminar).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar",
                  command=self.__limpiar).pack(side="left", padx=5)

        # ---- Tabla ----
        columnas = ("ID", "Nombre", "Teléfono", "Dirección")
        self.__tabla = ttk.Treeview(self, columns=columnas, show="headings", height=10)

        for col in columnas:
            self.__tabla.heading(col, text=col)
            self.__tabla.column(col, width=150)

        self.__tabla.column("ID", width=50)
        self.__tabla.grid(row=5, column=0, columnspan=4, padx=10, pady=5)

        # Evento al hacer clic en una fila
        self.__tabla.bind("<<TreeviewSelect>>", self.__seleccionar_fila)

        # Scrollbar
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.__tabla.yview)
        self.__tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=5, column=4, sticky="ns")

    def __guardar(self):
        """Valida el formulario y guarda un nuevo cliente."""
        nombre = self.__entry_nombre.get().strip()
        telefono = self.__entry_telefono.get().strip()
        direccion = self.__entry_direccion.get().strip()

        if not nombre:
            messagebox.showwarning("Validación", "El nombre es obligatorio.")
            return

        try:
            self.__service.registrar_cliente(nombre, telefono, direccion)
            messagebox.showinfo("Éxito", "Cliente guardado correctamente.")
            self.__limpiar()
            self.__cargar_clientes()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def __actualizar(self):
        """Actualiza el cliente seleccionado con los datos del formulario."""
        if self.__id_seleccionado is None:
            messagebox.showwarning("Aviso", "Selecciona un cliente de la tabla primero.")
            return

        nombre = self.__entry_nombre.get().strip()
        telefono = self.__entry_telefono.get().strip()
        direccion = self.__entry_direccion.get().strip()

        try:
            self.__service.actualizar_cliente(self.__id_seleccionado, nombre, telefono, direccion)
            messagebox.showinfo("Éxito", "Cliente actualizado.")
            self.__limpiar()
            self.__cargar_clientes()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def __eliminar(self):
        """Elimina el cliente seleccionado."""
        if self.__id_seleccionado is None:
            messagebox.showwarning("Aviso", "Selecciona un cliente de la tabla primero.")
            return

        confirmar = messagebox.askyesno("Confirmar", "¿Deseas eliminar este cliente?")
        if confirmar:
            try:
                self.__service.eliminar_cliente(self.__id_seleccionado)
                messagebox.showinfo("Éxito", "Cliente eliminado.")
                self.__limpiar()
                self.__cargar_clientes()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def __cargar_clientes(self):
        """Carga todos los clientes desde la BD y los muestra en la tabla."""
        # Limpiar tabla
        for fila in self.__tabla.get_children():
            self.__tabla.delete(fila)

        clientes = self.__service.obtener_todos()
        for c in clientes:
            self.__tabla.insert("", "end", values=(
                c.get_id(), c.get_nombre(), c.get_telefono(), c.get_direccion()
            ))

    def __seleccionar_fila(self, event):
        """Al hacer clic en una fila, carga los datos en el formulario."""
        seleccion = self.__tabla.selection()
        if not seleccion:
            return

        fila = self.__tabla.item(seleccion[0], "values")
        self.__id_seleccionado = int(fila[0])

        # Llenar el formulario con los datos de la fila seleccionada
        self.__entry_nombre.delete(0, tk.END)
        self.__entry_nombre.insert(0, fila[1])
        self.__entry_telefono.delete(0, tk.END)
        self.__entry_telefono.insert(0, fila[2])
        self.__entry_direccion.delete(0, tk.END)
        self.__entry_direccion.insert(0, fila[3])

    def __limpiar(self):
        """Limpia el formulario y deselecciona."""
        self.__id_seleccionado = None
        self.__entry_nombre.delete(0, tk.END)
        self.__entry_telefono.delete(0, tk.END)
        self.__entry_direccion.delete(0, tk.END)
