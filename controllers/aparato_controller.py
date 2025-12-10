"""
Controlador Aparato: coordina el modelo y la vista de aparatos
"""
from models.aparato import Aparato


class AparatoController:
    """Controlador para gestionar la lógica de aparatos"""

    def __init__(self, bd):
        self.modelo = Aparato(bd)

    def crear_aparato(self, nombre_tipo, numero_serie=None, descripcion=None):
        """Crea un nuevo aparato con validaciones"""
        if not nombre_tipo:
            return False, "El nombre del tipo de aparato es obligatorio"
        
        # El número de serie es opcional en el modelo (puede ser None), 
        # pero si se provee debe ser string.
        # En muchos gimnasios es útil tenerlo, pero no lo haremos obligatorio si el modelo no lo requiere strict.
        # Sin embargo, la vista podría requerirlo. Asumiremos opcionalidad segura.
        
        return self.modelo.crear(nombre_tipo.strip(), 
                                 numero_serie.strip() if numero_serie else None, 
                                 descripcion.strip() if descripcion else None)

    def obtener_todos_aparatos(self):
        """Obtiene todos los aparatos activos"""
        return self.modelo.obtener_todos()

    def obtener_aparato_por_id(self, id_aparato):
        """Obtiene un aparato por ID"""
        return self.modelo.obtener_por_id(id_aparato)

    def actualizar_aparato(self, id_aparato, nombre_tipo, numero_serie, descripcion):
        """Actualiza un aparato con validaciones"""
        if not nombre_tipo:
            return False, "El nombre del tipo de aparato es obligatorio"

        return self.modelo.actualizar(id_aparato, 
                                      nombre_tipo.strip(), 
                                      numero_serie.strip() if numero_serie else None, 
                                      descripcion.strip() if descripcion else None,
                                      None) # Imagen path not handling yet in this simple version

    def eliminar_aparato(self, id_aparato):
        """Desactiva un aparato"""
        return self.modelo.desactivar(id_aparato)
