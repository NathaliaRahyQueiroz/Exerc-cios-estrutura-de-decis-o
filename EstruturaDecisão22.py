#Declaração das variáveis 
a: int = 0
b: int = 0 
#Início 
a = int(input("Digite o valor de a:"))
b = int(input("Digite o valor de b:"))
if a!=b and b<a:
    print ("Os valores em ordem crescente ficam:", b, "e", a)
elif a!=b and a<b:
    print ("Os valores em ordem crescente ficam:", a, "e", b) 
#Fim