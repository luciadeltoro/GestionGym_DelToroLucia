"""
Modelo Aparato: lógica de negocio para aparatos
"""
import sqlite3


class Aparato:
    """Modelo para gestionar aparatos del gimnasio"""

    def __init__(self, bd):
        self.bd = bd

    def crear(self, nombre_tipo, numero_serie=None, descripcion=None, imagen_path=None):
        """Crea un nuevo aparato"""
        query = '''
            INSERT INTO aparato (nombre_tipo, numero_serie, descripcion, imagen_path)
            VALUES (?, ?, ?, ?)
        '''
        try:
            rowcount, aparato_id = self.bd.ejecutar_modificacion(
                query, (nombre_tipo, numero_serie, descripcion, imagen_path)
            )
            return True, aparato_id
        except sqlite3.IntegrityError:
            return False, "El número de serie ya existe"
        except Exception as e:
            return False, str(e)

    def obtener_todos(self, solo_activos=True):
        """Obtiene todos los aparatos"""
        query = '''
            SELECT id_aparato, nombre_tipo, numero_serie, descripcion, imagen_path
            FROM aparato
        '''
        if solo_activos:
            query += ' WHERE activo = 1'
        query += ' ORDER BY nombre_tipo'

        return self.bd.ejecutar_query(query)

    def obtener_por_id(self, id_aparato):
        """Obtiene un aparato por su ID"""
        query = '''
            SELECT id_aparato, nombre_tipo, numero_serie, descripcion, imagen_path, activo
            FROM aparato WHERE id_aparato = ?
        '''
        resultado = self.bd.ejecutar_query(query, (id_aparato,))
        return resultado[0] if resultado else None

    def actualizar(self, id_aparato, nombre_tipo, numero_serie, descripcion, imagen_path):
        """Actualiza los datos de un aparato"""
        query = '''
            UPDATE aparato
            SET nombre_tipo = ?, numero_serie = ?, descripcion = ?, imagen_path = ?
            WHERE id_aparato = ?
        '''
        try:
            rowcount, _ = self.bd.ejecutar_modificacion(
                query, (nombre_tipo, numero_serie, descripcion, imagen_path, id_aparato)
            )
            return rowcount > 0, "Aparato actualizado correctamente"
        except sqlite3.IntegrityError:
            return False, "El número de serie ya existe en otro aparato"
        except Exception as e:
            return False, str(e)

    def desactivar(self, id_aparato):
        """Desactiva un aparato (borrado lógico)"""
        query = 'UPDATE aparato SET activo = 0 WHERE id_aparato = ?'
        rowcount, _ = self.bd.ejecutar_modificacion(query, (id_aparato,))
        return rowcount > 0

    def verificar_disponibilidad(self, id_aparato, fecha, hora_inicio):
        """Verifica si un aparato está disponible en una fecha y hora"""
        query = '''
            SELECT COUNT(*) FROM reserva
            WHERE id_aparato = ? AND fecha = ? AND hora_inicio = ? AND estado = 'confirmada'
        '''
        resultado = self.bd.ejecutar_query(query, (id_aparato, fecha, hora_inicio))
        return resultado[0][0] == 0