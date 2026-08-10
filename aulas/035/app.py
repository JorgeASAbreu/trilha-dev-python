'''Módulos que já existem no Python
Pesquisar módulos python3 na internet, procurar python3 index

Exemplo usaremos a biblioteca radon que é built-in (A tradução de built-in para o português é embutido, integrado, incorporado ou inerente).
'''

import random

for i in range(3):
    print(random.random())

for o in range(3):
    print(random.randint(10, 20))

equipe = ['Ana', 'Fernando', 'Felipe', 'Tadeu']
responsavel = random.choice(equipe)

print(f'Você é o escolhido para fazer o inventário {responsavel}, boa sorte!')