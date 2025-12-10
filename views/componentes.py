"""
Componentes reutilizables para las vistas
"""
import tkinter as tk
from utils.config import COLORS


class ModernButton(tk.Canvas):
    """Botón moderno con efectos hover"""

    def __init__(self, parent, text, command, width=200, height=50,
                 bg_color=None, hover_color=None, text_color="white"):
        if bg_color is None:
            bg_color = COLORS['accent']
        if hover_color is None:
            hover_color = COLORS['accent_hover']

        super().__init__(parent, width=width, height=height,
                         bg=parent['bg'], highlightthickness=0)

        self.command = command
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.text_color = text_color
        self.width = width
        self.height = height
        self.text = text

        self.draw_button()
        self.bind("<Button-1>", self.on_click)
        self.bind("<Enter>", self.on_hover)
        self.bind("<Leave>", self.on_leave)

    def draw_button(self, color=None):
        if color is None:
            color = self.bg_color

        self.delete("all")
        self.create_rounded_rectangle(5, 5, self.width - 5, self.height - 5,
                                      radius=15, fill=color, outline="")
        self.create_text(self.width // 2, self.height // 2, text=self.text,
                         fill=self.text_color, font=("Montserrat", 12, "bold"))

    def create_rounded_rectangle(self, x1, y1, x2, y2, radius=25, **kwargs):
        points = [x1 + radius, y1,
                  x1 + radius, y1,
                  x2 - radius, y1,
                  x2 - radius, y1,
                  x2, y1,
                  x2, y1 + radius,
                  x2, y1 + radius,
                  x2, y2 - radius,
                  x2, y2 - radius,
                  x2, y2,
                  x2 - radius, y2,
                  x2 - radius, y2,
                  x1 + radius, y2,
                  x1 + radius, y2,
                  x1, y2,
                  x1, y2 - radius,
                  x1, y2 - radius,
                  x1, y1 + radius,
                  x1, y1 + radius,
                  x1, y1]

        return self.create_polygon(points, **kwargs, smooth=True)

    def on_click(self, event):
        if self.command:
            self.command()

    def on_hover(self, event):
        self.draw_button(self.hover_color)

    def on_leave(self, event):
        self.draw_button(self.bg_color)


class FormField:
    """Campo de formulario estilizado"""

    def __init__(self, parent, label_text, entry_name=None):
        self.colors = COLORS

        field_frame = tk.Frame(parent, bg=self.colors['card_bg'])
        field_frame.pack(fill=tk.X, pady=10)

        label = tk.Label(field_frame, text=label_text,
                         font=('Roboto', 12),
                         bg=self.colors['card_bg'],
                         fg=self.colors['text_secondary'])
        label.pack(anchor=tk.W)

        self.entry = tk.Entry(field_frame,
                              font=('Roboto', 11),
                              bg=self.colors['bg_secondary'],
                              fg=self.colors['text_primary'],
                              insertbackground=self.colors['text_primary'],
                              relief=tk.FLAT,
                              bd=0)
        self.entry.pack(fill=tk.X, ipady=8, pady=(5, 0))

    def get(self):
        return self.entry.get()

    def set(self, value):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, value)

    def clear(self):
        self.entry.delete(0, tk.END)


class StyledFrame:
    """Frame estilizado con título y botón volver"""

    def __init__(self, root, title, volver_command):
        self.colors = COLORS

        # Limpiar ventana
        for widget in root.winfo_children():
            if not isinstance(widget, tk.Menu):
                widget.destroy()

        # Frame principal
        self.main_frame = tk.Frame(root, bg=self.colors['bg_primary'])
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        self.main_frame.grid_rowconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Header
        header = tk.Frame(self.main_frame, bg=self.colors['bg_primary'])
        header.grid(row=0, column=0, sticky='ew', pady=(0, 20))

        title_label = tk.Label(header, text=title,
                               font=('Montserrat', 28, 'bold'),
                               bg=self.colors['bg_primary'],
                               fg=self.colors['text_primary'])
        title_label.pack(side=tk.LEFT)

        btn_volver = ModernButton(header, text="← VOLVER",
                                  command=volver_command,
                                  width=150, height=40,
                                  bg_color=self.colors['bg_secondary'])
        btn_volver.pack(side=tk.RIGHT)

        # Content frame
        self.content = tk.Frame(self.main_frame, bg=self.colors['bg_primary'])
        self.content.grid(row=1, column=0, sticky='nsew')
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

    def get_content(self):
        return self.content