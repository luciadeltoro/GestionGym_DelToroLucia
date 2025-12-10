"""
Vista de gestión de aparatos
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.aparato_controller import AparatoController
from views.componentes import ModernButton, FormField, StyledFrame
from utils.config import COLORS, MENSAJES


class VistaAparatos:
    """Vista para gestionar aparatos"""

    def __init__(self, root, bd, volver_callback):
        self.root = root
        self.bd = bd
        self.volver_callback = volver_callback
        self.colors = COLORS

        # Controlador
        self.controller = AparatoController(bd)

        # Crear interfaz
        self.crear_interfaz()

    def crear_interfaz(self):
        """Crea la interfaz de gestión de aparatos"""
        styled_frame = StyledFrame(self.root, "GESTIÓN DE APARATOS",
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

        # Lista (derecha)
        self.crear_lista(right_frame)

        # Cargar datos iniciales
        self.cargar_datos()

    def crear_formulario(self, parent):
        """Crea el formulario de nuevo aparato"""
        form_title = tk.Label(parent, text="Nuevo Aparato",
                              font=('Roboto', 18, 'bold'),
                              bg=self.colors['card_bg'],
                              fg=self.colors['text_primary'])
        form_title.pack(pady=20)

        # Frame de campos
        fields_frame = tk.Frame(parent, bg=self.colors['card_bg'])
        fields_frame.pack(padx=30, fill=tk.BOTH, expand=True)

        self.nombre_field = FormField(fields_frame, "Nombre Tipo:")
        self.serie_field = FormField(fields_frame, "Número Serie (Opcional):")
        self.desc_field = FormField(fields_frame, "Descripción (Opcional):")

        # Botones
        btn_frame = tk.Frame(parent, bg=self.colors['card_bg'])
        btn_frame.pack(pady=30)

        btn_add = ModernButton(btn_frame, text="✓ AGREGAR",
                               command=self.agregar_aparato,
                               width=200, height=45,
                               bg_color=self.colors['success'])
        btn_add.pack(pady=5)

        btn_clear = ModernButton(btn_frame, text="✗ LIMPIAR",
                                 command=self.limpiar_formulario,
                                 width=200, height=45,
                                 bg_color=self.colors['bg_secondary'])
        btn_clear.pack(pady=5)

    def crear_lista(self, parent):
        """Crea la lista"""
        list_title = tk.Label(parent, text="Aparatos Registrados",
                              font=('Roboto', 18, 'bold'),
                              bg=self.colors['card_bg'],
                              fg=self.colors['text_primary'])
        list_title.pack(pady=20)

        tree_frame = tk.Frame(parent, bg=self.colors['card_bg'])
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        # Estilo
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

        # Columnas
        columns = ('ID', 'Tipo', 'Nº Serie', 'Descripción')
        self.tree = ttk.Treeview(tree_frame, columns=columns,
                                 show='headings', height=20)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL,
                                  command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)

    def agregar_aparato(self):
        """Agrega un nuevo aparato"""
        nombre = self.nombre_field.get().strip()
        serie = self.serie_field.get().strip()
        desc = self.desc_field.get().strip()

        exito, mensaje = self.controller.crear_aparato(nombre, serie, desc)

        if exito:
            messagebox.showinfo("✓ Éxito", "Aparato agregado correctamente")
            self.limpiar_formulario()
            self.cargar_datos()
        else:
            messagebox.showerror("Error", mensaje)

    def limpiar_formulario(self):
        self.nombre_field.clear()
        self.serie_field.clear()
        self.desc_field.clear()

    def cargar_datos(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Obtener datos (ignorando imagen_path en la vista por simplicidad)
        aparatos = self.controller.obtener_todos_aparatos()
        for a in aparatos:
            # a = (id, nombre, serie, desc, imagen_path)
            values = (a[0], a[1], a[2], a[3])
            self.tree.insert('', tk.END, values=values)
