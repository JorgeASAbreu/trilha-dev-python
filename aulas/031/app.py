class Aluno:
    def __init__(self, nome, idade, escola = "Escola Estadual Padre Menezes"):
        self.nome = nome
        self.idade = idade
        self.escola = escola

    def aprovar(self):
        print("Aprovado")

    def reprovar(self):
        print("Reprovado")

aluno1 = Aluno("Ana Maria Braga", 41)
print(aluno1.nome)
print(f'{aluno1.idade} anos de idade')
print(aluno1.escola)