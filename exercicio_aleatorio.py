# Dados "fixos" (simlando um banco de dados simples)
usuario_correto = "admin"
senha_correta = "1234"

# Entrada do usuario
usuario = input("digite o usuario: ")
senha = input("digite a senha: ")

#verificação
if usuario == usuario_correto and senha == senha_correta:
    print("login realizado com sucesso!")
else:
    print("usuario ou senha incorreta.")