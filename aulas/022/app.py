# Desenpacotando valores de uma tupla ou Unpacking values from a tuple or list
# É possível atribuir os valores de uma tupla ou lista a variáveis individuais usando o operador de desempacotamento (*).
# Isso permite que você extraia os valores de uma tupla ou lista e os atribua a variáveis separadas de forma concisa.

print('Primeiro exemplo:')
coordenadas = (1, 2, 3,)
print(coordenadas[0] * coordenadas[1] * coordenadas[2]) # primeiro exemplo multiplicando os valores da tupla diretamente
print()
print('Segundo exemplo:')
x = coordenadas[0]
y = coordenadas[1]
z = coordenadas[2]
print(x * y * z ) # segundo exemplo multiplicando os valores da tupla atribuindo-os a variáveis separadas
print()
print('Terceiro exemplo:')
x, y, z = coordenadas # terceiro exemplo multiplicando os valores da tupla atribuindo-os a variáveis separadas usando desempacotamento
print(y)
print(z)
print(x)
print(x * y * z)
print()
