# Métodos de listas em Python
# Trabalhando com listas e seus métodos:
# append() - adiciona um elemento ao final da lista
# insert() - adiciona um elemento em uma posição específica
# remove() - remove um elemento da lista
# pop() - remove e retorna o último elemento da lista
# index() - retorna o índice de um elemento na lista
# count() - retorna o número de vezes que um elemento aparece na lista
# sort() - ordena os elementos da lista
# reverse() - inverte a ordem dos elementos da lista
# copy() - cria uma cópia da lista
# boleans para verificar se um elemento está na lista: in e not in

numeros = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
print()
print('Lista original:')
print(numeros)
# Adicionando elementos à lista
numeros.append(8) # adiciona o número 8 ao final da lista
print()
print('Lista após append(8):')
print(numeros)
numeros.insert(2, 7) # adiciona o número 7 na posição 2
print()
print('Lista após insert(2, 7):')
print(numeros)
print()
# Removendo elementos da lista
numeros.remove(1) # remove a primeira ocorrência do número 1
print('Lista após remove(1):')
print(numeros)
print()
ultimo_elemento = numeros.pop() # remove e retorna o último elemento da lista
print('Lista após pop():')
print(numeros)
print('Último elemento removido:', ultimo_elemento) # imprime o último elemento removido
print()
print('Localizando elementos na lista:')
indice_5 = numeros.index(5) # retorna o índice da primeira ocorrência do número 5
print('Índice do primeiro 5:', indice_5)
quantidade_5 = numeros.count(5) # retorna o número de vezes que o número 5 aparece na lista
print('Quantidade de vezes que o número 5 aparece:', quantidade_5)
print()
# Ordenando e invertendo a lista
numeros.sort() # ordena a lista em ordem crescente
print('Lista após sort():')
print(numeros)
numeros.reverse() # inverte a ordem dos elementos da lista
print()
print('Lista após reverse():')
print(numeros)
print()
print('Criando uma cópia da lista:')
copia_numeros = numeros.copy() # cria uma cópia da lista
print('Cópia da lista:')
print(copia_numeros)
print()
print('Verificando se elementos estão na lista:')
print('O número 3 está na lista?', 3 in numeros) # verifica se o número 3 está na lista
print('O número 10 não está na lista?', 10 not in numeros) # verifica se o número 10 não está na lista
print('O número 10 está na lista?', 10 in numeros) # verifica se o número 10 está na lista e retorna False 
