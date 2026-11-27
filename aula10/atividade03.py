# Importando Bibliotecas
import random # Números aleatórios
import subprocess
from auxiliar.operacoes import soma, sub, mult, div


# def soma(a, b ):
#     resultado = a + b
#     return resultado #Retorna o resultado para quem chamou

# def sub(a, b ):
#     resultado = a - b
   
#     return resultado

# def mult(a, b ):
#     resultado = a * b
    
#     return resultado

# def div(a, b ):
#     resultado = a / b
  
#     return resultado

## num1 = float(input('Informe o número: '))
# num2 = float(input('Informe o número: '))
subprocess.run('cls', shell=True)
num1 = random.randint(10, 100)
num2 = random.randint(1, 10)
print(f'Número {num1} e número {num2}')

print("""
[2] - Soma
[3] - Subtração
[4] - Multiplicação
[5] - Divisão
""")    
opcao = (int(input('Informe a opção: ')))

match opcao:
    case 2 :
        resultado = soma (num1, num2)
        print(f'\nResultado é:  {resultado}')
    case 3 :
        resultado = sub (num1, num2)
        print(f'\nResultado:  {resultado}')
    case 4 :
        resultado = mult (num1, num2)
        print(f'\nResultado:  {resultado}')
    case 5 :
        resultado = div (num1, num2)
        print(f'\nResultado:  {resultado}')
    

    case _:
        print('Opção Inválida!!')






