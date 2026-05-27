# tests/test_dominio.py
# Pruebas unitarias básicas de las clases del dominio
# Ejecutar con: python -m pytest tests/ o python tests/test_dominio.py

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from dominio.cliente import Cliente
from dominio.producto import Producto
from dominio.detalle_pedido import DetallePedido
from dominio.pedido import Pedido
from dominio.factura import Factura


# ===================== PRUEBAS CLIENTE =====================

def test_cliente_valido():
    c = Cliente("Juan Pérez", "3001234567", "Calle 10")
    assert c.validar() == True
    print("✅ test_cliente_valido: OK")

def test_cliente_sin_nombre():
    c = Cliente("", "3001234567", "Calle 10")
    assert c.validar() == False
    print("✅ test_cliente_sin_nombre: OK")

def test_cliente_getter_setter():
    c = Cliente("Ana", "300", "Cra 5")
    c.set_nombre("María")
    assert c.get_nombre() == "María"
    print("✅ test_cliente_getter_setter: OK")


# ===================== PRUEBAS PRODUCTO =====================

def test_producto_hay_stock():
    p = Producto("Cuaderno", 4500, 10)
    assert p.hay_stock(5) == True
    assert p.hay_stock(15) == False
    print("✅ test_producto_hay_stock: OK")

def test_producto_actualizar_stock():
    p = Producto("Lapicero", 1200, 20)
    p.actualizar_stock(5)
    assert p.get_stock() == 15
    print("✅ test_producto_actualizar_stock: OK")


# ===================== PRUEBAS DETALLE PEDIDO =====================

def test_detalle_calcular_subtotal():
    p = Producto("Calculadora", 35000, 5)
    d = DetallePedido(producto=p, cantidad=3)
    subtotal = d.calcular_subtotal()
    assert subtotal == 105000.0
    print("✅ test_detalle_calcular_subtotal: OK")


# ===================== PRUEBAS PEDIDO =====================

def test_pedido_calcular_total():
    cliente = Cliente("Carlos", "310", "Av 68")
    pedido = Pedido(cliente)

    p1 = Producto("Cuaderno", 4500, 10, id=1)
    p2 = Producto("Lapicero", 1200, 20, id=2)

    pedido.agregar_producto(p1, 2)   # 9000
    pedido.agregar_producto(p2, 3)   # 3600

    total = pedido.calcular_total()
    assert total == 12600.0
    print("✅ test_pedido_calcular_total: OK")

def test_pedido_validar_sin_cliente():
    pedido = Pedido(None)
    assert pedido.validar() == False
    print("✅ test_pedido_validar_sin_cliente: OK")

def test_pedido_validar_sin_productos():
    cliente = Cliente("Luis", "300", "Cll 1")
    pedido = Pedido(cliente)
    assert pedido.validar() == False
    print("✅ test_pedido_validar_sin_productos: OK")


# ===================== PRUEBAS FACTURA =====================

def test_factura_calcular_impuestos():
    cliente = Cliente("María", "310", "Cra 7")
    pedido = Pedido(cliente)
    p = Producto("Carpeta", 3500, 5, id=1)
    pedido.agregar_producto(p, 4)       # total = 14000
    pedido.calcular_total()

    factura = Factura(pedido)
    iva = factura.calcular_impuestos()
    assert round(iva, 2) == round(14000 * 0.19, 2)   # 2660.0
    print("✅ test_factura_calcular_impuestos: OK")

def test_factura_generar():
    cliente = Cliente("Pedro", "320", "Cll 50")
    pedido = Pedido(cliente)
    p = Producto("Resaltador", 2800, 10, id=1)
    pedido.agregar_producto(p, 2)       # subtotal = 5600
    pedido.calcular_total()

    factura = Factura(pedido)
    factura.generar_factura()           # total = 5600 + 5600*0.19 = 6664
    assert round(factura.get_total(), 2) == round(5600 * 1.19, 2)
    print("✅ test_factura_generar: OK")


# ===================== EJECUTAR TODOS =====================

if __name__ == "__main__":
    print("\n" + "="*45)
    print("  EJECUTANDO PRUEBAS DEL DOMINIO")
    print("="*45 + "\n")

    test_cliente_valido()
    test_cliente_sin_nombre()
    test_cliente_getter_setter()
    test_producto_hay_stock()
    test_producto_actualizar_stock()
    test_detalle_calcular_subtotal()
    test_pedido_calcular_total()
    test_pedido_validar_sin_cliente()
    test_pedido_validar_sin_productos()
    test_factura_calcular_impuestos()
    test_factura_generar()

    print("\n" + "="*45)
    print("  ✅ TODAS LAS PRUEBAS PASARON")
    print("="*45)
