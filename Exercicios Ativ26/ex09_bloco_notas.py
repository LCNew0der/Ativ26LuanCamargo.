import tkinter as tk
from tkinter import messagebox

def contar_palavras():
    conteudo = area_texto.get("1.0", "end-1c")
    if conteudo.strip() == "":
        messagebox.showwarning("Atenção", "Não há nada escrito.")
        return

    palavras = len(conteudo.split())
    caracteres = len(conteudo)
    messagebox.showinfo("Contagem", f"Palavras: {palavras}\nCaracteres: {caracteres}")

def maiusculas():
    conteudo = area_texto.get("1.0", "end-1c")
    if conteudo.strip() == "":
        messagebox.showwarning("Atenção", "Não há nada escrito.")
        return

    area_texto.delete("1.0", tk.END)
    area_texto.insert("1.0", conteudo.upper())

def limpar():
    resposta = messagebox.askyesno("Confirmar", "Deseja apagar todo o texto?")
    if resposta:
        area_texto.delete("1.0", tk.END)

def sair():
    resposta = messagebox.askyesno("Sair", "Deseja fechar o bloco de notas?")
    if resposta:
        janela.destroy()

janela = tk.Tk()
janela.title("Bloco de notas")
janela.geometry("500x400")

area_texto = tk.Text(janela, width=50, height=12)
area_texto.pack(padx=12, pady=12)

tk.Button(janela, text="Contar palavras", command=contar_palavras).pack(pady=3)
tk.Button(janela, text="Maiúsculas", command=maiusculas).pack(pady=3)
tk.Button(janela, text="Limpar", command=limpar).pack(pady=3)
tk.Button(janela, text="Sair", command=sair).pack(pady=3)

janela.mainloop()
