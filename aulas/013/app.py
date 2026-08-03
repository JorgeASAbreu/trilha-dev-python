# and, or e not
# and - todas as condições devem ser verdadeiras
# or - pelo menos uma condição deve ser verdadeira
# not - inverte o valor da condição

tem_alta_renda = True
tem_bom_historico = True


input_renda = float(input("Digite sua renda: "))
input_historico = input("Digite seu histórico (bom/ruim): ")

if input_historico != 'bom' and input_historico != 'ruim':
    print("Digite um histórico válido (bom/ruim)")

if input_renda > 5000 and input_historico == "bom":
    tem_alta_renda = True
    tem_bom_historico = True
    print("Você tem alta renda e bom histórico")
    print("Você pode solicitar o empréstimo")
elif input_renda > 5000 and input_historico == "ruim":
    tem_alta_renda = True
    tem_bom_historico = False
    print("Você tem alta renda mas histórico ruim")
    print("Você não pode solicitar o empréstimo")
elif input_renda <= 5000 and input_historico == "bom":
    tem_alta_renda = False
    tem_bom_historico = True
    print("Você tem baixa renda mas bom histórico")
    print("Você não pode solicitar o empréstimo")
else:
    tem_alta_renda = False
    tem_bom_historico = False
    print("Você não pode solicitar o empréstimo")




