"""
Modelo Cliente: lógica de negocio para clientes
"""
import sqlite3


class Cliente:
    """Modelo para gestionar clientes"""

    def __init__(self, bd):
        self.bd = bd

    def crear(self, nombre, apellidos, dni, email=None, telefono=None):
        """Crea un nuevo cliente"""
        # Verificar duplicados
        if email and self._existe_campo('email', email):
             return False, "El email ya está registrado"
        if telefono and self._existe_campo('telefono', telefono):
             return False, "El teléfono ya está registrado"

        query = '''
            INSERT INTO cliente (nombre, apellidos, dni, email, telefono)
            VALUES (?, ?, ?, ?, ?)
        '''
        try:
            rowcount, cliente_id = self.bd.ejecutar_modificacion(
                query, (nombre, apellidos, dni, email, telefono)
            )
            return True, cliente_id
        except sqlite3.IntegrityError:
            return False, "El DNI ya existe en la base de datos"
        except Exception as e:
            return False, str(e)

    def _existe_campo(self, campo, valor, exclude_id=None):
        """Helper para verificar duplicados"""
        query = f"SELECT COUNT(*) FROM cliente WHERE {campo} = ? AND activo = 1"
        params = [valor]
        if exclude_id:
            query += " AND id_cliente != ?"
            params.append(exclude_id)
        
        res = self.bd.ejecutar_query(query, tuple(params))
        return res[0][0] > 0

    def obtener_todos(self, solo_activos=True):
        """Obtiene todos los clientes"""
        query = '''
            SELECT id_cliente, nombre, apellidos, dni, email, telefono
            FROM cliente
        '''
        if solo_activos:
            query += ' WHERE activo = 1'
        query += ' ORDER BY apellidos, nombre'

        return self.bd.ejecutar_query(query)

    def obtener_por_id(self, id_cliente):
        """Obtiene un cliente por su ID"""
        query = '''
            SELECT id_cliente, nombre, apellidos, dni, email, telefono, activo
            FROM cliente WHERE id_cliente = ?
        '''
        resultado = self.bd.ejecutar_query(query, (id_cliente,))
        return resultado[0] if resultado else None

    def actualizar(self, id_cliente, nombre, apellidos, dni, email, telefono):
        """Actualiza los datos de un cliente"""
        # Verificar duplicados
        if email and self._existe_campo('email', email, id_cliente):
             return False, "El email ya está registrado en otro cliente"
        if telefono and self._existe_campo('telefono', telefono, id_cliente):
             return False, "El teléfono ya está registrado en otro cliente"

        query = '''
            UPDATE cliente
            SET nombre = ?, apellidos = ?, dni = ?, email = ?, telefono = ?
            WHERE id_cliente = ?
        '''
        try:
            rowcount, _ = self.bd.ejecutar_modificacion(
                query, (nombre, apellidos, dni, email, telefono, id_cliente)
            )
            return rowcount > 0, "Cliente actualizado correctamente"
        except sqlite3.IntegrityError:
            return False, "El DNI ya existe en otro cliente"
        except Exception as e:
            return False, str(e)

    def desactivar(self, id_cliente):
        """Desactiva un cliente (borrado lógico)"""
        query = 'UPDATE cliente SET activo = 0 WHERE id_cliente = ?'
        rowcount, _ = self.bd.ejecutar_modificacion(query, (id_cliente,))
        return rowcount > 0

    def buscar_por_dni(self, dni):
        """Busca un cliente por DNI"""
        query = '''
            SELECT id_cliente, nombre, apellidos, dni, email, telefono
            FROM cliente WHERE dni = ? AND activo = 1
        '''
        resultado = self.bd.ejecutar_query(query, (dni,))
        return resultado[0] if resultado else None