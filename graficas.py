import math
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Graficador:
    def __init__(self, master_widget):
        self.fig = Figure(figsize=(7.5, 5.0), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.configurar_ejes("Simulador de Distribuciones", "Valores (x)", "Frecuencia / Densidad")

        self.canvas = FigureCanvasTkAgg(self.fig, master=master_widget)
        self.widget = self.canvas.get_tk_widget()

    def configurar_ejes(self, titulo, xlabel, ylabel):
        self.ax.set_title(titulo, fontsize=13, fontweight='bold', pad=10)
        self.ax.set_xlabel(xlabel, fontsize=11)
        self.ax.set_ylabel(ylabel, fontsize=11)
        self.ax.grid(True, linestyle='--', alpha=0.7)

    def limpiar(self):
        self.ax.clear()
        self.configurar_ejes("Simulador de Distribuciones", "Valores (x)", "Frecuencia / Densidad")
        self.canvas.draw()

    def _calcular_pdf_normal(self, x, mu, sigma):
        return (1.0 / (sigma * math.sqrt(2.0 * math.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)

    def _calcular_pmf_binomial(self, k_array, n, p):
        probs = []
        for val in k_array:
            v = int(val)
            if 0 <= v <= n:
                combinaciones = math.comb(n, v)
                prob = combinaciones * (p ** v) * ((1.0 - p) ** (n - v))
                probs.append(prob)
            else:
                probs.append(0.0)
        return np.array(probs)

    def graficar_distribucion(self, dist_name, params, datos_simulados):
        self.ax.clear()
        datos = np.array(datos_simulados)
        
        # Caso 1: Distribuciones discretas
        if "discreta" in dist_name:
            valores_unicos, conteos = np.unique(datos, return_counts=True)
            frecuencias_relativas = conteos / len(datos)
            
            self.ax.bar(valores_unicos, frecuencias_relativas, alpha=0.7, 
                        color='#1f77b4', edgecolor='black', label='Simulación', width=0.15)

            if dist_name == "Bernoulli(discreta)":
                x_teorico = np.array([0, 1])
                y_teorico = self._calcular_pmf_binomial(x_teorico, 1, params['p'])
                self.ax.set_xticks([0, 1])
                self.ax.set_xlim(-0.5, 1.5)
                
            elif dist_name == "Binomial(discreta)":
                n_ensayos = params['n_bin']
                x_teorico = np.arange(0, n_ensayos + 1)
                y_teorico = self._calcular_pmf_binomial(x_teorico, n_ensayos, params['p'])
                self.ax.set_xticks(x_teorico)
                self.ax.set_xlim(-0.8, n_ensayos + 0.8)
                
            elif dist_name == "Geométrica(discreta)":
                max_x = max(12, int(np.max(valores_unicos)) + 1)
                x_teorico = np.arange(1, max_x + 1)
                p = params['p']
                y_teorico = ((1.0 - p) ** (x_teorico - 1)) * p
                self.ax.set_xticks(x_teorico)
                self.ax.set_xlim(0.2, max_x + 0.8)

            markerline, stemlines, baseline = self.ax.stem(
                x_teorico, y_teorico, linefmt='r--', markerfmt='ro', label='Teórico'
            )
            
            # Ajuste de grosor en los marcadores
            try:
                matplotlib.pyplot.setp(markerline, markersize=7, zorder=3)
            except Exception:
                markerline.set_markersize(7)
            baseline.set_visible(False)

        # Caso 2: Distribuciones continuas
        else:
            self.ax.hist(datos, bins='auto', density=True, alpha=0.85, 
                         color='#1f77b4', edgecolor='none', label='Simulación')

            xmin_emp, xmax_emp = float(np.min(datos)), float(np.max(datos))
            
            if dist_name == "Uniforme(continua)":
                a, b = params['a'], params['b']
                pad = (b - a) * 0.15 if b > a else 1.0
                x_teorico = np.linspace(a - pad, b + pad, 500)
                y_teorico = np.where((x_teorico >= a) & (x_teorico <= b), 1.0 / (b - a), 0.0)
                self.ax.set_xlim(a - pad, b + pad)
                
            elif dist_name == "Normal(continua)":
                pad = params['sigma'] * 1.5
                x_teorico = np.linspace(xmin_emp - pad, xmax_emp + pad, 500)
                y_teorico = self._calcular_pdf_normal(x_teorico, params['mu'], params['sigma'])
                
            elif dist_name == "Exponencial(continua)":
                lam = params['lambda']
                x_teorico = np.linspace(0.0, xmax_emp * 1.1, 500)
                y_teorico = np.where(x_teorico >= 0, lam * np.exp(-lam * x_teorico), 0.0)
                self.ax.set_xlim(0.0, xmax_emp * 1.1)

            self.ax.plot(x_teorico, y_teorico, color='#ff7f0e', linewidth=2.5, label='Teórico', zorder=3)

        self.configurar_ejes(dist_name, "Valores (x)", "Frecuencia / Densidad")
        self.ax.legend(loc='upper right', frameon=True, facecolor='white', edgecolor='gray')
        self.fig.tight_layout()
        self.canvas.draw()