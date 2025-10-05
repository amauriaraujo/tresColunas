from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
from datetime import datetime
from cryptography.fernet import Fernet
from tkinter import messagebox
import pyautogui
import time
import os
import tkinter as tk
import pathlib



#verificar se tem internet
#tratar erros 
CAMINHO_ARQUIVO = os.path.dirname(__file__)
ARQUIVO_PWD = "monitor.txt"
CHAVE_CRIP = "chave.key"

def cria_chave():
    chave = Fernet.generate_key() # GERA UMA CHAVE RANDÔMICA
    file = open(CHAVE_CRIP, 'wb')
    file.write(chave)
    file.close()
    print()
    print("A CHAVE ABERTA É: ")
    print(chave)
    print()

def get_chave():
    file = open(CHAVE_CRIP, 'rb')
    chave_lida = file.read()
    file.close()
    print("A CHAVE LIDA É: ")
    print(chave_lida)
    return chave_lida

def get_driver():
    chrome_options = Options()
    chrome_options.add_argument(f"user-data-dir={CAMINHO_ARQUIVO}\DADOS_GOOGLE")
    s = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=s,options=chrome_options)
    driver.set_window_size(1920, 1080)
    return driver

def executa(pos):
    time.sleep(10)
    pyautogui.move(pos)
    pyautogui.doubleClick()

#Função para criar o arquivo monitor.txt se não existir
def criar_arquivo():
    file = open(ARQUIVO_PWD, 'wb')
    file.close()
    print()
    print("ARQUIVO MONITOR CRIADO: ")
    salvar_dados('flavio@trescolunas.com', 'Trescolunas@2026$', 'GERENTE', '130795fla')


def salvar_dados(nmAdmin, pwdAdmin, nmGerente, pwdGerente):
    key = chave  # Chave de criptografia - Guarde em local seguro
    try:
        f = Fernet(key)
        encrypted_data = f.encrypt(f"{nmAdmin},{pwdAdmin},{nmGerente},{pwdGerente}".encode())
        with open(ARQUIVO_PWD, 'wb') as file:
            file.write(encrypted_data)
        print(f"Dados inseridos com sucesso: ",encrypted_data)  
        return True
    except Exception as e:
        print(f"Ocorreu um erro ao salvar os dados: {e}")  
        return False  

#decriptar dados
def decriptografar_dados():
    key = chave  # Chave de criptografia - Guarde em local seguro
    print("chave", chave)   
    f = Fernet(key) 
    file = open(ARQUIVO_PWD, 'r')
    data = file.read().encode()
    print("decriptografar_dados", data)
    decrypted_data = f.decrypt(data).decode()
    return decrypted_data.split(",") 

def trocar_senhas():
    dados = decriptografar_dados()
    print("dados ",dados) 

def confirmar():
    salvar_dados(nmAdmin_entry.get(), pwdAdmin_entry.get(), nmGerente_entry.get(), pwdGerente_entry.get())
    messagebox.showinfo("Trocar Senhas", "Senhas alteradas com sucesso!")
    root.destroy()

def cancelar():
    root.destroy()


#=============================TELA DE LOGIN
def exibir_tela_configuracao(nome_admin, senha_admin, nome_gerente, senha_gerente):

    def entrar_sistema():
        if salvar_dados(nome_admin, senha_admin, nome_gerente, senha_gerente):
            root.destroy()

    def salvar_informacoes():
        nome_admin = entry_nome_admin.get()
        senha_admin = entry_senha_admin.get()
        nome_gerente = entry_nome_gerente.get()
        senha_gerente = entry_senha_gerente.get()

        if not nome_admin or not senha_admin or not nome_gerente or not senha_gerente:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos.")
            return

        with open("monitor.txt", "w") as file:
            file.write(f"Nome Admin: {nome_admin}\n")
            file.write(f"Senha Admin: {senha_admin}\n")
            file.write(f"Nome Gerente: {nome_gerente}\n")
            file.write(f"Senha Gerente: {senha_gerente}\n")

        if salvar_dados(nome_admin, senha_admin, nome_gerente, senha_gerente):
            messagebox.showinfo("Sucesso", "Informações salvas com sucesso.")

    def confirmar_troca_senhas():
        if messagebox.askyesno("Confirmação", "Tem certeza que deseja trocar as senhas? Os dados serão substituídos."):
            salvar_informacoes()

    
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


    button_entrar = tk.Button(frame, text="Entrar no Sistema", command=entrar_sistema)
    button_entrar.grid(row=4, column=0)

    button_trocar_senhas = tk.Button(frame, text="Trocar Senhas", command=salvar_informacoes)
    button_trocar_senhas.grid(row=4, column=1)

    button_cancelar = tk.Button(frame, text="Cancelar", command=root.destroy)
    button_cancelar.grid(row=4, column=2)

    root.mainloop()

#=============================FIM TELA DE LOGIN


#inicio do código======================== 

#Função para criar o arquivo chave.kei se não existir
if os.path.exists(CHAVE_CRIP):
    print(f"O arquivo '{CHAVE_CRIP}' existe!")
    chave = get_chave()
else:
    print(f"O arquivo '{CHAVE_CRIP}' não existe, vamos criar")
    cria_chave()
    chave = get_chave()


#Função para criar o arquivo PWD se não existir   
if os.path.exists(ARQUIVO_PWD):
    print(f"O arquivo '{ARQUIVO_PWD}' existe!")
else:
    print(f"O arquivo '{ARQUIVO_PWD}' não existe, vamos criar")
    criar_arquivo() 

file = open(ARQUIVO_PWD, 'rb')
usu_senha = file.read()
file.close()
nmAdmin, pwdAdmin, nmGerente, pwdGerente = decriptografar_dados()


exibir_tela_configuracao(nmAdmin, pwdAdmin, nmGerente, pwdGerente)


print("vamos iniciar monitoramento: ")


driver = get_driver()
driver.get('https://www.dominioweb.com.br/')

try:
    print("usuario e senha")
    time.sleep(5)
    driver.find_element(By.ID, 'enterButton').click()
    time.sleep(5)
    driver.find_element(By.ID, 'username').send_keys(nmAdmin)
    time.sleep(5)
    driver.find_element(By.NAME, 'action').click()
    time.sleep(5)
    driver.find_element(By.ID, 'password').send_keys(pwdAdmin)
    time.sleep(5)
    driver.find_element(By.NAME, 'action').click()
except:
    pass   

time.sleep(30) 
pyautogui.moveTo(750, 380) #750x480 lalur
#pyautogui.doubleClick(750, 480, duration=2)
pyautogui.doubleClick()
time.sleep(10)
pyautogui.moveTo(947, 506)
pyautogui.write(nmGerente)
pyautogui.press("tab")
pyautogui.write(pwdGerente)
pyautogui.hotkey("alt","o")
time.sleep(45)

hora_fim = datetime.now().hour
print(datetime.now())

while(hora_fim > 7 or hora_fim <= 23):
    pyautogui.hotkey("alt","m")
    time.sleep(5)
    pyautogui.press("esc")
    time.sleep(20)
    hora_fim = datetime.now().hour
    print(datetime.now())
    

#executa(pos)

input("DIGITE QUALQUER COISA PARA SAIR")



