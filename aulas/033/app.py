# módulos, arquivos python com códigos python
# forma de organização dos códigos. Complexidade e tamanho

# Este é o arquivo principal que buscará algumas funções em outro arquivo e chamaremos de módulop

import conversores as convert
from conversores import lbs_para_kg

print(convert.kg_para_lbs(10)) #Primeira forma importando o código todo e apelidando de convert

print(lbs_para_kg(100)) #segunda forma usando o from






