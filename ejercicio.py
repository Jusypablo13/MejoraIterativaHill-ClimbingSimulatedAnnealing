import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import random
import math

# Configuración
def f(x):
    return -x**4 + 4*x**3 - 10*x**2 + 8*x

X_MIN, X_MAX = -2, 4
STEP = 0.1
ITERATIONS = 50
SA_INITIAL_TEMP = 100
SA_ALPHA = 0.95

# Semilla para reproducibilidad
random.seed(42)
np.random.seed(42)

# Punto de inicio aleatorio común para comparación
start_x = random.uniform(X_MIN, X_MAX)
# Ajustar al grid del paso para evitar flotantes extraños, opcional pero limpio
start_x = round(start_x / STEP) * STEP
# Asegurar que esté en rango
start_x = max(X_MIN, min(X_MAX, start_x))

print(f"Punto de inicio: {start_x:.4f}")
print(f"Valor inicial f(x): {f(start_x):.4f}")
print("-" * 50)

# --- Algoritmos ---

def get_neighbors(x, step, x_min, x_max):
    neighbors = []
    if x - step >= x_min:
        neighbors.append(x - step)
    if x + step <= x_max:
        neighbors.append(x + step)
    return neighbors

def iterative_improvement(start_x, iterations, step):
    history = []
    current_x = start_x
    
    for i in range(iterations):
        current_val = f(current_x)
        neighbors = get_neighbors(current_x, step, X_MIN, X_MAX)
        
        # Selecciona un vecino aleatorio
        if not neighbors:
            chosen_neighbor = current_x
        else:
            chosen_neighbor = random.choice(neighbors)
            
        neighbor_val = f(chosen_neighbor)
        
        decision = "Mantener"
        if neighbor_val > current_val:
            current_x = chosen_neighbor
            decision = "Mover"
            
        history.append({
            "Iteración": i + 1,
            "x actual": current_x,
            "f(x)": f(current_x),
            "Vecino": chosen_neighbor,
            "f(vecino)": neighbor_val,
            "Decisión": decision
        })
        
    return pd.DataFrame(history)

def hill_climbing(start_x, iterations, step):
    history = []
    current_x = start_x
    
    for i in range(iterations):
        current_val = f(current_x)
        neighbors = get_neighbors(current_x, step, X_MIN, X_MAX)
        
        best_neighbor = current_x
        best_val = current_val
        
        # Evalúa todos los vecinos
        neighbor_info = []
        for n in neighbors:
            val = f(n)
            neighbor_info.append(f"x={n:.2f},v={val:.2f}")
            if val > best_val:
                best_val = val
                best_neighbor = n
        
        decision = "Mantener (Óptimo local/meseta)"
        if best_val > current_val:
            current_x = best_neighbor
            decision = "Mover al mejor"
            
        history.append({
            "Iteración": i + 1,
            "x actual": current_x,
            "f(x)": f(current_x),
            "Vecinos": "; ".join(neighbor_info),
            "Mejor f(vecino)": best_val,
            "Decisión": decision
        })
        
    return pd.DataFrame(history)

def simulated_annealing(start_x, iterations, step, temp, alpha):
    history = []
    current_x = start_x
    current_temp = temp
    
    for i in range(iterations):
        current_val = f(current_x)
        neighbors = get_neighbors(current_x, step, X_MIN, X_MAX)
        
        if not neighbors:
            chosen_neighbor = current_x
        else:
            chosen_neighbor = random.choice(neighbors)
            
        neighbor_val = f(chosen_neighbor)
        
        delta_e = neighbor_val - current_val
        
        prob = 1.0
        if delta_e < 0:
            prob = math.exp(delta_e / current_temp)
            
        decision = "Rechazar"
        if delta_e > 0:
            current_x = chosen_neighbor
            decision = "Mejora (Aceptar)"
        elif random.random() < prob:
            current_x = chosen_neighbor
            decision = f"Empeora pero Aceptar (p={prob:.4f})"
        else:
            decision = f"Rechazar (p={prob:.4f})"
            
        history.append({
            "Iteración": i + 1,
            "x actual": current_x,
            "f(x)": f(current_x),
            "Vecino": chosen_neighbor,
            "f(vecino)": neighbor_val,
            "Decisión": decision,
            "Temp": current_temp
        })
        
        current_temp *= alpha
        
    return pd.DataFrame(history)

