from cryptography.fernet import Fernet

# Chave de criptografia
key = b'Ekw-ulCpLg_h2snYPfNmUxbst9epSFaAh5OsnxhebXQ='  # Substitua com sua chave real

# Inicializa o objeto Fernet com a chave
cipher_suite = Fernet(key)

# Lê o arquivo criptografado
with open('monitor.txt', 'rb') as file:
    encrypted_data = file.read()

# Decriptografa os dados
decrypted_data = cipher_suite.decrypt(encrypted_data)

# Decodifica os dados de bytes para string
decrypted_str = decrypted_data.decode()

# Separa os valores em variáveis
nmAdmin, pwdAdmin, nmGerente, pwdGerente = decrypted_str.split(',')

# Agora você tem os valores nas variáveis nmAdmin, pwdAdmin, nmGerente, pwdGerente
print(nmAdmin, pwdAdmin, nmGerente, pwdGerente)
