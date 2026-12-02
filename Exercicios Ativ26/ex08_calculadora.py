import tkinter as tk
from tkinter import messagebox

def ler_numeros():
    try:
        numero1 = float(entrada1.get().replace(",", "."))
        numero2 = float(entrada2.get().replace(",", "."))
        return numero1, numero2
    except ValueError:
        messagebox.showerror("Valor inválido", "Preencha os dois campos com números válidos.")
        return None

def calcular(operacao):
    numeros = ler_numeros()
    if numeros is None:
        return

    numero1, numero2 = numeros

    if operacao == "+":
        resultado = numero1 + numero2
    elif operacao == "-":
        resultado = numero1 - numero2
    elif operacao == "×":
        resultado = numero1 * numero2
    elif operacao == "÷":
        if numero2 == 0:
            messagebox.showwarning("Divisão inválida", "Não é possível dividir por zero.")
            return
        resultado = numero1 / numero2
    elif operacao == "**":
        resultado = numero1 ** numero2

    texto_resultado.config(text=f"Resultado: {resultado:g}")
    ultima_conta.config(text=f"Última conta: {numero1:g} {operacao} {numero2:g} = {resultado:g}")

def limpar():
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)
    texto_resultado.config(text="Resultado:")
    ultima_conta.config(text="Última conta:")

janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("360x330")
janela.resizable(False, False)

tk.Label(janela, text="Número 1:").grid(row=0, column=0, padx=10, pady=12, sticky="e")
entrada1 = tk.Entry(janela, width=20)
entrada1.grid(row=0, column=1, padx=10, pady=12)

tk.Label(janela, text="Número 2:").grid(row=1, column=0, padx=10, pady=8, sticky="e")
entrada2 = tk.Entry(janela, width=20)
entrada2.grid(row=1, column=1, padx=10, pady=8)

frame_botoes = tk.Frame(janela)
frame_botoes.grid(row=2, column=0, columnspan=2, pady=12)
for simbolo in ["+", "-", "×", "÷", "**"]:
    tk.Button(frame_botoes, text=simbolo, width=5,
              command=lambda op=simbolo: calcular(op)).pack(side="left", padx=3)

frame_resultado = tk.Frame(janela)
frame_resultado.grid(row=3, column=0, columnspan=2, pady=8)
texto_resultado = tk.Label(frame_resultado, text="Resultado:", font=("Arial", 12, "bold"))
texto_resultado.pack(pady=4)
tk.Button(frame_resultado, text="Limpar", command=limpar).pack(pady=4)
ultima_conta = tk.Label(janela, text="Última conta:")
ultima_conta.grid(row=4, column=0, columnspan=2, pady=8)

janela.mainloop()
