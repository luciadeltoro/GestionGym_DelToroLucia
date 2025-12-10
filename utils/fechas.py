"""
Utilidades para manejo de fechas
"""
from datetime import datetime, timedelta


def calcular_hora_fin(hora_inicio, duracion_minutos):
    """Calcula la hora de fin sumando minutos a la hora de inicio"""
    hora_obj = datetime.strptime(hora_inicio, '%H:%M')
    hora_fin_obj = hora_obj + timedelta(minutes=duracion_minutos)
    return hora_fin_obj.strftime('%H:%M')


def obtener_dia_semana(fecha):
    """Obtiene el día de la semana en español a partir de una fecha"""
    fecha_obj = datetime.strptime(fecha, '%Y-%m-%d')
    dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
    return dias[fecha_obj.weekday()]


def obtener_fecha_actual():
    """Obtiene la fecha actual en formato YYYY-MM-DD"""
    return datetime.now().strftime('%Y-%m-%d')


def obtener_hora_actual():
    """Obtiene la hora actual en formato HH:MM"""
    return datetime.now().strftime('%H:%M')


def formatear_fecha(fecha, formato_entrada='%Y-%m-%d', formato_salida='%d/%m/%Y'):
    """Formatea una fecha de un formato a otro"""
    try:
        fecha_obj = datetime.strptime(fecha, formato_entrada)
        return fecha_obj.strftime(formato_salida)
    except (ValueError, TypeError):
        return fecha


def es_fecha_futura(fecha):
    """Verifica si una fecha es futura"""
    try:
        fecha_obj = datetime.strptime(fecha, '%Y-%m-%d')
        return fecha_obj.date() > datetime.now().date()
    except (ValueError, TypeError):
        return False


def obtener_mes_anio_actual():
    """Obtiene el mes y año actual"""
    hoy = datetime.now()
    return hoy.month, hoy.year


def nombre_mes(numero_mes):
    """Convierte número de mes a nombre"""
    meses = {
        1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril',
        5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto',
        9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'
    }
    return meses.get(numero_mes, str(numero_mes))