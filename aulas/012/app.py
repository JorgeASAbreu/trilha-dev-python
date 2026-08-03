#uso de condicionais if, else e elif

esta_quente = False
esta_frio = False

temperatura = int(input("Digite a temperatura do dia: "))

if temperatura > 30:
    esta_quente = True
    esta_frio = False
elif temperatura < 15:
    esta_quente = False
    esta_frio = True
else:
    esta_quente = False
    esta_frio = False

if esta_quente:
    print("O dia esta quente")
    print("Beba mais água!")
elif esta_frio:
    print("O dia esta frio")
    print("Use roupas quentes!")
else:
    print("O dia esta agradável")
print("Tenha um bom dia!")