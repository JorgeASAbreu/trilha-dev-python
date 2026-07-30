nota1 = 5
nota2 = 8.5
nota_final = (nota1 + nota2) / 2

nome = "Abel"
esta_estudando = False


def estudando():
    if esta_estudando:
        return "Sim"
    else:
        return "Não"


estuda = estudando()

print(f"O aluno {nome} tem nota final {nota_final} e está estudando? {estuda}.")