import tkinter as tk

def atualizar_visual():
    cor_atual = cor.get()
    tamanho_atual = tamanho.get()

    janela.config(bg=cor_atual)
    texto.config(bg=cor_atual, font=("Arial", tamanho_atual))
    informacao.config(text=f"Cor: {cor_atual}  |  Letra: {tamanho_atual}",
                      bg=cor_atual)

def restaurar():
    cor.set("lightblue")
    tamanho.set(16)
    atualizar_visual()

janela = tk.Tk()
janela.title("Mudando o visual da janela")
janela.geometry("430x390")
janela.resizable(False, False)

cor = tk.StringVar(value="lightblue")
tamanho = tk.IntVar(value=16)

texto = tk.Label(janela, text="Este é o meu texto", bg=cor.get(),
                 font=("Arial", tamanho.get()))
texto.pack(pady=18)

tk.Label(janela, text="Escolha a cor de fundo:", bg=cor.get()).pack()
for nome, valor in [("Azul claro", "lightblue"), ("Verde claro", "lightgreen"),
                    ("Amarelo", "lightyellow"), ("Rosa", "pink")]:
    tk.Radiobutton(janela, text=nome, variable=cor, value=valor,
                   command=atualizar_visual, bg=cor.get()).pack(anchor="w", padx=120)

tk.Label(janela, text="Tamanho da letra:", bg=cor.get()).pack(pady=(10, 0))
for nome, valor in [("Pequena (12)", 12), ("Média (16)", 16), ("Grande (22)", 22)]:
    tk.Radiobutton(janela, text=nome, variable=tamanho, value=valor,
                   command=atualizar_visual, bg=cor.get()).pack(anchor="w", padx=120)

informacao = tk.Label(janela, text="Cor: lightblue  |  Letra: 16", bg=cor.get())
informacao.pack(pady=12)
tk.Button(janela, text="Restaurar", command=restaurar).pack()

janela.mainloop()
