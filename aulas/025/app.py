# Parametros das funções, são variáveis que recebem valores quando a função é chamada. Esses valores são chamados de argumentos.
def boas_vindas(nome): # A função boas_vindas() é definida aqui. Ela recebe um parâmetro chamado nome, que será usado dentro da função. Chama-se define de definir.
    print(f"Olá, {nome}!") # O parâmetro nome é usado aqui para personalizar a mensagem de boas-vindas.
    print("Seja bem-vindo(a) ao nosso programa!")

print("Chamando a função boas_vindas() com o argumento 'João':")
print("--------------------------------------------------")
boas_vindas("João") # A função boas_vindas() é chamada aqui com o argumento "João". Isso significa que o parâmetro nome receberá o valor "João" quando a função for executada. Chama-se de invocar ou chamar a função
print("--------------------------------------------------")
print("Chamando a função boas_vindas() com o argumento 'Maria':")
print("--------------------------------------------------")
boas_vindas("Maria") # A função boas_vindas() é chamada aqui com o argumento "Maria". Isso significa que o parâmetro nome receberá o valor "Maria"
print("--------------------------------------------------")
print("Fim do programa.")