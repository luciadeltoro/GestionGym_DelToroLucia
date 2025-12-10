"""
Vista del menú principal de la aplicación
"""
import tkinter as tk
from models.base_datos import BaseDatos
from controllers.cliente_controller import ClienteController
from controllers.reserva_controller import ReservaController
from views.vista_clientes import VistaClientes
from views.vista_aparatos import VistaAparatos
from views.vista_reservas import VistaReservas
from views.vista_recibos import VistaRecibos
from views.componentes import ModernButton
from utils.config import COLORS, FONTS, APP_CONFIG


class MenuPrincipal:
    """Vista principal de la aplicación"""

    def __init__(self, root):
        self.root = root
        self.root.title(APP_CONFIG['titulo'])

        # Hacer la ventana responsive
        self.root.state('zoomed')
        try:
            self.root.attributes('-zoomed', True)
        except:
            pass

        self.colors = COLORS
        self.root.configure(bg=self.colors['bg_primary'])

        # Inicializar base de datos y controladores
        self.bd = BaseDatos()
        self.cliente_ctrl = ClienteController(self.bd)
        self.reserva_ctrl = ReservaController(self.bd)

        # Configurar estilos globales (Treeview)
        try:
            from tkinter import ttk
            style = ttk.Style()
            # Usar tema 'clam' si está disponible para mejor soporte de colores
            if 'clam' in style.theme_names():
                style.theme_use('clam')
            
            style.configure("Treeview",
                            background=self.colors['bg_secondary'],
                            foreground=self.colors['text_primary'],
                            fieldbackground=self.colors['bg_secondary'],
                            font=('Roboto', 10))
            style.configure("Treeview.Heading",
                            background=self.colors['accent'],
                            foreground=self.colors['text_primary'],
                            font=('Roboto', 11, 'bold'))
        except Exception as e:
            print(f"Error configurando estilos: {e}")

        self.crear_menu()
        self.mostrar_pantalla_principal()

    def crear_menu(self):
        """Crea el menú superior"""
        menubar = tk.Menu(self.root, bg=self.colors['bg_secondary'],
                          fg=self.colors['text_primary'])
        self.root.config(menu=menubar)

        # Menú Clientes
        menu_clientes = tk.Menu(menubar, tearoff=0, bg=self.colors['bg_secondary'],
                                fg=self.colors['text_primary'])
        menubar.add_cascade(label="Clientes", menu=menu_clientes)
        menu_clientes.add_command(label="Gestionar Clientes",
                                  command=self.mostrar_clientes)

        # Menú Aparatos
        menu_aparatos = tk.Menu(menubar, tearoff=0, bg=self.colors['bg_secondary'],
                                fg=self.colors['text_primary'])
        menubar.add_cascade(label="Aparatos", menu=menu_aparatos)
        menu_aparatos.add_command(label="Gestionar Aparatos",
                                  command=self.mostrar_aparatos)

        # Menú Reservas
        menu_reservas = tk.Menu(menubar, tearoff=0, bg=self.colors['bg_secondary'],
                                fg=self.colors['text_primary'])
        menubar.add_cascade(label="Reservas", menu=menu_reservas)
        menu_reservas.add_command(label="Nueva Reserva",
                                  command=self.mostrar_nueva_reserva)
        menu_reservas.add_command(label="Ver Ocupación",
                                  command=self.mostrar_ocupacion)

        # Menú Pagos
        menu_pagos = tk.Menu(menubar, tearoff=0, bg=self.colors['bg_secondary'],
                             fg=self.colors['text_primary'])
        menubar.add_cascade(label="Pagos", menu=menu_pagos)
        menu_pagos.add_command(label="Gestión de Pagos",
                               command=self.mostrar_pagos)
        menu_pagos.add_command(label="Ver Morosos",
                               command=self.mostrar_morosos)

    def limpiar_ventana(self):
        """Limpia la ventana completa"""
        for widget in self.root.winfo_children():
            if not isinstance(widget, tk.Menu):
                widget.destroy()

    def mostrar_pantalla_principal(self):
        """Muestra la pantalla principal con botones"""
        self.limpiar_ventana()

        # Frame principal
        main_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        main_frame.grid_rowconfigure(0, weight=0)
        main_frame.grid_rowconfigure(1, weight=0)
        main_frame.grid_rowconfigure(2, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)

        # Header
        header_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        header_frame.grid(row=0, column=0, sticky='ew', pady=(0, 20))

        title = tk.Label(header_frame, text=APP_CONFIG['titulo'].upper(),
                         font=FONTS['title'],
                         bg=self.colors['bg_primary'],
                         fg=self.colors['accent'])
        title.pack()

        subtitle = tk.Label(header_frame, text=APP_CONFIG['subtitulo'],
                            font=FONTS['subtitle'],
                            bg=self.colors['bg_primary'],
                            fg=self.colors['text_secondary'])
        subtitle.pack(pady=(5, 0))

        # Línea decorativa
        line = tk.Frame(header_frame, height=3, bg=self.colors['accent'])
        line.pack(fill=tk.X, pady=(15, 0), padx=200)

        # Grid de botones
        buttons_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        buttons_frame.grid(row=1, column=0, pady=30)

        buttons_data = [
            ("GESTIONAR CLIENTES", self.mostrar_clientes, 0, 0),
            ("GESTIONAR APARATOS", self.mostrar_aparatos, 0, 1),
            ("NUEVA RESERVA", self.mostrar_nueva_reserva, 1, 0),
            ("VER OCUPACIÓN", self.mostrar_ocupacion, 1, 1),
            ("GESTIÓN DE PAGOS", self.mostrar_pagos, 2, 0),
            ("VER MOROSOS", self.mostrar_morosos, 2, 1)
        ]

        for text, command, row, col in buttons_data:
            btn = ModernButton(buttons_frame, text=text, command=command,
                               width=350, height=80,
                               bg_color=self.colors['accent'],
                               hover_color=self.colors['accent_hover'])
            btn.grid(row=row, column=col, padx=20, pady=15)

        # Footer
        footer = tk.Label(main_frame,
                          text=f"© 2025 {APP_CONFIG['titulo']}",
                          font=('Roboto', 10),
                          bg=self.colors['bg_primary'],
                          fg=self.colors['text_secondary'])
        footer.grid(row=2, column=0, sticky='s', pady=(20, 0))

    def mostrar_clientes(self):
        """Muestra la vista de gestión de clientes"""
        vista = VistaClientes(self.root, self.bd, self.mostrar_pantalla_principal)

    def mostrar_aparatos(self):
        """Muestra la vista de gestión de aparatos"""
        vista = VistaAparatos(self.root, self.bd, self.mostrar_pantalla_principal)

    def mostrar_nueva_reserva(self):
        """Muestra la vista para crear nueva reserva"""
        vista = VistaReservas(self.root, self.bd, self.mostrar_pantalla_principal,
                              modo='nueva')

    def mostrar_ocupacion(self):
        """Muestra la vista de ocupación diaria"""
        vista = VistaReservas(self.root, self.bd, self.mostrar_pantalla_principal,
                              modo='ocupacion')

    def mostrar_pagos(self):
        """Muestra la vista de gestión de pagos"""
        vista = VistaRecibos(self.root, self.bd, self.mostrar_pantalla_principal,
                             modo='pagos')

    def mostrar_morosos(self):
        """Muestra la vista de clientes morosos"""
        vista = VistaRecibos(self.root, self.bd, self.mostrar_pantalla_principal,
                             modo='morosos')