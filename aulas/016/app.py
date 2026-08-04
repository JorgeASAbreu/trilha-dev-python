# aula sobre estrutura de repetição for
# diferença do while é que o for é usado quando sabemos o número de repetições, já o while é usado quando não sabemos o número de repetições

print('Exemplo de for loop')
for item in 'python': # printa cada letra da palavra python
    print(item)

print('Exemplo de for loop com lista')
for item in ['banana', 'maçã', 'abacate']: # printa cada item da lista
    print(item)

print('Exemplo de for loop com range')
# função range() é usada para gerar uma sequência de números, que pode ser usada para iterar sobre com um for loop
for item in range(10): # printa os números de 0 a 9
    print(item)

print('Exemplo de for loop com range (1 a 10)')
for item in range(1, 11): # printa os números de 1 a 10
    print(item)

print('Exemplo de for loop com range (1 a 10, pulando de 2 em 2)')
for item in range(1, 11, 2): # printa os números de 1 a 10, pulando de 2 em 2
    print(item)

