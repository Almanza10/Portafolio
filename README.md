# Sistema de Gestión de Pedidos y Facturación
### Proyecto - Programación Orientada a Objetos

---

## Descripción

Sistema de escritorio desarrollado en Python con interfaz gráfica Tkinter y base de datos MySQL. Permite gestionar clientes, crear pedidos con múltiples productos y generar facturas con IVA automáticamente.

---

## Estructura del Proyecto

```
proyecto_pedidos/
│
├── gui/                    # Interfaz gráfica (Tkinter)
│   ├── main_window.py      # Ventana principal con pestañas
│   ├── cliente_view.py     # CRUD de clientes
│   ├── pedido_view.py      # Crear y ver pedidos
│   └── factura_view.py     # Generar y ver facturas
│
├── dominio/                # Clases del negocio (POO)
│   ├── persona.py          # Clase base abstracta
│   ├── cliente.py          # Hereda de Persona
│   ├── producto.py
│   ├── pedido.py           # Composición con DetallePedido
│   ├── detalle_pedido.py   # Asociación con Producto
│   └── factura.py          # Asociación con Pedido
│
├── persistencia/           # Acceso a datos MySQL
│   ├── conexion.py         # Singleton de conexión
│   ├── cliente_repo.py
│   ├── producto_repo.py
│   ├── pedido_repo.py
│   └── factura_repo.py
│
├── servicios/              # Lógica de aplicación
│   ├── cliente_service.py
│   ├── pedido_service.py
│   └── factura_service.py
│
├── util/
│   └── validadores.py
│
├── tests/
│   └── test_dominio.py     # Pruebas unitarias
│
├── sql/
│   └── gestion_pedidos.sql # Script para crear la BD
│
└── main.py                 # Punto de entrada
```

---

## Conceptos de POO Aplicados

| Concepto | Dónde se aplica |
|---|---|
| **Herencia** | `Cliente` hereda de `Persona` |
| **Encapsulamiento** | Atributos privados `__` con getters/setters |
| **Composición** | `Pedido` contiene lista de `DetallePedido` |
| **Asociación** | `DetallePedido` → `Producto`, `Factura` → `Pedido` |
| **Abstracción** | Capa de servicios oculta la persistencia |

---

## Requisitos

- Python 3.8 o superior
- MySQL 8.0 o superior
- Librerías:

```
pip install mysql-connector-python
```

Tkinter viene incluido con Python. Si falta:
```
# Ubuntu/Debian
sudo apt install python3-tk
```

---

## Configuración

1. **Crear la base de datos** — ejecutar en MySQL:
   ```
   mysql -u root -p < sql/gestion_pedidos.sql
   ```

2. **Configurar la conexión** — editar `persistencia/conexion.py`:
   ```python
   HOST = "localhost"
   USUARIO = "root"
   CONTRASENA = "tu_contraseña"   # <- Cambia esto
   BASE_DATOS = "gestion_pedidos"
   ```

3. **Ejecutar la aplicación**:
   ```
   python main.py
   ```

---

## Ejecutar Pruebas

```
python tests/test_dominio.py
```

---

## Flujo de Uso

1. **Clientes** → Registrar los clientes del sistema
2. **Pedidos** → Seleccionar un cliente, agregar productos y guardar
3. **Facturas** → Seleccionar un pedido y generar su factura con IVA (19%)
