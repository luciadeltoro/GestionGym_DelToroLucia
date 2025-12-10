"""
Vista de gestión de recibos y pagos
"""
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.recibo_controller import ReciboController
from views.componentes import ModernButton, StyledFrame
from utils.config import COLORS


class VistaRecibos:
    """Vista para gestionar recibos"""

    def __init__(self, root, bd, volver_callback, modo='pagos'):
        self.root = root
        self.bd = bd
        self.volver_callback = volver_callback
        self.modo = modo
        self.colors = COLORS
        self.controller = ReciboController(bd)
        self.crear_interfaz()

    def crear_interfaz(self):
        title = "GESTIÓN DE PAGOS" if self.modo == 'pagos' else "LISTADO DE MOROSOS"
        styled_frame = StyledFrame(self.root, title, self.volver_callback)
        content = styled_frame.get_content()

        if self.modo == 'pagos':
            self.crear_interfaz_pagos(content)
        else:
            self.crear_interfaz_morosos(content)

    def crear_interfaz_pagos(self, parent):
        # Botones de acción superior
        action_frame = tk.Frame(parent, bg=self.colors['bg_primary'])
        action_frame.pack(fill=tk.X, padx=20, pady=10)

        ModernButton(action_frame, text="GENERAR RECIBOS MES ACTUAL",
                     command=self.generar_recibos,
                     bg_color=self.colors['accent'],
                     width=250).pack(side=tk.LEFT)

        ModernButton(action_frame, text="REGISTRAR PAGO SELECCIONADO",
                     command=self.pagar_seleccionado,
                     bg_color=self.colors['success'],
                     width=250).pack(side=tk.RIGHT)

        # Lista
        self.tree_pagos = self.crear_treeview(parent, 
                                              columns=('ID', 'Cliente', 'Mes', 'Año', 'Importe', 'Fecha Gen.', 'Pagado'))
        self.cargar_recibos()

    def crear_interfaz_morosos(self, parent):
        self.tree_morosos = self.crear_treeview(parent,
                                                columns=('Cliente', 'DNI', 'Email', 'Teléfono', 'Recibos Pend.', 'Deuda Total'))
        self.cargar_morosos()

    def crear_treeview(self, parent, columns):
        frame = tk.Frame(parent, bg=self.colors['bg_primary'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        tree = ttk.Treeview(frame, columns=columns, show='headings')
        for col in columns:
            tree.heading(col, text=col)
            # Ajustar anchos
            if col == 'ID':
                tree.column(col, width=50)
            elif col in ('Mes', 'Año', 'Pagado'):
                tree.column(col, width=80)
            else:
                tree.column(col, width=120)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        return tree

    def generar_recibos(self):
        msg = self.controller.generar_recibos_mensuales()
        messagebox.showinfo("Generación de Recibos", msg)
        self.cargar_recibos()

    def cargar_recibos(self):
        for item in self.tree_pagos.get_children():
            self.tree_pagos.delete(item)
        
        recibos = self.controller.obtener_todos_recibos()
        for r in recibos:
            # r tiene 8 campos (el último es pagado_bool)
            # Mostramos los primeros 7
            valores_display = r[:7]
            # Guardamos el boolean como tag o metadata si fuera necesario, 
            # pero aquí confiaremos en el texto 'Sí'/'No' para la lógica simple o usaremos el ID para re-verificar
            self.tree_pagos.insert('', tk.END, values=valores_display)

    def pagar_seleccionado(self):
        selected = self.tree_pagos.selection()
        if not selected:
            messagebox.showwarning("Atención", "Seleccione un recibo para pagar")
            return
        
        item = self.tree_pagos.item(selected[0])
        valores = item['values']
        id_recibo = valores[0]
        pagado_str = valores[6] # Columna 'Pagado'

        if pagado_str == 'Sí':
            messagebox.showinfo("Información", "Este recibo ya está pagado")
            return

        if messagebox.askyesno("Confirmar", f"¿Registrar pago del recibo {id_recibo}?"):
            exito, msg = self.controller.registrar_pago(id_recibo)
            if exito:
                messagebox.showinfo("Éxito", msg)
                self.cargar_recibos()
            else:
                messagebox.showerror("Error", msg)

    def cargar_morosos(self):
        for item in self.tree_morosos.get_children():
            self.tree_morosos.delete(item)
        
        morosos = self.controller.obtener_morosos()
        for m in morosos:
            self.tree_morosos.insert('', tk.END, values=m)
