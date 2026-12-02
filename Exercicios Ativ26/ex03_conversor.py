import tkinter as tk
from tkinter import messagebox

def converter():
    try:
        celsius = float(entrada_celsius.get().replace(",", "."))
        fahrenheit = celsius * 9 / 5 + 32
        resultado.config(text=f"{celsius:.1f} °C = {fahrenheit:.1f} °F")
    except ValueError:
        messagebox.showerror("Valor inválido", "Digite uma temperatura numérica.")

def limpar():
    entrada_celsius.delete(0, tk.END)
    resultado.config(text="Resultado aparecerá aqui")

janela = tk.Tk()
janela.title("Conversor de temperatura")
janela.geometry("360x180")
janela.resizable(False, False)

tk.Label(janela, text="Celsius:").grid(row=0, column=0, padx=10, pady=15)
entrada_celsius = tk.Entry(janela, width=18)
entrada_celsius.grid(row=0, column=1, padx=10, pady=15)

tk.Button(janela, text="Converter", command=converter).grid(row=1, column=0, padx=10, pady=8)
tk.Button(janela, text="Limpar", command=limpar).grid(row=1, column=1, padx=10, pady=8)

resultado = tk.Label(janela, text="Resultado aparecerá aqui", font=("Arial", 11))
resultado.grid(row=2, column=0, columnspan=2, pady=12)

janela.mainloop()
