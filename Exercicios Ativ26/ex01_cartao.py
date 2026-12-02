import tkinter as tk

janela = tk.Tk()
janela.title("Cartão de visita")
janela.geometry("360x200")
janela.configure(bg="#e8f4f8")
janela.resizable(False, False)

faixa = tk.Frame(janela, bg="#2c6e8f", height=12)
faixa.pack(fill="x")

nome = tk.Label(janela, text="Luan Camargo", font=("Arial", 18, "bold"),
                fg="#17324d", bg="#e8f4f8")
nome.place(x=85, y=35)

curso = tk.Label(janela, text="Ensino Médio com Habilitação em Técnico em Informática",
                 font=("Arial", 9), fg="#2c6e8f", bg="#e8f4f8")
curso.place(x=18, y=85)

escola = tk.Label(janela, text="ETEC-ALBERTO SANTOS DUMONT", font=("Arial", 12, "bold"),
                  fg="#6b4e71", bg="#e8f4f8")
escola.place(x=40, y=115)

botao_fechar = tk.Button(janela, text="Fechar", command=janela.destroy)
botao_fechar.place(x=145, y=155)

janela.mainloop()
