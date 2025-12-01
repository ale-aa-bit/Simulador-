# =====================================================
# Simulador Presa Parabólica con Interfaz Gráfica
# =====================================================

import numpy as np
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# -----------------------------------------------------
# Cálculos
# -----------------------------------------------------

def calcular_volumen(H, a, W):
    A = (4 / (3 * np.sqrt(a))) * (H ** 1.5)
    return A * W

def calcular_presion(H, rho, g, n=100):
    z = np.linspace(0, H, n)
    p = rho * g * z
    return z, p

# -----------------------------------------------------
# Simuladores 3D
# -----------------------------------------------------

def simulador_3D_volumen(H, a, W):
    y_vals = np.linspace(0, H, 120)
    x_vals = np.sqrt(y_vals / a)
    z_vals = np.linspace(0, W, 100)

    X, Z = np.meshgrid(x_vals, z_vals)
    Y = np.tile(y_vals, (len(z_vals), 1))

    fig = plt.figure(figsize=(9, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.plot_surface(X, Y, Z, color="cyan", alpha=0.6)
    ax.plot_surface(-X, Y, Z, color="cyan", alpha=0.6)

    ax.set_title("Simulador 3D – Volumen de Agua")
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    ax.set_zlabel("z [m]")

    plt.tight_layout()
    plt.show()


def simulador_3D_muro(H, a, W):
    y_vals = np.linspace(0, H, 150)
    x_vals = np.sqrt(y_vals / a)
    z_vals = np.linspace(-W/2, W/2, 120)

    Z, Y = np.meshgrid(z_vals, y_vals)
    X = np.sqrt(Y / a)

    fig = plt.figure(figsize=(9, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.plot_surface(X, Y, Z, cmap="gray", alpha=0.8)
    ax.plot_surface(-X, Y, Z, cmap="gray", alpha=0.8)

    ax.set_title("Muro Parabólico 3D")
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    ax.set_zlabel("z [m]")

    plt.tight_layout()
    plt.show()


def simulador_3D_presion(H, a, rho, g, W):
    y_vals = np.linspace(0, H, 150)
    x_vals = np.sqrt(y_vals / a)
    z_vals = np.linspace(0, W, 120)

    X, Z = np.meshgrid(x_vals, z_vals)
    Y = np.tile(y_vals, (len(z_vals), 1))

    P = rho * g * Y
    Pnorm = P / np.max(P)

    fig = plt.figure(figsize=(9, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.plot_surface(X, Y, Z, facecolors=plt.cm.plasma(Pnorm))
    ax.plot_surface(-X, Y, Z, facecolors=plt.cm.plasma(Pnorm))

    ax.set_title("Simulación 3D – Presión Hidrostática")
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    ax.set_zlabel("z [m]")

    plt.tight_layout()
    plt.show()

# -----------------------------------------------------
# Interfaz gráfica (Tkinter)
# -----------------------------------------------------

def ejecutar_simulacion():

    try:
        H = float(entry_H.get())
        a = float(entry_a.get())
        W = float(entry_W.get())
        rho = float(entry_rho.get())
        g = float(entry_g.get())

        if a <= 0:
            messagebox.showerror("Error", "El coeficiente a debe ser mayor que cero.")
            return

    except ValueError:
        messagebox.showerror("Error", "Todos los valores deben ser números válidos.")
        return

    V = calcular_volumen(H, a, W)
    _, p = calcular_presion(H, rho, g)

    messagebox.showinfo("Resultados",
                        f"Volumen total: {V:.2f} m³\n"
                        f"Presión máxima: {p[-1]:.2f} Pa")

    simulador_3D_volumen(H, a, W)
    simulador_3D_muro(H, a, W)
    simulador_3D_presion(H, a, rho, g, W)


# =====================================================
# VENTANA PRINCIPAL
# =====================================================

root = tk.Tk()
root.title("Simulador de Presa Parabólica – Estilo GeoGebra")
root.geometry("420x360")
root.configure(bg="#e8ecf1")

tk.Label(root, text="SIMULADOR PRESA PARABÓLICA", font=("Arial", 16, "bold"), bg="#e8ecf1").pack(pady=10)

frame = tk.Frame(root, bg="#e8ecf1")
frame.pack()

labels = ["Altura H (m):", "Coeficiente a:", "Ancho W (m):", "Densidad ρ (kg/m³):", "Gravedad g (m/s²):"]
entries = []

for text in labels:
    tk.Label(frame, text=text, font=("Arial", 12), bg="#e8ecf1").pack()
    entry = tk.Entry(frame, font=("Arial", 12), width=20)
    entry.pack(pady=3)
    entries.append(entry)

entry_H, entry_a, entry_W, entry_rho, entry_g = entries

# Valores por defecto
entry_H.insert(0, "50")
entry_a.insert(0, "0.02")
entry_W.insert(0, "40")
entry_rho.insert(0, "1000")
entry_g.insert(0, "9.81")

tk.Button(root, text="Simular", font=("Arial", 14, "bold"),
          bg="#4a90e2", fg="white", width=15,
          command=ejecutar_simulacion).pack(pady=20)

root.mainloop()
