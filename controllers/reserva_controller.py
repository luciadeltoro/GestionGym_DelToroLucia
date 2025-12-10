"""
Controlador Reserva: coordina el modelo y la vista de reservas
"""
from models.reserva import Reserva
from datetime import datetime


class ReservaController:
    """Controlador para gestionar la lógica de reservas"""

    def __init__(self, bd):
        self.modelo = Reserva(bd)

    def crear_reserva(self, id_cliente, id_aparato, fecha_str, hora_inicio):
        """
        Crea una reserva verificando disponibilidad
        fecha_str: string YYYY-MM-DD
        hora_inicio: string HH:MM
        """
        if not id_cliente or not id_aparato or not fecha_str or not hora_inicio:
            return False, "Todos los campos son obligatorios"

        # Calcular día de la semana
        try:
            fecha_obj = datetime.strptime(fecha_str, '%Y-%m-%d')
            dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
            dia_semana = dias[fecha_obj.weekday()]

            # Validar que no sea una fecha pasada
            ahora = datetime.now()
            hora_inicio_dt = datetime.strptime(hora_inicio, '%H:%M')
            fecha_hora_reserva = fecha_obj.replace(hour=hora_inicio_dt.hour, minute=hora_inicio_dt.minute)

            if fecha_hora_reserva < ahora:
                return False, "No se pueden hacer reservas en el pasado"

        except ValueError:
            return False, "Formato de fecha inválido (YYYY-MM-DD)"

        # Verificar disponibilidad del aparato
        if not self.modelo.verificar_disponibilidad(id_aparato, fecha_str, hora_inicio):
            return False, "El aparato no está disponible en esa fecha y hora"

        # Verificar que el cliente no tenga otra reserva simultánea
        if not self.modelo.verificar_cliente_reserva(id_cliente, fecha_str, hora_inicio):
            return False, "El cliente ya tiene una reserva a esa hora"

        # Calcular hora fin (30 minutos de duración)
        try:
            h_inicio = datetime.strptime(hora_inicio, '%H:%M')
            # Sumar 30 minutos
            from datetime import timedelta
            h_fin = h_inicio + timedelta(minutes=30)
            hora_fin = h_fin.strftime('%H:%M')
        except Exception as e:
            return False, f"Error en cálculo de horas: {e}"

        return self.modelo.crear(id_cliente, id_aparato, dia_semana, fecha_str, hora_inicio, hora_fin)

    def obtener_ocupacion(self, dia_filtro=None, fecha_filtro=None):
        """Obtiene la ocupación filtrada"""
        return self.modelo.obtener_ocupacion(dia_filtro, fecha_filtro)

    def cancelar_reserva(self, id_reserva):
        """Cancela una reserva"""
        return self.modelo.cancelar(id_reserva)
