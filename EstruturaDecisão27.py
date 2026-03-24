#Declarar 
voltas: float = 0.0
extensão: float = 0.0
tempo: float = 0.0
velocidade: float = 0.0
#Início 
voltas = float(input("Digite o número de voltas:"))
extensão = float(input("Digite a extensão (em metros):"))
tempo = float(input("Digite o tempo (em minutos):"))
if (voltas>0 and extensão>0 and tempo>0):
    velocidade = (voltas*extensão/(tempo*60)) * 3.6
    print ("A velocidade é de:", velocidade, "km/h")
#Fim