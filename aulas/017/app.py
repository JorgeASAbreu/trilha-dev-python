# loops aninhados, loops dentro de loops

for x in range(1, 6): #repetição do loop externo x assume valores de 1 a 5
    for y in range(1, 6): # repetição do loop interno para cada iteração do loop externo y assume valores de 1 a 5
        print(f"({x}, {y})", end=" ") #insere um espaço entre os pares de coordenadas
    print()  # Nova linha após cada iteração do loop externo