#Declarar 
a: int = 0
b: int = 0
#Início 
a = int(input("Digite o valor de a:"))
b = int(input("Digite o valor de b:"))
if a>b and a%b==0:
    print (a,"(maior valor) é múltiplo de", b)
elif b>a and b%a==0:
    print(b, "(maior valor) é múltiplo de", a)
#Fim