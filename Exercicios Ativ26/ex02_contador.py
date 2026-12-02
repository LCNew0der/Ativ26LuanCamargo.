import tkinter as tk
from tkinter import messagebox

contador = 0

def atualizar():
    texto_contador.config(text=str(contador))
    if contador >= 10:
        texto_contador.config(fg="red")
    else:
        texto_contador.config(fg="black")

def adicionar():
    global contador
    contador += 1
    atualizar()
    if contador == 10:
        messagebox.showinfo("Parabéns!", "Você chegou a 10!")

def diminuir():
    global contador
    if contador > 0:
        contador -= 1
    atualizar()

def zerar():
    global contador
    contador = 0
    atualizar()

janela = tk.Tk()
janela.title("Contador de cliques")
janela.geometry("300x230")
janela.resizable(False, False)

texto_contador = tk.Label(janela, text="0", font=("Arial", 50))
texto_contador.pack(pady=20)

tk.Button(janela, text="+1", width=10, command=adicionar).pack(pady=4)
tk.Button(janela, text="-1", width=10, command=diminuir).pack(pady=4)
tk.Button(janela, text="Zerar", width=10, command=zerar).pack(pady=4)

janela.mainloop()
