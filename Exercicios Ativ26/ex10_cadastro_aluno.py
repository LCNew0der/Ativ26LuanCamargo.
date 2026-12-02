import tkinter as tk
from tkinter import ttk, messagebox

def validar():
    nome = entrada_nome.get().strip()
    turma_escolhida = turma.get()
    periodo_escolhido = periodo.get()

    if nome == "":
        messagebox.showwarning("Atenção", "Preencha o nome completo.")
        return False
    if turma_escolhida == "":
        messagebox.showwarning("Atenção", "Escolha uma turma.")
        return False
    if periodo_escolhido == "":
        messagebox.showwarning("Atenção", "Escolha um período.")
        return False
    if not aceitou_regras.get():
        messagebox.showwarning("Atenção", "É necessário aceitar as regras.")
        return False
    return True

def cadastrar():
    if not validar():
        return

    nome = entrada_nome.get().strip()
    turma_escolhida = turma.get()
    periodo_escolhido = periodo.get()
    escolhidos = [nome_interesse for nome_interesse, variavel in interesses if variavel.get()]

    if not escolhidos:
        escolhidos = ["Nenhum"]

    resumo = (
        f"Nome: {nome}\n"
        f"Turma: {turma_escolhida}\n"
        f"Período: {periodo_escolhido}\n"
        f"Interesses: {', '.join(escolhidos)}"
    )
    messagebox.showinfo("Cadastro realizado", resumo)
    lista_alunos.insert(tk.END, f"{nome} - {turma_escolhida}")

def limpar():
    entrada_nome.delete(0, tk.END)
    turma.set("")
    periodo.set("")
    programacao.set(False)
    redes.set(False)
    design.set(False)
    aceitou_regras.set(False)

def sair():
    resposta = messagebox.askyesno("Sair", "Deseja fechar o programa?")
    if resposta:
        janela.destroy()

janela = tk.Tk()
janela.title("Ficha de cadastro de aluno")
janela.geometry("480x570")
janela.resizable(False, False)

tk.Label(janela, text="Cadastro de aluno", font=("Arial", 16, "bold")).grid(
    row=0, column=0, columnspan=2, pady=12)

tk.Label(janela, text="Nome completo:").grid(row=1, column=0, padx=10, pady=6, sticky="e")
entrada_nome = tk.Entry(janela, width=32)
entrada_nome.grid(row=1, column=1, padx=10, pady=6, sticky="w")

tk.Label(janela, text="Turma:").grid(row=2, column=0, padx=10, pady=6, sticky="e")
turma = ttk.Combobox(janela, values=["1MI", "1MA", "1ML"], state="readonly", width=29)
turma.grid(row=2, column=1, padx=10, pady=6, sticky="w")

tk.Label(janela, text="Período:").grid(row=3, column=0, padx=10, pady=6, sticky="e")
periodo = tk.StringVar(value="")
for linha, opcao in enumerate(["Manhã", "Tarde", "Noite"], start=3):
    tk.Radiobutton(janela, text=opcao, variable=periodo, value=opcao).grid(
        row=linha, column=1, sticky="w", padx=10)

tk.Label(janela, text="Interesses:").grid(row=6, column=0, padx=10, pady=6, sticky="e")
programacao = tk.BooleanVar()
redes = tk.BooleanVar()
design = tk.BooleanVar()
interesses = [
    ("Programação", programacao),
    ("Redes", redes),
    ("Design", design)
]
for linha, (nome_interesse, variavel) in enumerate(interesses, start=6):
    tk.Checkbutton(janela, text=nome_interesse, variable=variavel).grid(
        row=linha, column=1, sticky="w", padx=10)

aceitou_regras = tk.BooleanVar()
tk.Checkbutton(janela, text="Li e aceito as regras", variable=aceitou_regras).grid(
    row=9, column=0, columnspan=2, pady=10)

tk.Button(janela, text="Cadastrar", command=cadastrar).grid(row=10, column=0, pady=8)
tk.Button(janela, text="Limpar", command=limpar).grid(row=10, column=1, pady=8, sticky="w")
tk.Button(janela, text="Sair", command=sair).grid(row=11, column=0, columnspan=2, pady=5)

tk.Label(janela, text="Alunos cadastrados:", font=("Arial", 10, "bold")).grid(
    row=12, column=0, columnspan=2, pady=(12, 4))
lista_alunos = tk.Listbox(janela, width=48, height=5, exportselection=False)
lista_alunos.grid(row=13, column=0, columnspan=2, padx=10, pady=4)

janela.mainloop()
