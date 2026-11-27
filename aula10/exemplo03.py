import random # Números aleatórios
import subprocess
from auxiliar.funcoes import dobro, triplo, quadrado

# def dobro(a ):
#     resultado = 2 * a
#     # print(resultado)
#     return resultado #Retorna o resultado para quem chamou

# def triplo(a ):
#     resultado = 3 * a
#     # print(resultado)
#     return resultado

# def quadrado(a ):
#     resultado = a ** 2
#     # print(resultado)
#     return resultado

# num1 = 5
# num2 = 9
# soma(num1, num2)

subprocess.run('cls', shell=True)
num1 = random.randint(1, 100)

print(f'Número {num1} ')


print("""
[2] - Dobro
[3] - Triplo
[4] - Quadrado 
""")    
opcao = (int(input('Informe a opção: ')))

match opcao:
    case 2 :
        resultado = dobro (num1)
        print(f'\nO dobro é:  {num1}')
    case 3 :
        resultado  = triplo(num1)
        print(f'\nO triploé:  {num1}')
    case 4 :
        resultado = quadrado (num1)
        print(f'\nO quadrado é:  {num1}')

    case _:
        print('Opção Inválida!!')



print(f'Resultado: {resultado}')


