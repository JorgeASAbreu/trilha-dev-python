# Continuar falando de função
# Keywords: função, parâmetros, argumentos, boas-vindas, nome, sobrenome
def boas_vindas(nome, sobrenome): # A função boas_vindas() agora recebe dois parâmetros: nome e sobrenome. Isso significa que a função espera dois argumentos quando for chamada.
    print(f"Olá, {nome} {sobrenome}!") # Os parâmetros nome e sobrenome são usados aqui para personalizar a mensagem de boas-vindas.
    print("Seja bem-vindo(a)!")

print('Iniciando o programa...')
boas_vindas("João", "Silva")
print("-"*100)   
print("Chamando a função boas_vindas() com os argumentos 'Maria' e 'Souza':")
print("-"*100) 
boas_vindas("Maria", "Souza") # A função boas_vindas() é chamada aqui com os argumentos "Maria" e "Souza". Isso significa que os parâmetros nome e sobrenome receberão os valores "Maria" e "Souza", respectivamente, quando a função for executada.
print("-"*100) 
print("Chamando a função boas_vindas() com os argumentos nome='Carlos' e sobrenome='Oliveira':")
print("-"*100) 
boas_vindas(sobrenome="Oliveira", nome="Carlos") # A função boas_vindas() é chamada aqui com os argumentos nome e sobrenome passados como argumentos nomeados. Isso significa que os parâmetros nome e sobrenome receberão os valores "Carlos" e "Oliveira", respectivamente, quando a função for executada.
print("-"*100) 
print("Fim do programa.")
