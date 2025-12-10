"""
Vista de gestión de clientes
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.cliente_controller import ClienteController
from views.componentes import ModernButton, FormField, StyledFrame
from utils.config import COLORS, MENSAJES


class VistaClientes:
    """Vista para gestionar clientes"""

    def __init__(self, root, bd, volver_callback):
        self.root = root
        self.bd = bd
        self.volver_callback = volver_callback
        self.colors = COLORS

        # Controlador
        self.controller = ClienteController(bd)

        # Crear interfaz
        self.crear_interfaz()

    def crear_interfaz(self):
        """Crea la interfaz de gestión de clientes"""
        # Frame con título y botón volver
        styled_frame = StyledFrame(self.root, "GESTIÓN DE CLIENTES",
                                   self.volver_callback)
        content = styled_frame.get_content()

        # Dividir en dos columnas
        left_frame = tk.Frame(content, bg=self.colors['card_bg'])
        left_frame.grid(row=0, column=0, sticky='nsew', padx=(0, 10))

        right_frame = tk.Frame(content, bg=self.colors['card_bg'])
        right_frame.grid(row=0, column=1, sticky='nsew', padx=(10, 0))

        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=2)

        # Formulario (izquierda)
        self.crear_formulario(left_frame)

        # Lista de clientes (derecha)
        self.crear_lista_clientes(right_frame)

        # Cargar datos iniciales
        self.cargar_clientes()

    def crear_formulario(self, parent):
        """Crea el formulario de nuevo cliente"""
        form_title = tk.Label(parent, text="Nuevo Cliente",
                              font=('Roboto', 18, 'bold'),
                              bg=self.colors['card_bg'],
                              fg=self.colors['text_primary'])
        form_title.pack(pady=20)

        # Frame de campos
        fields_frame = tk.Frame(parent, bg=self.colors['card_bg'])
        fields_frame.pack(padx=30, fill=tk.BOTH, expand=True)

        # Crear campos usando la clase FormField
        self.nombre_field = FormField(fields_frame, "Nombre:")
        self.apellidos_field = FormField(fields_frame, "Apellidos:")
        self.dni_field = FormField(fields_frame, "DNI:")
        self.email_field = FormField(fields_frame, "Email:")
        self.telefono_field = FormField(fields_frame, "Teléfono:")

        # Botones
        btn_frame = tk.Frame(parent, bg=self.colors['card_bg'])
        btn_frame.pack(pady=30)

        btn_add = ModernButton(btn_frame, text="✓ AGREGAR",
                               command=self.agregar_cliente,
                               width=200, height=45,
                               bg_color=self.colors['success'])
        btn_add.pack(pady=5)

        btn_clear = ModernButton(btn_frame, text="✗ LIMPIAR",
                                 command=self.limpiar_formulario,
                                 width=200, height=45,
                                 bg_color=self.colors['bg_secondary'])
        btn_clear.pack(pady=5)

    def crear_lista_clientes(self, parent):
        """Crea la lista de clientes con Treeview"""
        list_title = tk.Label(parent, text="Clientes Registrados",
                              font=('Roboto', 18, 'bold'),
                              bg=self.colors['card_bg'],
                              fg=self.colors['text_primary'])
        list_title.pack(pady=20)

        # Frame para el Treeview
        tree_frame = tk.Frame(parent, bg=self.colors['card_bg'])
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        # Estilizar Treeview
        style = ttk.Style()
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

        # Crear Treeview
        columns = ('ID', 'Nombre', 'Apellidos', 'DNI', 'Email', 'Teléfono')
        self.tree = ttk.Treeview(tree_frame, columns=columns,
                                 show='headings', height=20)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL,
                                  command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)

    def agregar_cliente(self):
        """Agrega un nuevo cliente usando el controlador"""
        nombre = self.nombre_field.get().strip()
        apellidos = self.apellidos_field.get().strip()
        dni = self.dni_field.get().strip()
        email = self.email_field.get().strip() or None
        telefono = self.telefono_field.get().strip() or None

        # Usar el controlador para crear el cliente
        exito, mensaje = self.controller.crear_cliente(
            nombre, apellidos, dni, email, telefono
        )

        if exito:
            messagebox.showinfo("✓ Éxito", MENSAJES['exito_cliente'])
            self.limpiar_formulario()
            self.cargar_clientes()
        else:
            messagebox.showerror("Error", mensaje)

    def limpiar_formulario(self):
        """Limpia todos los campos del formulario"""
        self.nombre_field.clear()
        self.apellidos_field.clear()
        self.dni_field.clear()
        self.email_field.clear()
        self.telefono_field.clear()

    def cargar_clientes(self):
        """Carga los clientes en el Treeview"""
        # Limpiar Treeview
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Obtener clientes del controlador
        clientes = self.controller.obtener_todos_clientes()

        # Insertar en el Treeview
        for cliente in clientes:
            self.tree.insert('', tk.END, values=cliente)