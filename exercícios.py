#Exercício 1: Verificação de Qualidade de Dados
#Você está analisando um conjunto de dados de vendas e precisa garantir que todos os registros tenham valores positivos para quantidade e preço. 
#Escreva um programa que verifique esses campos e imprima "Dados válidos" se ambos forem positivos ou "Dados inválidos" caso contrário.
quantidade = int(input("Por favor digite a quantidade de produtos: "))
preco = float(input("Por favor digite o preço dos produtos: "))
if quantidade > 0 and preco > 0:
    print("valores Positivos")
elif quantidade ==0  or preco ==0:
    print("O valor não pode ser 0.")
else:
    print("Dados negativos por favor insira dados validos")

#Exercício 2: Classificação de Dados de Sensor
#Imagine que você está trabalhando com dados de sensores IoT. Os dados incluem medições de temperatura.
#Você precisa classificar cada leitura como 'Baixa', 'Normal' ou 'Alta'. Considerando que:
#Temperatura < 18°C é 'Baixa'
#Temperatura >= 18°C e <= 26°C é 'Normal'
#Temperatura > 26°C é 'Alta'
temperatura = float(input("Digite a temperatura: "))
if temperatura < 18:
    print("Temperatura Baixa")
elif temperatura >=18 and temperatura <= 26:
    print("Temperatura Normal")
else:
    print("Temperatura Alta")

#Exercício 3: Filtragem de Logs por Severidade
#Você está analisando logs de uma aplicação e precisa filtrar mensagens com severidade 'ERROR'. 
#Dado um registro de log em formato de dicionário como log = {'timestamp': '2021-06-23 10:00:00', 'level': 'ERROR', 'message': 'Falha na conexão'}
#escreva um programa que imprima a mensagem se a severidade for 'ERROR'.
log = {'timestamp': '2021-06-23 10:00:00', 'level': 'ERROR', 'message': 'Falha na conexão'}
if log['level'] == 'ERROR':
    print(log['message'])

#Exercício 4: Validação de Dados de Entrada
#Antes de processar os dados de usuários em um sistema de recomendação,
#você precisa garantir que cada usuário tenha idade entre 18 e 65 anos e tenha fornecido um email válido. 
#Escreva um programa que valide essas condições e imprima "Dados de usuário válidos" ou o erro específico encontrado.
idade = int(input("Digite sua idade: "))
email = input("Digite seu email: ")

if idade >=18 and idade <=65:
    print("Idade ok")
elif "@" not in email or "." not in email:
    print("Email inválido")
else:
    print("Dados de usuário válidos")


lista_de_alunos = ["Leandro", "Barbosa", "Thomaz"]
for i in lista_de_alunos:
    print(i)