# --- Ejecución ---

print("\nEjecutando Mejora Iterativa...")
df_ii = iterative_improvement(start_x, ITERATIONS, STEP)
print(df_ii.head())

print("\nEjecutando Hill-Climbing...")
df_hc = hill_climbing(start_x, ITERATIONS, STEP)
print(df_hc.head())

print("\nEjecutando Simulated Annealing...")
df_sa = simulated_annealing(start_x, ITERATIONS, STEP, SA_INITIAL_TEMP, SA_ALPHA)
print(df_sa.head())

# --- Gráficas Estáticas (Sin Animación) ---

print("\nGenerando gráficas estáticas...")

# Configurar estilo
try:
    plt.style.use('seaborn-v0_8')
except:
    plt.style.use('ggplot')

# Crear una figura con 2 subplots:
# 1. La función y las trayectorias (Espacio de búsqueda)
# 2. El valor de la función vs Iteraciones (Convergencia/Progreso)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
fig.suptitle('Comparación de Algoritmos: Trayectoria y Convergencia', fontsize=16)

# Datos de la función para graficar
x_vals = np.linspace(X_MIN, X_MAX, 400)
y_vals = f(x_vals)
global_opt_idx = np.argmax(y_vals)
global_opt_x = x_vals[global_opt_idx]
global_opt_y = y_vals[global_opt_idx]

# --- Subplot 1: Curva de la función y Trayectorias ---
ax1.plot(x_vals, y_vals, label='f(x)', color='black', linewidth=2, alpha=0.4)
ax1.scatter([global_opt_x], [global_opt_y], color='gold', s=300, marker='*', label='Óptimo Global', zorder=10, edgecolors='black')

# Graficar trayectorias con transparencia y líneas para ver el movimiento
ax1.plot(df_ii['x actual'], df_ii['f(x)'], marker='o', markersize=6, label='Mejora Iterativa', alpha=0.6, linestyle='-', linewidth=1)
ax1.plot(df_hc['x actual'], df_hc['f(x)'], marker='s', markersize=6, label='Hill Climbing', alpha=0.6, linestyle='-', linewidth=1)
ax1.plot(df_sa['x actual'], df_sa['f(x)'], marker='^', markersize=6, label='Simulated Annealing', alpha=0.6, linestyle='-', linewidth=1)

# Marcar punto de inicio
ax1.scatter([start_x], [f(start_x)], color='red', s=150, label='Inicio', zorder=20, edgecolors='white')

ax1.set_title('Trayectorias en el Dominio')
ax1.set_xlabel('x')
ax1.set_ylabel('f(x)')
ax1.legend()
ax1.grid(True, alpha=0.3)

# --- Subplot 2: Convergencia (f(x) vs Iteraciones) ---
# Esta gráfica responde a "que se vea con cuantas interacciones aproximadamente"
ax2.plot(df_ii['Iteración'], df_ii['f(x)'], label='Mejora Iterativa', marker='o', markersize=4, linestyle='-')
ax2.plot(df_hc['Iteración'], df_hc['f(x)'], label='Hill Climbing', marker='s', markersize=4, linestyle='-')
ax2.plot(df_sa['Iteración'], df_sa['f(x)'], label='Simulated Annealing', marker='^', markersize=4, linestyle='-')

# Línea de referencia del óptimo
ax2.axhline(y=global_opt_y, color='gold', linestyle='--', label='Óptimo Global', linewidth=2)

ax2.set_title('Convergencia: Valor f(x) por Iteración')
ax2.set_xlabel('Número de Iteración')
ax2.set_ylabel('Valor f(x)')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Anotaciones para ver cuándo se estabilizan (aprox)
# Opcional: Marcar el máximo alcanzado por cada uno
max_ii = df_ii['f(x)'].max()
max_hc = df_hc['f(x)'].max()
max_sa = df_sa['f(x)'].max()

print(f"Máximos encontrados: MI={max_ii:.4f}, HC={max_hc:.4f}, SA={max_sa:.4f}")

plt.tight_layout()
plt.savefig('comparacion_algoritmos_estatica.png', dpi=300)
print("Gráfica guardada como 'comparacion_algoritmos_estatica.png'")

