import tkinter as tk
from tkinter import messagebox

def recuperar_dados():
    nome_admin = "Admin"
    senha_admin = "admin123"
    nome_gerente = "Gerente"
    senha_gerente = "gerente123"
    
    exibir_tela_configuracao(nome_admin, senha_admin, nome_gerente, senha_gerente)

def exibir_tela_configuracao(nome_admin, senha_admin, nome_gerente, senha_gerente):
    def salvar_informacoes():
        nome_admin = entry_nome_admin.get()
        senha_admin = entry_senha_admin.get()
        nome_gerente = entry_nome_gerente.get()
        senha_gerente = entry_senha_gerente.get()

        if not nome_admin or not senha_admin or not nome_gerente or not senha_gerente:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos.")
            return

        with open("monitor2.txt", "w") as file:
            file.write(f"Nome Admin: {nome_admin}\n")
            file.write(f"Senha Admin: {senha_admin}\n")
            file.write(f"Nome Gerente: {nome_gerente}\n")
            file.write(f"Senha Gerente: {senha_gerente}\n")

        messagebox.showinfo("Sucesso", "Informações salvas com sucesso.")

    root = tk.Tk()
    root.title("Tela de Configuração")

    #root.geometry("600x400")

    largura_tela = root.winfo_screenwidth()
    altura_tela = root.winfo_screenheight()

    root.geometry(f"{int(largura_tela/4)}x{int(altura_tela/4)}+{int(largura_tela/3)}+{int(altura_tela/3)}")

    frame = tk.Frame(root)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    label_nome_admin = tk.Label(frame, text="Nome Admin:", font=("Verdana", 12))
    label_nome_admin.grid(row=0, column=0)
    entry_nome_admin = tk.Entry(frame, font=("Verdana", 12))
    entry_nome_admin.insert(0, nome_admin)
    entry_nome_admin.grid(row=0, column=1)
    

    label_senha_admin = tk.Label(frame, text="Senha Admin:", font=("Verdana", 12))
    label_senha_admin.grid(row=1, column=0)
    entry_senha_admin = tk.Entry(frame, show="*", font=("Verdana", 12))
    entry_senha_admin.insert(0, senha_admin)
    entry_senha_admin.grid(row=1, column=1)

    label_nome_gerente = tk.Label(frame, text="Nome Gerente:", font=("Verdana", 12))
    label_nome_gerente.grid(row=2, column=0)
    entry_nome_gerente = tk.Entry(frame, font=("Verdana", 12))
    entry_nome_gerente.insert(0, nome_gerente)
    entry_nome_gerente.grid(row=2, column=1)

    label_senha_gerente = tk.Label(frame, text="Senha Gerente:", font=("Verdana", 12))
    label_senha_gerente.grid(row=3, column=0)
    entry_senha_gerente = tk.Entry(frame, show="*", font=("Verdana", 12))
    entry_senha_gerente.insert(0, senha_gerente)
    entry_senha_gerente.grid(row=3, column=1)

    label_senha_gerente = tk.Label(frame, text="", font=("Verdana", 36))
    label_senha_gerente.grid(row=4, column=0)


    button_entrar = tk.Button(frame, text="Entrar no Sistema", command=salvar_informacoes)
    button_entrar.grid(row=4, column=0)

    button_trocar_senhas = tk.Button(frame, text="Trocar Senhas", command=salvar_informacoes)
    button_trocar_senhas.grid(row=4, column=1)

    button_cancelar = tk.Button(frame, text="Cancelar", command=root.destroy)
    button_cancelar.grid(row=4, column=2)

    root.mainloop()

recuperar_dados()