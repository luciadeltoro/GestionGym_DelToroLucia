"""
Controlador Recibo: coordina el modelo y la vista de recibos/pagos
"""
from models.recibo import Recibo


class ReciboController:
    """Controlador para gestionar la lógica de recibos y pagos"""

    def __init__(self, bd):
        self.modelo = Recibo(bd)

    def generar_recibos_mensuales(self):
        """Genera los recibos del mes actual para clientes activos"""
        generados, existentes = self.modelo.generar_mensuales()
        return f"Se han generado {generados} recibos nuevos. ({existentes} ya existían)"

    def obtener_todos_recibos(self):
        """Obtiene lista de todos los recibos"""
        return self.modelo.obtener_todos()

    def registrar_pago(self, id_recibo):
        """Registra el pago de un recibo"""
        if self.modelo.registrar_pago(id_recibo):
            return True, "Pago registrado correctamente"
        return False, "No se pudo registrar el pago"

    def obtener_morosos(self):
        """Obtiene lista de clientes con deuda"""
        return self.modelo.obtener_morosos()
