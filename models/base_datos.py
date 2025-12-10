"""
Capa de persistencia: manejo de la base de datos SQLite
"""
import sqlite3
import os


class BaseDatos:
    """Clase para manejar la conexión y operaciones con la base de datos"""

    def __init__(self, db_name="gimnasio.db"):
        self.db_name = db_name
        self.inicializar_bd()
        self.crear_carpeta_imagenes()

    def crear_carpeta_imagenes(self):
        """Crea la carpeta para almacenar imágenes de aparatos"""
        if not os.path.exists('imagenes_aparatos'):
            os.makedirs('imagenes_aparatos')

    def get_conexion(self):
        """Obtiene una conexión a la base de datos"""
        return sqlite3.connect(self.db_name)

    def inicializar_bd(self):
        """Inicializa todas las tablas de la base de datos"""
        conn = self.get_conexion()
        cursor = conn.cursor()

        # Tabla CLIENTE
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cliente (
                id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellidos TEXT NOT NULL,
                dni TEXT UNIQUE NOT NULL,
                email TEXT,
                telefono TEXT,
                fecha_alta DATE DEFAULT CURRENT_DATE,
                activo BOOLEAN DEFAULT 1
            )
        ''')

        # Tabla APARATO
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS aparato (
                id_aparato INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre_tipo TEXT NOT NULL,
                numero_serie TEXT UNIQUE,
                descripcion TEXT,
                imagen_path TEXT,
                activo BOOLEAN DEFAULT 1
            )
        ''')

        # Tabla RESERVA
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reserva (
                id_reserva INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER NOT NULL,
                id_aparato INTEGER NOT NULL,
                dia_semana TEXT NOT NULL,
                fecha DATE NOT NULL,
                hora_inicio TIME NOT NULL,
                hora_fin TIME NOT NULL,
                estado TEXT DEFAULT 'confirmada',
                FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente),
                FOREIGN KEY (id_aparato) REFERENCES aparato(id_aparato)
            )
        ''')

        # Tabla RECIBO
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS recibo (
                id_recibo INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER NOT NULL,
                mes INTEGER NOT NULL,
                anio INTEGER NOT NULL,
                importe REAL NOT NULL,
                fecha_generacion DATE DEFAULT CURRENT_DATE,
                fecha_pago DATE,
                pagado BOOLEAN DEFAULT 0,
                FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente),
                UNIQUE(id_cliente, mes, anio)
            )
        ''')

        conn.commit()
        conn.close()

    def ejecutar_query(self, query, params=()):
        """Ejecuta una query de consulta y retorna los resultados"""
        conn = self.get_conexion()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            resultados = cursor.fetchall()
            return resultados
        finally:
            conn.close()

    def ejecutar_modificacion(self, query, params=()):
        """Ejecuta una query de modificación (INSERT, UPDATE, DELETE)"""
        conn = self.get_conexion()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            rowcount = cursor.rowcount
            lastrowid = cursor.lastrowid
            return rowcount, lastrowid
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()