"""
Modelo Reserva: lógica de negocio para reservas
"""


class Reserva:
    """Modelo para gestionar reservas"""

    def __init__(self, bd):
        self.bd = bd

    def crear(self, id_cliente, id_aparato, dia_semana, fecha, hora_inicio, hora_fin):
        """Crea una nueva reserva"""
        query = '''
            INSERT INTO reserva (id_cliente, id_aparato, dia_semana, fecha, hora_inicio, hora_fin)
            VALUES (?, ?, ?, ?, ?, ?)
        '''
        try:
            rowcount, reserva_id = self.bd.ejecutar_modificacion(
                query, (id_cliente, id_aparato, dia_semana, fecha, hora_inicio, hora_fin)
            )
            return True, reserva_id
        except Exception as e:
            return False, str(e)

    def obtener_todas(self, limite=None):
        """Obtiene todas las reservas"""
        query = '''
            SELECT r.id_reserva,
                   c.nombre || ' ' || c.apellidos,
                   a.nombre_tipo,
                   r.dia_semana, r.fecha,
                   r.hora_inicio || '-' || r.hora_fin,
                   r.estado
            FROM reserva r
            JOIN cliente c ON r.id_cliente = c.id_cliente
            JOIN aparato a ON r.id_aparato = a.id_aparato
            ORDER BY r.fecha DESC, r.hora_inicio DESC
        '''
        if limite:
            query += f' LIMIT {limite}'

        return self.bd.ejecutar_query(query)

    def obtener_por_cliente(self, id_cliente):
        """Obtiene todas las reservas de un cliente"""
        query = '''
            SELECT r.id_reserva, a.nombre_tipo, r.dia_semana, r.fecha,
                   r.hora_inicio, r.hora_fin, r.estado
            FROM reserva r
            JOIN aparato a ON r.id_aparato = a.id_aparato
            WHERE r.id_cliente = ?
            ORDER BY r.fecha DESC, r.hora_inicio DESC
        '''
        return self.bd.ejecutar_query(query, (id_cliente,))

    def obtener_ocupacion(self, dia=None, fecha=None):
        """Obtiene la ocupación de los aparatos según filtros"""
        query = '''
            SELECT a.nombre_tipo || ' (ID: ' || a.id_aparato || ')',
                   c.nombre || ' ' || c.apellidos,
                   r.dia_semana, r.fecha, r.hora_inicio, r.hora_fin
            FROM reserva r
            JOIN cliente c ON r.id_cliente = c.id_cliente
            JOIN aparato a ON r.id_aparato = a.id_aparato
            WHERE r.estado = 'confirmada'
        '''
        params = []

        if dia and dia != 'Todos':
            query += ' AND r.dia_semana = ?'
            params.append(dia)

        if fecha:
            query += ' AND r.fecha = ?'
            params.append(fecha)

        query += ' ORDER BY r.fecha, r.hora_inicio, a.nombre_tipo'

        return self.bd.ejecutar_query(query, params)

    def cancelar(self, id_reserva):
        """Cancela una reserva"""
        query = "UPDATE reserva SET estado = 'cancelada' WHERE id_reserva = ?"
        rowcount, _ = self.bd.ejecutar_modificacion(query, (id_reserva,))
        return rowcount > 0

    def verificar_disponibilidad(self, id_aparato, fecha, hora_inicio):
        """Verifica si hay disponibilidad para una reserva"""
        query = '''
            SELECT COUNT(*) FROM reserva
            WHERE id_aparato = ? AND fecha = ? AND hora_inicio = ? AND estado = 'confirmada'
        '''
        resultado = self.bd.ejecutar_query(query, (id_aparato, fecha, hora_inicio))
        return resultado[0][0] == 0

    def verificar_cliente_reserva(self, id_cliente, fecha, hora_inicio):
        """Verifica si el cliente ya tiene una reserva en esa fecha y hora"""
        query = '''
            SELECT COUNT(*) FROM reserva
            WHERE id_cliente = ? AND fecha = ? AND hora_inicio = ? AND estado = 'confirmada'
        '''
        resultado = self.bd.ejecutar_query(query, (id_cliente, fecha, hora_inicio))
        return resultado[0][0] == 0