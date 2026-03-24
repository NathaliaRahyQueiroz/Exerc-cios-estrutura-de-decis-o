#Declarar 
preçoAtual: int = 0
media: int = 0
novoPreço: int = 0
#Início
preçoAtual = int(input("Digite o preço atual:"))
media = int(input("Digite a média mensal:"))
if preçoAtual<30 and media<500:
    novoPreço = preçoAtual * 1.1
    print ("O novo preço é igual a:", novoPreço)
elif preçoAtual >= 30 and preçoAtual<80 and media>=500 and media<1000:
    novoPreço = preçoAtual*1.15
    print ("O novo preço é igual a:", novoPreço)
elif preçoAtual>=80 and media>=1000:
    novoPreço = preçoAtual * 0.95
    print ("O novo preço é igual a:", novoPreço)
else: 
    novoPreço = preçoAtual
    print ("O novo preço não mudou")
#Fim