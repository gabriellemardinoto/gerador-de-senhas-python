import random

print("────────GERADOR DE SENHAS────────")

letras  = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeros = "0123456789"
simbolos = "!@#$%^&*()-+"

while True:
    tamanho_senha = int(input("Informe a quantidade de caracteres para a sua senha: "))
    if tamanho_senha >= 5:
        break
    print("A senha deve conter no mínimo 5 caracteres, tente novamente.")

while True:
    usar_simbolos = input("Deseja incluir símbolos? (Sim/Não): ")
    if usar_simbolos.upper() == "SIM" or usar_simbolos.upper() == "NAO" or usar_simbolos.upper() == "NÃO":
        break
    print("Resposta inválida, digite apenas Sim ou Não.")

if usar_simbolos.upper() == "SIM":
    todos_os_caracteres = letras + numeros + simbolos
else:
    todos_os_caracteres = letras + numeros

senha = ""
for i in range(tamanho_senha):
    senha += random.choice(todos_os_caracteres)

print("A sua senha foi gerada com sucesso!")
print("Senha →", senha)