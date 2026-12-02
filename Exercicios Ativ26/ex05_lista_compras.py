import tkinter as tk
from tkinter import messagebox

def atualizar_total():
    quantidade.config(text=f"Itens: {lista.size()}")

def adicionar():
    item = entrada_item.get().strip()
    if item == "":
        messagebox.showwarning("Atenção", "Digite um item antes de adicionar.")
        return

    itens_existentes = lista.get(0, tk.END)
    if item in itens_existentes:
        messagebox.showwarning("Atenção", "Esse item já está na lista.")
        return

    lista.insert(tk.END, item)
    entrada_item.delete(0, tk.END)
    atualizar_total()

def remover():
    selecionado = lista.curselection()
    if not selecionado:
        messagebox.showinfo("Lista", "Selecione um item para remover.")
        return
    lista.delete(selecionado[0])
    atualizar_total()

def limpar_lista():
    resposta = messagebox.askyesno("Confirmar", "Deseja apagar todos os itens?")
    if resposta:
        lista.delete(0, tk.END)
        atualizar_total()

janela = tk.Tk()
janela.title("Lista de compras")
janela.geometry("350x390")
janela.resizable(False, False)

tk.Label(janela, text="Digite um produto:").pack(pady=(12, 4))
entrada_item = tk.Entry(janela, width=32)
entrada_item.pack()

tk.Button(janela, text="Adicionar", command=adicionar).pack(pady=7)
lista = tk.Listbox(janela, width=38, height=11, exportselection=False)
lista.pack(pady=5)

quantidade = tk.Label(janela, text="Itens: 0")
quantidade.pack(pady=5)

tk.Button(janela, text="Remover selecionado", command=remover).pack(pady=4)
tk.Button(janela, text="Limpar lista", command=limpar_lista).pack(pady=4)

janela.mainloop()
