import math
import numpy as np

def construir_modelo_y_simular(dist, params, N):
    if dist == "Bernoulli(discreta)":
        p = params['p']
        mu_teo = p
        var_teo = p * (1.0 - p)
        datos = np.random.binomial(1, p, size=N)
        nombre = f"Bernoulli(p={p})"

    elif dist == "Binomial(discreta)":
        n_bin = params['n_bin']
        p = params['p']
        mu_teo = n_bin * p
        var_teo = n_bin * p * (1.0 - p)
        datos = np.random.binomial(n_bin, p, size=N)
        nombre = f"Binomial(n={n_bin}, p={p})"

    elif dist == "Geométrica(discreta)":
        p = params['p']
        mu_teo = 1.0 / p
        var_teo = (1.0 - p) / (p ** 2)
        datos = np.random.geometric(p, size=N)
        nombre = f"Geométrica(p={p})"

    elif dist == "Uniforme(continua)":
        a = params['a']
        b = params['b']
        mu_teo = (a + b) / 2.0
        var_teo = ((b - a) ** 2) / 12.0
        datos = np.random.uniform(a, b, size=N)
        nombre = f"Uniforme(a={a}, b={b})"

    elif dist == "Normal(continua)":
        mu = params['mu']
        sigma = params['sigma']
        mu_teo = mu
        var_teo = sigma ** 2
        datos = np.random.normal(mu, sigma, size=N)
        nombre = f"Normal(μ={mu}, σ={sigma})"

    elif dist == "Exponencial(continua)":
        lam = params['lambda']
        mu_teo = 1.0 / lam
        var_teo = 1.0 / (lam ** 2)
        datos = np.random.exponential(scale=1.0 / lam, size=N)
        nombre = f"Exponencial(λ={lam})"
        
    else:
        raise ValueError("Distribución no encontrada.")

    return nombre, float(mu_teo), float(var_teo), datos

def correr_simulacion(dist, params, N):
    # Genera los datos y extrae la media y varianza teóricas
    nombre, mu_teo, var_teo, datos = construir_modelo_y_simular(dist, params, N)

    # Cálculos empíricos a partir de la muestra generada
    mu_emp = float(np.mean(datos))
    var_emp = float(np.var(datos, ddof=1)) if N > 1 else float(np.var(datos))
    
    std_teo = float(math.sqrt(var_teo))
    std_emp = float(math.sqrt(var_emp))

    resultados = {
        "nombre": nombre,
        "N": N,
        "mu_teo": mu_teo,
        "mu_emp": mu_emp,
        "var_teo": var_teo,
        "var_emp": var_emp,
        "std_teo": std_teo,
        "std_emp": std_emp
    }
    
    return resultados, datos