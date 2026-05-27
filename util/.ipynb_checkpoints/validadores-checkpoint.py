# util/validadores.py
# Funciones de validación reutilizables

import re


def es_numero_entero(valor: str) -> bool:
    """Verifica si un string representa un número entero positivo."""
    try:
        n = int(valor)
        return n > 0
    except (ValueError, TypeError):
        return False


def es_numero_decimal(valor: str) -> bool:
    """Verifica si un string representa un número decimal positivo."""
    try:
        n = float(valor)
        return n > 0
    except (ValueError, TypeError):
        return False


def es_telefono_valido(telefono: str) -> bool:
    """
    Verifica si el teléfono tiene un formato válido.
    Acepta números de 7 a 15 dígitos (con o sin espacios/guiones).
    """
    if not telefono:
        return True  # Teléfono es opcional
    patron = re.compile(r'^[\d\s\-\+]{7,15}$')
    return bool(patron.match(telefono))


def es_texto_valido(texto: str, min_len: int = 1, max_len: int = 100) -> bool:
    """Verifica que un texto no esté vacío y no exceda el límite."""
    if not texto or texto.strip() == "":
        return False
    return min_len <= len(texto.strip()) <= max_len
