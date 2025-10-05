import tkinter as tk
from tkinter import messagebox

def entrar_sistema():
    nome_admin = entry_nome_admin.get()
    senha_admin = entry_senha_admin.get()
    nome_gerente = entry_nome_gerente.get()
    senha_gerente = entry_senha_gerente.get()
    
    if nome_admin == "" or senha_admin == "" or nome_gerente == "" or senha_gerente == "":
        messagebox.showerror("Erro", "Por favor, preencha todos os campos.")
    else:
        # Aqui você pode adicionar a lógica para entrar no sistema
        messagebox.showinfo("Entrar", "Entrando no sistema...")

def trocar_senhas():
    nome_admin = entry_nome_admin.get()
    senha_admin = entry_senha_admin.get()
    nome_gerente = entry_nome_gerente.get()
    senha_gerente = entry_senha_gerente.get()
    
    with open("monitor.txt", "w") as file:
        file.write(f"Nome Admin: {nome_admin}\nSenha Admin: {senha_admin}\nNome Gerente: {nome_gerente}\nSenha Gerente: {senha_gerente}")
    
    messagebox.showinfo("Trocar Senhas", "Senhas trocadas com sucesso. Informações salvas em monitor.txt")

def cancelar():
    root.destroy()

root = tk.Tk()
root.title("Tela Proporcional")

largura_tela = root.winfo_screenwidth()
altura_tela = root.winfo_screenheight()

root.geometry(f"{largura_tela//2}x{altura_tela//2}")
root.resizable(False, False)

frame = tk.Frame(root)
frame.place(relx=0.5, rely=0.5, anchor="center")

label_nome_admin = tk.Label(frame, text="Nome Admin:", font=("Verdana", 12))
label_nome_admin.grid(row=0, column=0)
entry_nome_admin = tk.Entry(frame)
entry_nome_admin.grid(row=0, column=1)

label_senha_admin = tk.Label(frame, text="Senha Admin:", font=("Verdana", 12))
label_senha_admin.grid(row=1, column=0)
entry_senha_admin = tk.Entry(frame, show="*")
entry_senha_admin.grid(row=1, column=1)

label_nome_gerente = tk.Label(frame, text="Nome Gerente:", font=("Verdana", 12))
label_nome_gerente.grid(row=2, column=0)
entry_nome_gerente = tk.Entry(frame)
entry_nome_gerente.grid(row=2, column=1)

label_senha_gerente = tk.Label(frame, text="Senha Gerente:", font=("Verdana", 12))
label_senha_gerente.grid(row=3, column=0)
entry_senha_gerente = tk.Entry(frame, show="*")
entry_senha_gerente.grid(row=3, column=1)

btn_entrar = tk.Button(frame, text="Entrar no Sistema", command=entrar_sistema)
btn_entrar.grid(row=50, column=0)

btn_trocar_senhas = tk.Button(frame, text="Trocar Senhas", command=trocar_senhas)
btn_trocar_senhas.grid(row=50, column=1)

btn_cancelar = tk.Button(frame, text="Cancelar", command=cancelar)
btn_cancelar.grid(row=50, column=2)

root.mainloop()