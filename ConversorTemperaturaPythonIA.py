import tkinter as tk
from tkinter import messagebox


def calcular_temps():
    """Convierte las temperaturas entre Celsius, Fahrenheit y Kelvin."""
    try:
        # Si hay un valor en Celsius
        if tbCelsius.get():
            ce = float(tbCelsius.get())
            fa = (ce * 9/5) + 32
            ke = ce + 273.15

            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, f"{fa:.2f}")

            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, f"{ke:.2f}")

        # Si hay un valor en Fahrenheit
        elif tbFahrenheit.get():
            fa = float(tbFahrenheit.get())
            ce = (fa - 32) * 5/9
            ke = ce + 273.15

            tbCelsius.delete(0, tk.END)
            tbCelsius.insert(0, f"{ce:.2f}")

            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, f"{ke:.2f}")

        # Si hay un valor en Kelvin
        elif tbKelvin.get():
            ke = float(tbKelvin.get())
            ce = ke - 273.15
            fa = (ce * 9/5) + 32

            tbCelsius.delete(0, tk.END)
            tbCelsius.insert(0, f"{ce:.2f}")

            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, f"{fa:.2f}")

        else:
            messagebox.showwarning("Advertencia", "Debe ingresar al menos un valor")

    except ValueError:
        messagebox.showerror("Error", "Ingrese un numero valido")


def limpiar():
    """Limpia los campos de texto."""
    for entry in (tbCelsius, tbFahrenheit, tbKelvin):
        entry.delete(0, tk.END)
    messagebox.showinfo("Limpiando", "Se han borrado los valores")


# Crear ventana principal
ventana = tk.Tk()
ventana.title("Conversor Basico de Temperaturas")

# Etiquetas
labels = ["Celsius", "Fahrenheit", "Kelvin"]
for i, text in enumerate(labels):
    tk.Label(ventana, text=text).grid(row=i, column=0, padx=10, pady=10)

# Entradas
tbCelsius = tk.Entry(ventana)
tbFahrenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
btnCalcular = tk.Button(ventana, text="Calcular", command=calcular_temps)
btnLimpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
btnSalir = tk.Button(ventana, text="Salir", command=ventana.quit)

btnCalcular.grid(row=3, column=0, columnspan=2, pady=10)
btnLimpiar.grid(row=4, column=0, padx=10, pady=10)
btnSalir.grid(row=4, column=1, padx=10, pady=10)

# Ejecutar ventana
ventana.mainloop()

