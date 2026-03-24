#Declarar
tipo: float = 0.0
valor: float = 0.0
valorCorrigido: float = 0.0
#Início 
tipo = float(input("Digite o tipo de investimento, 1 para poupança e 2 para renda fixa:"))
valor = float(input("Digite o valor do inventimento:"))
if tipo==1:
    valorCorrigido = valor * 1.03
elif tipo ==2:
    valorCorrigido = valor * 1.05
print("O valor corrigido em 30 dias é de:", valorCorrigido)
#Fim