# Classes, são uma forma de organizar o código em Python, permitindo a criação de objetos com atributos e métodos.
# Elas são fundamentais para a programação orientada a objetos (POO). Abaixo está um exemplo simples de como definir e usar uma classe em Python:

class Aluno:
    def __init__(self, nome, idade, nota):
        self.nome = nome
        self.idade = idade
        self.nota = nota

    def apresentar(self):
        return f"Olá, meu nome é {self.nome}, tenho {self.idade} anos e minha nota é {self.nota}."

    def definir_nota(self, nota):
        self.nota = nota
        return f"A nota de {self.nome} agora é {self.nota}."


try:
    nome = input("Digite o nome do aluno: ")
    idade = int(input("Digite a idade: "))
    nota = float(input("Digite a nota: "))

    aluno = Aluno(nome, idade, nota)

    print(aluno.apresentar())

except ValueError:
    print("Idade deve ser um número inteiro e nota deve ser um número decimal.")
