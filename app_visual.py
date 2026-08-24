import tkinter as tk
from tkinter import messagebox

# Función que realiza el cálculo cuando se presiona el botón
def calcular():
    try:
        total = float(entry_presupuesto.get())
        transporte = float(entry_transporte.get())
        
        # Misma lógica que hicimos antes en consola
        libre_diario = (total / 7) - transporte
        
        # Mostrar el resultado en una etiqueta visual
        lbl_resultado.config(
            text=f"Presupuesto libre por día: ${libre_diario:.2f}",
            fg="#2e7d32"
        )
    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa números válidos.")

# 1. Crear la ventana principal
ventana = tk.Tk()
ventana.title("Mi Primera App - Presupuesto")
ventana.geometry("380x300")
ventana.config(padx=20, pady=20)

# 2. Elementos visuales (Labels y Cuadros de texto)
tk.Label(ventana, text="Calculadora de Nicolás", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(ventana, text="Presupuesto total semanal ($):").pack(anchor="w")
entry_presupuesto = tk.Entry(ventana)
entry_presupuesto.pack(fill="x", pady=5)

tk.Label(ventana, text="Gasto diario en transporte ($):").pack(anchor="w")
entry_transporte = tk.Entry(ventana)
entry_transporte.pack(fill="x", pady=5)

# 3. Botón para ejecutar la acción
btn_calcular = tk.Button(ventana, text="Calcular mi saldo", command=calcular, bg="#04c935", fg="white", font=("Arial", 10, "bold"))
btn_calcular.pack(pady=15)

# 4. Etiqueta para mostrar el resultado
lbl_resultado = tk.Label(ventana, text="", font=("Arial", 11, "bold"))
lbl_resultado.pack(pady=5)

# Iniciar la interfaz gráfica
ventana.mainloop()