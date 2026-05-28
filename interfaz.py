import tkinter as tk
from tkinter import ttk, messagebox
import matematicas
from graficas import Graficador

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de distribuciones de probabilidad")
        self.root.geometry("1150x780") 

        # Configuración del layout principal
        self.root.rowconfigure(0, weight=0)
        self.root.rowconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=1)

        # Panel superior para controles
        self.header = ttk.Frame(self.root, padding=10)
        self.header.grid(row=0, column=0, columnspan=2, sticky="ew")
        
        self.header.columnconfigure(0, weight=1)
        self.header.columnconfigure(1, weight=1)
        self.header.columnconfigure(2, weight=1)
        self.header.columnconfigure(3, weight=0)

        # Selección de distribución
        self.select_frame = ttk.LabelFrame(self.header, text="Distribución", padding=10)
        self.select_frame.grid(row=0, column=0, sticky="nsew", padx=5)
        self.select_frame.columnconfigure(0, weight=1)

        ttk.Label(self.select_frame, text="Elige un modelo:").grid(row=0, column=0, sticky="w")
        self.dist_var = tk.StringVar(value="Bernoulli(discreta)")
        self.dist_combo = ttk.Combobox(
            self.select_frame,
            textvariable=self.dist_var,
            state="readonly",
            values=[
                "Bernoulli(discreta)", 
                "Binomial(discreta)", 
                "Geométrica(discreta)", 
                "Uniforme(continua)", 
                "Normal(continua)", 
                "Exponencial(continua)"
            ]
        )
        self.dist_combo.grid(row=1, column=0, sticky="ew", pady=(5, 0))
        self.dist_combo.bind("<<ComboboxSelected>>", self.on_dist_change)

        # Entradas dinámicas de parámetros
        self.params_frame = ttk.LabelFrame(self.header, text="Parámetros", padding=10)
        self.params_frame.grid(row=0, column=1, sticky="nsew", padx=5)
        self.params_frame.columnconfigure(0, weight=1)

        self.param_entries = {}

        # Controles de muestreo
        self.nn_frame = ttk.LabelFrame(self.header, text="Muestreo", padding=10)
        self.nn_frame.grid(row=0, column=2, sticky="nsew", padx=5)
        self.nn_frame.columnconfigure(1, weight=1)

        ttk.Label(self.nn_frame, text="Tamaño de muestra (N):").grid(row=0, column=0, sticky="w", pady=5)
        self.n_entry = ttk.Entry(self.nn_frame)
        self.n_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=5)
        self.n_entry.insert(0, "1000")

        # Botones
        self.btn_frame = ttk.Frame(self.header, padding=5)
        self.btn_frame.grid(row=0, column=3, sticky="ns", padx=5)
        
        self.run_btn = ttk.Button(self.btn_frame, text="Simular", command=self.run_sim)
        self.run_btn.grid(row=0, column=0, sticky="ew", ipady=2)
        
        self.clear_btn = ttk.Button(self.btn_frame, text="Limpiar", command=self.clear_output)
        self.clear_btn.grid(row=1, column=0, sticky="ew", pady=(8, 0), ipady=2)

        # Panel izquierdo: Tabla y conclusiones
        self.left_panel = ttk.Frame(self.root, padding=10)
        self.left_panel.grid(row=1, column=0, sticky="nsew")
        self.left_panel.rowconfigure(0, weight=0)
        self.left_panel.rowconfigure(1, weight=1)
        self.left_panel.columnconfigure(0, weight=1)

        frame_tabla = ttk.LabelFrame(self.left_panel, text="Resultados Numéricos", padding=5)
        frame_tabla.grid(row=0, column=0, sticky="ew")
        frame_tabla.columnconfigure(0, weight=1)

        columnas = ("concepto", "teorico", "simulado", "diferencia")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=5)
        
        self.tabla.heading("concepto", text="Concepto")
        self.tabla.heading("teorico", text="Valor Teórico")
        self.tabla.heading("simulado", text="Valor Simulado")
        self.tabla.heading("diferencia", text="Diferencia")
        
        for col in columnas:
            self.tabla.column(col, anchor="center", width=110)
        self.tabla.grid(row=0, column=0, sticky="ew", padx=5, pady=5)

        frame_interp = ttk.LabelFrame(self.left_panel, text="Análisis", padding=5)
        frame_interp.grid(row=1, column=0, sticky="nsew", pady=(10, 0))
        frame_interp.rowconfigure(0, weight=1)
        frame_interp.columnconfigure(0, weight=1)

        self.summary = tk.Text(frame_interp, wrap="word", font=("Arial", 10))
        self.summary.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        # Panel derecho: Gráficas
        self.right_panel = ttk.Frame(self.root, padding=10)
        self.right_panel.grid(row=1, column=1, sticky="nsew")
        self.right_panel.rowconfigure(0, weight=1)
        self.right_panel.columnconfigure(0, weight=1)

        self.graficador = Graficador(self.right_panel)
        self.graficador.widget.grid(row=0, column=0, sticky="nsew")

        # Cargar valores iniciales
        self.build_param_inputs("Bernoulli(discreta)")
        self.clear_output()

    def on_dist_change(self, event=None):
        self.build_param_inputs(self.dist_var.get())

    def build_param_inputs(self, dist_name):
        for child in self.params_frame.winfo_children():
            child.destroy()
        self.param_entries.clear()

        self.params_frame.rowconfigure(0, weight=1)
        self.params_frame.rowconfigure(1, weight=1)

        # Crear los campos según la distribución
        if dist_name == "Bernoulli(discreta)":
            self.add_param("p", "0.5", col=0)
        elif dist_name == "Binomial(discreta)":
            self.add_param("n_bin", "10", col=0)
            self.add_param("p", "0.5", col=1)
        elif dist_name == "Geométrica(discreta)":
            self.add_param("p", "0.3", col=0)
        elif dist_name == "Uniforme(continua)":
            self.add_param("a", "0", col=0)
            self.add_param("b", "10", col=1)
        elif dist_name == "Normal(continua)":
            self.add_param("mu", "0", col=0)
            self.add_param("sigma", "1", col=1)
        elif dist_name == "Exponencial(continua)":
            self.add_param("lambda", "0.5", col=0)

    def add_param(self, name, default, col):
        self.params_frame.columnconfigure(col, weight=1)
        ttk.Label(self.params_frame, text=f"{name}:").grid(row=0, column=col, sticky="w", padx=2)
        e = ttk.Entry(self.params_frame)
        e.grid(row=1, column=col, sticky="ew", padx=2, pady=(2, 0))
        e.insert(0, default)
        self.param_entries[name] = e

    def clear_output(self):
        for row in self.tabla.get_children():
            self.tabla.delete(row)
        
        self.summary.delete("1.0", "end")
        self.summary.insert("1.0", "Configura los parámetros y presiona 'Simular' para ver los resultados y la gráfica comparativa.")
        
        if hasattr(self, 'graficador'):
            self.graficador.limpiar()

    def get_int(self, entry, field_name, minimo=None):
        try:
            val = int(entry.get().strip())
        except ValueError:
            raise ValueError(f"'{field_name}' debe ser un número entero.")
        if minimo is not None and val < minimo:
            raise ValueError(f"'{field_name}' debe ser >= {minimo}.")
        return val

    def get_float(self, entry, field_name, minimo=None, maximo=None):
        try:
            val = float(entry.get().strip())
        except ValueError:
            raise ValueError(f"'{field_name}' debe ser un número decimal.")
        if minimo is not None and val < minimo:
            raise ValueError(f"'{field_name}' debe ser >= {minimo}.")
        if maximo is not None and val > maximo:
            raise ValueError(f"'{field_name}' debe ser <= {maximo}.")
        return val

    def run_sim(self):
        try:
            dist = self.dist_var.get()
            params = {}
            
            # Validación de entradas según la distribución
            if dist == "Bernoulli(discreta)":
                params['p'] = self.get_float(self.param_entries["p"], "p", minimo=0.0, maximo=1.0)
            elif dist == "Binomial(discreta)":
                params['n_bin'] = self.get_int(self.param_entries["n_bin"], "n_bin", minimo=1)
                params['p'] = self.get_float(self.param_entries["p"], "p", minimo=0.0, maximo=1.0)
            elif dist == "Geométrica(discreta)":
                params['p'] = self.get_float(self.param_entries["p"], "p", minimo=1e-6, maximo=1.0)
            elif dist == "Uniforme(continua)":
                params['a'] = self.get_float(self.param_entries["a"], "a")
                params['b'] = self.get_float(self.param_entries["b"], "b")
                if params['b'] <= params['a']:
                    raise ValueError("El valor de 'b' debe ser estrictamente mayor que 'a'.")
            elif dist == "Normal(continua)":
                params['mu'] = self.get_float(self.param_entries["mu"], "mu")
                params['sigma'] = self.get_float(self.param_entries["sigma"], "sigma", minimo=1e-6)
            elif dist == "Exponencial(continua)":
                params['lambda'] = self.get_float(self.param_entries["lambda"], "lambda", minimo=1e-6)

            N = self.get_int(self.n_entry, "N (tamaño muestral)", minimo=1)

            # Cálculo y simulación
            res, datos_simulados = matematicas.correr_simulacion(dist, params, N)

            # Llenar la tabla
            for row in self.tabla.get_children():
                self.tabla.delete(row)
            
            filas = [
                ("Media (μ)", f"{res['mu_teo']:.4f}", f"{res['mu_emp']:.4f}", f"{(res['mu_emp'] - res['mu_teo']):.4f}"),
                ("Varianza (σ²)", f"{res['var_teo']:.4f}", f"{res['var_emp']:.4f}", f"{(res['var_emp'] - res['var_teo']):.4f}"),
                ("Desv. Estándar (σ)", f"{res['std_teo']:.4f}", f"{res['std_emp']:.4f}", f"{(res['std_emp'] - res['std_teo']):.4f}"),
                ("Tamaño de Muestra", str(res['N']), str(res['N']), "0")
            ]
            
            for fila in filas:
                self.tabla.insert("", tk.END, values=fila)

            # Generar el texto de análisis
            self.summary.delete("1.0", "end")
            texto = f"Distribución: {res['nombre']}\n"
            texto += "-" * 40 + "\n"
            
            if N < 200:
                texto += "Nota: Como estamos usando una muestra pequeña, es normal ver diferencias marcadas entre el valor simulado y el teórico. Esto ocurre por la variabilidad propia del muestreo aleatorio.\n"
            else:
                texto += "Nota: Al tener una muestra grande, podemos notar cómo los estadísticos simulados se acercan bastante a los teóricos. Esto comprueba empíricamente la Ley de los Grandes Números.\n"
            
            self.summary.insert("1.0", texto)
            
            # Dibujar en matplotlib
            self.graficador.graficar_distribucion(dist, params, datos_simulados)

        except Exception as e:
            messagebox.showerror("Error", str(e))