import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

class AppCreadorCarpetas:
    def __init__(self, root):
        self.root = root
        self.root.title("Creador de Carpetas")
        self.root.resizable(False, False)
        
        # Variable para la carpeta destino
        self.carpeta_destino = tk.StringVar()
        
        # Variables de entrada
        self.nombre_base = tk.StringVar()
        self.cantidad = tk.StringVar()
        self.subcarpeta_activada = tk.BooleanVar(value=False)
        self.nombre_subcarpeta = tk.StringVar()
        
        # Construir interfaz
        self.crear_widgets()
        
        
    def crear_widgets(self):
        # Marco principal con padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 1. Selección de carpeta destino
        ttk.Label(main_frame, text="Carpeta de destino:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.carpeta_destino, width=40).grid(row=1, column=0, padx=(0,5))
        ttk.Button(main_frame, text="Examinar...", command=self.seleccionar_carpeta).grid(row=1, column=1)
        
        # 2. Nombre base de las carpetas
        ttk.Label(main_frame, text="Nombre base de las carpetas:").grid(row=2, column=0, sticky=tk.W, pady=(10,5))
        ttk.Entry(main_frame, textvariable=self.nombre_base, width=40).grid(row=3, column=0, columnspan=2, sticky=tk.W)
        
        # 3. Cantidad de carpetas
        ttk.Label(main_frame, text="Cantidad de carpetas:").grid(row=4, column=0, sticky=tk.W, pady=(10,5))
        ttk.Entry(main_frame, textvariable=self.cantidad, width=10).grid(row=5, column=0, sticky=tk.W)
        
        # 4. Subcarpeta interna (opcional)
        ttk.Checkbutton(main_frame, text="Crear subcarpeta dentro de cada carpeta",
                        variable=self.subcarpeta_activada,
                        command=self.toggle_subcarpeta).grid(row=6, column=0, columnspan=2, sticky=tk.W, pady=(10,5))
        
        self.subcarpeta_frame = ttk.Frame(main_frame)
        self.subcarpeta_frame.grid(row=7, column=0, columnspan=2, sticky=tk.W, pady=(0,10))
        
        ttk.Label(self.subcarpeta_frame, text="Nombre de la subcarpeta:").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(self.subcarpeta_frame, textvariable=self.nombre_subcarpeta, width=30).grid(row=1, column=0, sticky=tk.W)
        
        # Inicialmente deshabilitado
        self.nombre_subcarpeta.set("")
        self.toggle_subcarpeta()
        
        # 5. Botón crear
        ttk.Button(main_frame, text="Crear Carpetas", command=self.crear_carpetas).grid(row=8, column=0, columnspan=2, pady=15)
        
    def toggle_subcarpeta(self):
        # Habilitar/deshabilitar el campo de subcarpeta según el checkbox
        if self.subcarpeta_activada.get():
            for child in self.subcarpeta_frame.winfo_children():
                child.config(state="normal")
        else:
            for child in self.subcarpeta_frame.winfo_children():
                child.config(state="disabled")
    
    def seleccionar_carpeta(self):
        carpeta = filedialog.askdirectory(title="Selecciona la carpeta donde se crearán las subcarpetas")
        if carpeta:
            self.carpeta_destino.set(carpeta)
    
    def crear_carpetas(self):
        # Validaciones
        destino = self.carpeta_destino.get().strip()
        if not destino:
            messagebox.showerror("Error", "Debes seleccionar una carpeta de destino.")
            return
        
        nombre_base = self.nombre_base.get().strip()
        if not nombre_base:
            messagebox.showerror("Error", "Debes ingresar un nombre base para las carpetas.")
            return
        
        try:
            cantidad = int(self.cantidad.get().strip())
            if cantidad <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número entero positivo.")
            return
        
        subcarpeta_nombre = None
        if self.subcarpeta_activada.get():
            subcarpeta_nombre = self.nombre_subcarpeta.get().strip()
            if not subcarpeta_nombre:
                messagebox.showerror("Error", "Debes ingresar un nombre para la subcarpeta interna.")
                return
        
        # Crear las carpetas
        try:
            for i in range(1, cantidad + 1):
                nombre_carpeta = f"{i} {nombre_base}"
                ruta_carpeta = Path(destino) / nombre_carpeta
                os.makedirs(ruta_carpeta, exist_ok=True)
                
                if subcarpeta_nombre:
                    ruta_sub = ruta_carpeta / subcarpeta_nombre
                    os.makedirs(ruta_sub, exist_ok=True)
            
            messagebox.showinfo("Éxito", f"Se crearon {cantidad} carpetas correctamente en:\n{destino}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron crear las carpetas:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppCreadorCarpetas(root)
    root.mainloop()