def soma(a, b ):
    resultado = a + b
    # print(resultado)
    return resultado #Retorna o resultado para quem chamou

def sub(a, b ):
    resultado = a - b
    # print(resultado)
    return resultado

def mult(a, b ):
    resultado = a * b
    # print(resultado)
    return resultado

def div(a, b ):
    resultado = a / b
    # print(resultado)
    return resultado

# num1 = 5
# num2 = 9
# soma(num1, num2)


num1 = float(input('Informe o número: '))
num2 = float(input('Informe o número: '))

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






