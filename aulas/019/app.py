# trabalhando com matrizes, listas de listas

matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print('Matriz original:')
print(matriz)
print('Localizando elementos da matriz:')
print(matriz[0][1]) # imprime o valor 2
print(matriz[2][2]) # imprime o valor 9
print()
print('Substituindo elementos da matriz:')
matriz[1][1] = 10 # substituindo o valor 5 por 10
print(matriz) # imprime a matriz atualizada
print()
print('Imprimindo todos os elementos da matriz:')
for linha in matriz:
    for elemento in linha:
        print(elemento, end=' ')
    print() # para pular para a próxima linha após imprimir todos os elementos da linha atual