"""
Vista de gestión de reservas
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.reserva_controller import ReservaController
from controllers.cliente_controller import ClienteController
from controllers.aparato_controller import AparatoController
from views.componentes import ModernButton, FormField, StyledFrame
from utils.config import COLORS, MENSAJES


class VistaReservas:
    """Vista para gestionar reservas"""

    def __init__(self, root, bd, volver_callback, modo='nueva'):
        self.root = root
        self.bd = bd
        self.volver_callback = volver_callback
        self.modo = modo
        self.colors = COLORS

        self.reserva_ctrl = ReservaController(bd)
        self.cliente_ctrl = ClienteController(bd)
        self.aparato_ctrl = AparatoController(bd)

        self.crear_interfaz()

    def crear_interfaz(self):
        title = "NUEVA RESERVA" if self.modo == 'nueva' else "OCUPACIÓN"
        styled_frame = StyledFrame(self.root, title, self.volver_callback)
        content = styled_frame.get_content()

        if self.modo == 'nueva':
            self.crear_form_reserva(content)
        else:
            self.crear_lista_ocupacion(content)

    def crear_form_reserva(self, parent):
        # Frame centrado
        center_frame = tk.Frame(parent, bg=self.colors['card_bg'])
        center_frame.place(relx=0.5, rely=0.5, anchor='center', relwidth=0.6)

        tk.Label(center_frame, text="Datos de la Reserva",
                 font=('Roboto', 18, 'bold'),
                 bg=self.colors['card_bg'],
                 fg=self.colors['text_primary']).pack(pady=20)

        # Selectores
        # Cliente
        tk.Label(center_frame, text="Cliente:", font=('Roboto', 12),
                 bg=self.colors['card_bg'], fg=self.colors['text_secondary']).pack(anchor='w', padx=40)
        
        self.combo_cliente = ttk.Combobox(center_frame, state="readonly", width=50)
        self.combo_cliente.pack(padx=40, pady=(5, 15), fill=tk.X)
        self.cargar_clientes()

        # Aparato
        tk.Label(center_frame, text="Aparato:", font=('Roboto', 12),
                 bg=self.colors['card_bg'], fg=self.colors['text_secondary']).pack(anchor='w', padx=40)
        
        self.combo_aparato = ttk.Combobox(center_frame, state="readonly", width=50)
        self.combo_aparato.pack(padx=40, pady=(5, 15), fill=tk.X)
        self.cargar_aparatos()

        # Fecha y Hora
        date_frame = tk.Frame(center_frame, bg=self.colors['card_bg'])
        date_frame.pack(padx=40, fill=tk.X)

        self.fecha_field = FormField(date_frame, "Fecha (YYYY-MM-DD):")
        
        # Hora
        tk.Label(date_frame, text="Hora Inicio (HH:MM):", font=('Roboto', 12),
                 bg=self.colors['card_bg'], fg=self.colors['text_secondary']).pack(anchor='w')
        
        # Combo horas con intervalos de 30 min
        horas = []
        for h in range(0, 24):
            horas.append(f"{h:02d}:00")
            horas.append(f"{h:02d}:30")
            
        self.combo_hora = ttk.Combobox(date_frame, values=horas, state="readonly")
        self.combo_hora.pack(pady=(5, 15), fill=tk.X)


        btn_save = ModernButton(center_frame, text="CONFIRMAR RESERVA",
                                command=self.guardar_reserva,
                                width=200, height=50,
                                bg_color=self.colors['success'])
        btn_save.pack(pady=30)

    def cargar_clientes(self):
        clientes = self.cliente_ctrl.obtener_todos_clientes()
        # Lista de strings "Nombre Apellido (ID)"
        self.clientes_map = {f"{c[1]} {c[2]} ({c[0]})": c[0] for c in clientes}
        self.combo_cliente['values'] = list(self.clientes_map.keys())

    def cargar_aparatos(self):
        aparatos = self.aparato_ctrl.obtener_todos_aparatos()
        # Lista de strings "Nombre (ID)"
        self.aparatos_map = {f"{a[1]} ({a[0]})": a[0] for a in aparatos}
        self.combo_aparato['values'] = list(self.aparatos_map.keys())

    def guardar_reserva(self):
        cliente_str = self.combo_cliente.get()
        aparato_str = self.combo_aparato.get()
        fecha = self.fecha_field.get().strip()
        hora = self.combo_hora.get()

        if not cliente_str or not aparato_str:
            messagebox.showerror("Error", "Seleccione cliente y aparato")
            return

        id_cliente = self.clientes_map[cliente_str]
        id_aparato = self.aparatos_map[aparato_str]

        exito, msg = self.reserva_ctrl.crear_reserva(id_cliente, id_aparato, fecha, hora)
        
        if exito:
            messagebox.showinfo("Éxito", "Reserva creada correctamente")
            self.volver_callback()
        else:
            messagebox.showerror("Error", msg)

    def crear_lista_ocupacion(self, parent):
        # Tabla de ocupación
        tree_frame = tk.Frame(parent, bg=self.colors['bg_primary'])
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        columns = ('Aparato', 'Cliente', 'Día', 'Fecha', 'Hora Inicio', 'Hora Fin')
        tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=20)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Cargar datos
        ocupacion = self.reserva_ctrl.obtener_ocupacion()
        for r in ocupacion:
            tree.insert('', tk.END, values=r)
