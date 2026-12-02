import tkinter as tk
from tkinter import messagebox

def calcular_total():
    total = 0
    algum_item = False

    if hamburguer.get():
        total += 18
        algum_item = True
    if batata.get():
        total += 10
        algum_item = True
    if refrigerante.get():
        total += 6
        algum_item = True
    if suco.get():
        total += 7
        algum_item = True

    if not algum_item:
        messagebox.showwarning("Atenção", "Selecione pelo menos um item.")
        return

    if gorjeta.get():
        total *= 1.10

    resultado.config(text=f"Total: R$ {total:.2f}".replace(".", ","))

def novo_pedido():
    hamburguer.set(False)
    batata.set(False)
    refrigerante.set(False)
    suco.set(False)
    gorjeta.set(False)
    resultado.config(text="Total: R$ 0,00")

janela = tk.Tk()
janela.title("Pedido de lanchonete")
janela.geometry("330x330")
janela.resizable(False, False)

tk.Label(janela, text="Monte seu pedido", font=("Arial", 15, "bold")).pack(pady=10)

hamburguer = tk.BooleanVar()
batata = tk.BooleanVar()
refrigerante = tk.BooleanVar()
suco = tk.BooleanVar()
gorjeta = tk.BooleanVar()

tk.Checkbutton(janela, text="Hambúrguer - R$ 18,00", variable=hamburguer).pack(anchor="w", padx=35)
tk.Checkbutton(janela, text="Batata frita - R$ 10,00", variable=batata).pack(anchor="w", padx=35)
tk.Checkbutton(janela, text="Refrigerante - R$ 6,00", variable=refrigerante).pack(anchor="w", padx=35)
tk.Checkbutton(janela, text="Suco - R$ 7,00", variable=suco).pack(anchor="w", padx=35)
tk.Checkbutton(janela, text="Adicionar gorjeta de 10%", variable=gorjeta).pack(anchor="w", padx=35, pady=5)

tk.Button(janela, text="Calcular total", command=calcular_total).pack(pady=6)
resultado = tk.Label(janela, text="Total: R$ 0,00", font=("Arial", 12, "bold"))
resultado.pack(pady=5)
tk.Button(janela, text="Novo pedido", command=novo_pedido).pack(pady=4)

janela.mainloop()
