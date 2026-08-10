# trabalhando com pacotes, forma de organizar nosso código
# 
'''
Analogia a uma Loja de departamentos
Homens: sapatos, moda, praia, vestuario, acessorios
Mulheres: 
Infantil: 

criação de pacotes - criar uma pasta de um arquivo dentro dela como exemplo ./aulas/034/ecommerce/__init__.py e ./aulas/034/ecommerce/entrega.py
'''
from ecommerce import entrega

from ecommerce.entrega import calc_entrega

calc_entrega() # primeira forma (from ecommerce.entrega import calc_entrega)

entrega.calc_entrega() # segunda forma (from ecommerce import entrega)

