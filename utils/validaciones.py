"""
Utilidades de validación
"""
import re
from datetime import datetime


def validar_dni(dni):
    """Valida formato de DNI español (8 dígitos + letra)"""
    if not dni:
        return False

    dni = dni.strip().upper()
    patron = r'^\d{8}[A-Z]$'

    if not re.match(patron, dni):
        return False

    # Validar letra del DNI
    letras = 'TRWAGMYFPDXBNJZSQVHLCKE'
    numeros = int(dni[:-1])
    letra = dni[-1]

    return letras[numeros % 23] == letra


def validar_email(email):
    """Valida formato de email"""
    if not email:
        return True  # Email opcional

    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(patron, email.strip()) is not None


def validar_telefono(telefono):
    """Valida formato de teléfono (mínimo 9 dígitos)"""
    if not telefono:
        return True  # Teléfono opcional

    telefono_limpio = re.sub(r'[\s\-\(\)]', '', telefono)
    return telefono_limpio.isdigit() and len(telefono_limpio) >= 9