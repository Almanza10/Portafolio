# main.py
# Punto de entrada del sistema de gestión de pedidos y facturación
# Proyecto de Programación Orientada a Objetos

import sys
import os

# Agregar el directorio raíz al path para que los imports funcionen
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.main_window import MainWindow
from persistencia.conexion import Conexion


def main():
    """
    Función principal: verifica la conexión y lanza la aplicación.
    """
    print("=" * 40)
    print("  Sistema de Gestión de Pedidos")
    print("  Proyecto POO - Universidad")
    print("=" * 40)

    try:
        # Verificar conexión a la BD antes de abrir la GUI
        Conexion.obtener_conexion()
        print("Iniciando interfaz gráfica...")

        # Crear y lanzar la ventana principal
        ventana = MainWindow()
        ventana.iniciar()

    except Exception as e:
        print(f"\n❌ Error al iniciar la aplicación: {e}")
        print("Verifica que MySQL esté corriendo y que los datos en persistencia/conexion.py sean correctos.")
        sys.exit(1)

    finally:
        Conexion.cerrar_conexion()


if __name__ == "__main__":
    main()
