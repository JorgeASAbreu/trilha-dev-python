#se a temperatura esta acima de 30
#o dia quente
# > maior que
# < menor que
#  >= maior ou igual a
#  <= menor ou igual a
#  == igual a
#  != diferente de

temperatura = float(input("Digite a temperatura: "))

if temperatura > 30:
    print("O dia está quente")
elif temperatura < 31 and temperatura > 20:
    print("O dia está agradável")
else:
    print("O dia está frio")

print("Tenha um bom dia!")