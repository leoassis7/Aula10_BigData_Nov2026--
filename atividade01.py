def calcula_multa(p):
    ex = p - META
    m = ex * 4
    return m, ex


#Início do código
META = 100

pesca = float(input('Informe o peso total pescado: '))

# multa = float(input('Informe o salário: '))

if pesca > META:
        #chama a função p/ bonus(b) de 10%
    multa, ex = calcula_multa(pesca)
    print(f'\nValor da multa é de: R$ {multa}')
    print(f'O peso excedente é de:  {ex}')

else:
    print('Sem multa')
    