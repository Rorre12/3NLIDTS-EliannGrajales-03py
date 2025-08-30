from pydoc import text
import tkinter as tk
from tkinter import messagebox
def limpiar():
    messagebox.showinfo(message="limpiar",title="presione el boton limpiar")

def calcular_temps():
    if tbCelsius.get() or tbFaherenheint.get() or tbKelvin.get():
        try:
            if tbCelsius.get():
                ce = float(tbCelsius.get())
                fa = (ce * 9 / 5) + 32
                kel= ce + 273.15
                tbFaherenheint.delete(0, tk.END)
                tbFaherenheint.insert(0, str(round(fa,2)))
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str (round (kel, 2)))
            elif tbFaherenheint.get():
                fa = float(tbFaherenheint.get())
                ce = (fa - 32) * 5 / 9
                kel = ce + 273.15
                tbCelsius.delete(0, tk.END)
                tbCelsius.insert(0, str (round (ce, 2)))
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str (round (kel, 2)))
            elif tbKelvin.get():
                kel = float(tbKelvin.get())
                ce = kel - 273.15
                fa = (ce * 9/5) + 32
                tbCelsius.delete(0, tk.END)
                tbCelsius.insert(0, str (round (ce, 2)))
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str (round (kel, 2)))
        except ValueError: messagebox.showerror("Error", "agrega valores validos")
    else:
        messagebox.showwarning("Advertencia", "ingresa valores para la operacion")


ventana = tk.Tk()
ventana .title("Conversor basico de temperaturas")


#tk.Label(ventana, text="celcius").grid(row=0, column=0, padx=10, pady=10)

lblCelsius= tk.Label(ventana, text="celsius: ")
lblCelsius.grid(row=0, column=0, padx=10, pady=10)

#tk.Label(ventana, text="Faherenheint: ").grid(row=1, column=0, padx=10, pady=10)

lblFaherenheint= tk.Label(ventana, text="Faherenheint: ")
lblFaherenheint.grid(row=1, column=0, padx=10, pady=10)

#tk.Label(ventana, text="kelvin: ").grid(row=2, column=0, padx=10, pady=10)

lblkelvin= tk.Label(ventana, text="kelvin: ")
lblkelvin.grid(row=2, column=0, padx=10, pady=10)

#entradas
tbCelsius = tk.Entry(ventana)
tbFaherenheint = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFaherenheint.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

#botones
btn_calcular = tk.Button(ventana, text=("calcular"), command=calcular_temps)
btn_limpiar = tk.Button(ventana, text=("limpiar"), command=limpiar)

btn_calcular.grid(row=3, column=0, padx=2, pady=10)
btn_limpiar .grid(row=4, column=0, padx=2, pady=10)

ventana.mainloop()


