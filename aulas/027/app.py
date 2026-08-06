# Função return, serve para retornar um valor de uma função. Quando a função é chamada, ela executa o código dentro dela e, quando encontra a instrução return, ela retorna o valor especificado e encerra a execução da função.

print("-" * 30)
print("Função return")
numero = int(input("Digite um número: "))
print(quadrado(numero))
print("-" * 30)

def quadrado(numero):
    return numero ** 2
