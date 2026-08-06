# Tratamento de erros, o codigo abaixo é um exemplo de como tratar erros em Python usando try e except.

print("_" * 30)
print("Tratamento de Erros - primeiro exemplo")
try:
    idade = int(input("Digite sua idade: "))
    print("Você digitou: ", idade)
except ValueError:
    print("Por favor, digite um número válido.")
print()
print("_" * 30)
print("Tratamento de Erros - segundo exemplo")
try:
    idade = int(input("Digite sua idade: "))
    salario = float(input("Digite seu salário: "))
    print("Você digitou: ", idade)
    risco = salario / idade
    print("O risco calculado é: ", risco)
except ValueError:
    print("Por favor, digite um número válido.")
except ZeroDivisionError:
    print("A idade não pode ser zero.")
print()