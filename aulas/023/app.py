# Dicionários são estruturas de dados que armazenam pares de chave-valor. Eles são muito úteis para organizar e acessar informações de forma eficiente.
# Em Python, os dicionários são definidos usando chaves {} e cada par de chave-valor é separado por dois pontos (:). As chaves devem ser únicas e imutáveis,
# enquanto os valores podem ser de qualquer tipo de dado. Você pode acessar os valores de um dicionário usando suas chaves, adicionar novos pares de chave-valor, 
# atualizar valores existentes e remover pares de chave-valor conforme necessário. 
# Além disso, os dicionários oferecem métodos úteis para manipulação e iteração sobre seus elementos.
# Método get() - O método get() é usado para acessar o valor associado a uma chave específica em um dicionário.

print()
alunos = {
    '001': {'nome': 'João', 'idade': 20, 'curso': 'Engenharia'},
    '002': {'nome': 'Maria', 'idade': 22, 'curso': 'Medicina'},
    '003': {'nome': 'Pedro', 'idade': 21, 'curso': 'Direito'},
}

print("Dicionário de alunos:")
print(alunos)
print()
# Acessando informações de um aluno específico usando sua matrícula (chave)
matricula = '002'
if matricula in alunos:
    aluno = alunos[matricula]
    print(f"Informações do aluno com matrícula {matricula}:")
    print(f"Nome: {aluno['nome']}")
    print(f"Idade: {aluno['idade']}")
    print(f"Curso: {aluno['curso']}")
else:
    print(f"Aluno com matrícula {matricula} não encontrado.")
print()
# Adicionando um novo aluno ao dicionário
nova_matricula = '004'
alunos[nova_matricula] = {'nome': 'Ana', 'idade': 23, 'curso': 'Arquitetura'}
print(f"Novo aluno adicionado com matrícula {nova_matricula}:")
print(alunos[nova_matricula])
print()
# Atualizando informações de um aluno existente
matricula_atualizar = '001'
if matricula_atualizar in alunos:
    alunos[matricula_atualizar]['idade'] = 21  # Atualizando a idade do aluno
    print(f"Informações atualizadas do aluno com matrícula {matricula_atualizar}:")
    print(alunos[matricula_atualizar])
else:
    print(f"Aluno com matrícula {matricula_atualizar} não encontrado.")
print()
# Removendo um aluno do dicionário
matricula_remover = '003'
if matricula_remover in alunos:
    del alunos[matricula_remover]
    print(f"Aluno com matrícula {matricula_remover} removido do dicionário.")
else:
    print(f"Aluno com matrícula {matricula_remover} não encontrado.")
print()
# Iterando sobre os alunos no dicionário
print("Lista de alunos restantes:")
for matricula, info in alunos.items():
    print(f"Matrícula: {matricula}, Nome: {info['nome']}, Idade: {info['idade']}, Curso: {info['curso']}")
print()
print("Acessando informações usando o método get():")
# Usando o método get() para acessar informações de um aluno específico
print(alunos.get('002'))  # Acessa o aluno com matrícula '002'

