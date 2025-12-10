"""
Punto de entrada de la aplicación de gestión de gimnasio
"""
import tkinter as tk
from views.menu_principal import MenuPrincipal


def main():
    """Función principal que inicia la aplicación"""
    root = tk.Tk()
    app = MenuPrincipal(root)
    root.mainloop()


if __name__ == "__main__":
    main()