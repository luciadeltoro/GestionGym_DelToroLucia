"""
Modelo Recibo: lógica de negocio para recibos y pagos
"""
import sqlite3
from datetime import datetime


class Recibo:
    """Modelo para gestionar recibos y pagos"""

    def __init__(self, bd):
        self.bd = bd

    def crear(self, id_cliente, mes, anio, importe):
        """Crea un nuevo recibo"""
        query = '''
            INSERT INTO recibo (id_cliente, mes, anio, importe)
            VALUES (?, ?, ?, ?)
        '''
        try:
            rowcount, recibo_id = self.bd.ejecutar_modificacion(
                query, (id_cliente, mes, anio, importe)
            )
            return True, recibo_id
        except sqlite3.IntegrityError:
            return False, "Ya existe un recibo para este cliente en ese mes/año"
        except Exception as e:
            return False, str(e)

    def generar_mensuales(self, importe=50.00):
        """Genera recibos mensuales para todos los clientes activos"""
        hoy = datetime.now()
        mes = hoy.month
        anio = hoy.year

        # Obtener clientes activos
        query_clientes = 'SELECT id_cliente FROM cliente WHERE activo = 1'
        clientes = self.bd.ejecutar_query(query_clientes)

        generados = 0
        existentes = 0

        for (id_cliente,) in clientes:
            exito, _ = self.crear(id_cliente, mes, anio, importe)
            if exito:
                generados += 1
            else:
                existentes += 1

        return generados, existentes

    def obtener_todos(self):
        """Obtiene todos los recibos (pendientes y pagados)"""
        query = '''
            SELECT r.id_recibo,
                   c.nombre || ' ' || c.apellidos,
                   r.mes, r.anio, r.importe, r.fecha_generacion,
                   CASE WHEN r.pagado = 1 THEN 'Sí' ELSE 'No' END as pagado_str,
                   r.pagado
            FROM recibo r
            JOIN cliente c ON r.id_cliente = c.id_cliente
            ORDER BY r.anio DESC, r.mes DESC, r.pagado ASC
        '''
        return self.bd.ejecutar_query(query)

    def obtener_por_cliente(self, id_cliente):
        """Obtiene todos los recibos de un cliente"""
        query = '''
            SELECT id_recibo, mes, anio, importe, fecha_generacion, 
                   fecha_pago, pagado
            FROM recibo
            WHERE id_cliente = ?
            ORDER BY anio DESC, mes DESC
        '''
        return self.bd.ejecutar_query(query, (id_cliente,))

    def registrar_pago(self, id_recibo):
        """Registra el pago de un recibo"""
        fecha_pago = datetime.now().strftime('%Y-%m-%d')
        query = '''
            UPDATE recibo
            SET pagado = 1, fecha_pago = ?
            WHERE id_recibo = ? AND pagado = 0
        '''
        rowcount, _ = self.bd.ejecutar_modificacion(query, (fecha_pago, id_recibo))
        return rowcount > 0

    def obtener_morosos(self):
        """Obtiene el listado de clientes con recibos pendientes"""
        query = '''
            SELECT c.nombre || ' ' || c.apellidos,
                   c.dni, c.email, c.telefono,
                   COUNT(r.id_recibo),
                   SUM(r.importe)
            FROM cliente c
            JOIN recibo r ON c.id_cliente = r.id_cliente
            WHERE r.pagado = 0 AND c.activo = 1
            GROUP BY c.id_cliente
            ORDER BY SUM(r.importe) DESC
        '''
        return self.bd.ejecutar_query(query)

    def obtener_por_id(self, id_recibo):
        """Obtiene un recibo por su ID"""
        query = '''
            SELECT r.id_recibo, r.id_cliente, c.nombre || ' ' || c.apellidos,
                   r.mes, r.anio, r.importe, r.fecha_generacion,
                   r.fecha_pago, r.pagado
            FROM recibo r
            JOIN cliente c ON r.id_cliente = c.id_cliente
            WHERE r.id_recibo = ?
        '''
        resultado = self.bd.ejecutar_query(query, (id_recibo,))
        return resultado[0] if resultado else None