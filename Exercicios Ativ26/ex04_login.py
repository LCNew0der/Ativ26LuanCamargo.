import tkinter as tk
from tkinter import messagebox

USUARIO_CORRETO = "aluno"
SENHA_CORRETA = "1234"

def entrar():
    usuario = entrada_usuario.get()
    senha = entrada_senha.get()

    if usuario == "" or senha == "":
        messagebox.showwarning("Atenção", "Preencha todos os campos")
    elif usuario == USUARIO_CORRETO and senha == SENHA_CORRETA:
        messagebox.showinfo("Login", "Bem-vindo(a), aluno!")
    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos")

def limpar():
    entrada_usuario.delete(0, tk.END)
    entrada_senha.delete(0, tk.END)

janela = tk.Tk()
janela.title("Tela de login")
janela.geometry("330x200")
janela.resizable(False, False)

tk.Label(janela, text="Usuário:").grid(row=0, column=0, padx=12, pady=15, sticky="e")
entrada_usuario = tk.Entry(janela, width=22)
entrada_usuario.grid(row=0, column=1, padx=8, pady=15)

tk.Label(janela, text="Senha:").grid(row=1, column=0, padx=12, pady=8, sticky="e")
entrada_senha = tk.Entry(janela, width=22, show="*")
entrada_senha.grid(row=1, column=1, padx=8, pady=8)

tk.Button(janela, text="Entrar", command=entrar).grid(row=2, column=0, pady=18)
tk.Button(janela, text="Limpar", command=limpar).grid(row=2, column=1, pady=18)

janela.mainloop()
