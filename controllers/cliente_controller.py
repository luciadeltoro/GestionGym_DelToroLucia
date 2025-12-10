"""
Controlador Cliente: coordina el modelo y la vista
"""
from models.cliente import Cliente
from utils.validaciones import validar_dni, validar_email, validar_telefono


class ClienteController:
    """Controlador para gestionar la lógica de clientes"""

    def __init__(self, bd):
        self.modelo = Cliente(bd)

    def crear_cliente(self, nombre, apellidos, dni, email=None, telefono=None):
        """Crea un nuevo cliente con validaciones"""
        # Validaciones
        if not nombre or not apellidos or not dni:
            return False, "Nombre, apellidos y DNI son obligatorios"

        if not validar_dni(dni):
            return False, "DNI inválido"

        if email and not validar_email(email):
            return False, "Email inválido"

        if telefono and not validar_telefono(telefono):
            return False, "Teléfono inválido"

        # Crear cliente
        return self.modelo.crear(nombre.strip(), apellidos.strip(),
                                 dni.strip().upper(), email, telefono)

    def obtener_todos_clientes(self):
        """Obtiene todos los clientes activos"""
        return self.modelo.obtener_todos()

    def obtener_cliente_por_id(self, id_cliente):
        """Obtiene un cliente específico"""
        return self.modelo.obtener_por_id(id_cliente)

    def actualizar_cliente(self, id_cliente, nombre, apellidos, dni, email, telefono):
        """Actualiza un cliente con validaciones"""
        if not nombre or not apellidos or not dni:
            return False, "Nombre, apellidos y DNI son obligatorios"

        if not validar_dni(dni):
            return False, "DNI inválido"

        if email and not validar_email(email):
            return False, "Email inválido"

        if telefono and not validar_telefono(telefono):
            return False, "Teléfono inválido"

        return self.modelo.actualizar(id_cliente, nombre.strip(),
                                      apellidos.strip(), dni.strip().upper(),
                                      email, telefono)

    def eliminar_cliente(self, id_cliente):
        """Elimina (desactiva) un cliente"""
        return self.modelo.desactivar(id_cliente)

    def buscar_por_dni(self, dni):
        """Busca un cliente por DNI"""
        if not validar_dni(dni):
            return None
        return self.modelo.buscar_por_dni(dni.strip().upper())