"""
Configuración de la aplicación
"""

# Configuración de la base de datos
DB_CONFIG = {
    'nombre': 'gimnasio.db',
    'carpeta_imagenes': 'imagenes_aparatos'
}

# Configuración de colores del tema
COLORS = {
    'bg_primary': '#1A1A2E',
    'bg_secondary': '#16213E',
    'accent': '#FF6B35',
    'accent_hover': '#FF8C42',
    'success': '#4CAF50',
    'text_primary': '#FFFFFF',
    'text_secondary': '#E0E0E0',
    'card_bg': '#0F3460'
}

# Configuración de fuentes
FONTS = {
    'title': ('Montserrat', 42, 'bold'),
    'subtitle': ('Roboto', 16),
    'heading': ('Montserrat', 28, 'bold'),
    'subheading': ('Roboto', 18, 'bold'),
    'body': ('Roboto', 11),
    'label': ('Roboto', 12),
    'button': ('Montserrat', 12, 'bold')
}

# Configuración de la aplicación
APP_CONFIG = {
    'titulo': 'gymforthemoment',
    'subtitulo': 'Tu gimnasio siempre disponible',
    'version': '1.0.0'
}

# Configuración de reservas
RESERVA_CONFIG = {
    'duracion_slot': 30,  # minutos
    'dias_semana': ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes'],
    'hora_apertura': '00:00',
    'hora_cierre': '24:00'
}

# Configuración de pagos
PAGO_CONFIG = {
    'importe_mensual': 50.00,
    'moneda': '€'
}

# Mensajes de la aplicación
MENSAJES = {
    'exito_cliente': '✓ Cliente agregado correctamente',
    'exito_aparato': '✓ Aparato agregado correctamente',
    'exito_reserva': '✓ Reserva creada correctamente',
    'exito_pago': '✓ Pago registrado correctamente',
    'error_campos': 'Por favor, complete todos los campos obligatorios',
    'error_dni_existe': 'El DNI ya existe en la base de datos',
    'error_reserva_ocupada': 'El aparato ya está reservado en ese horario',
    'error_recibo_existe': 'Ya existe un recibo para este mes',
}