"""
CPF de teste: 746.824.890-70

74682489070

"""

import re 
import random

print('==================== Bem-Vindo! ====================')

menu = input('Escolha uma opção: \n1 - Gerador de CPF \n2 - Validador de CPF \n \n')

if menu == '1':

    nv_cpf = ''

    for i in range(9):
        nv_cpf += str(random.randint(0, 9))

    
    nv_cpf1 = nv_cpf[:9]
    count1 = 10
    result1 = 0

    for dig in nv_cpf1:
        result1 += int(dig) * count1
        count1 -= 1

    dig1 = (result1 * 10) % 11
    dig1 = dig1 if dig1 <= 9 else 0


    nv_cpf2 = nv_cpf1 + str(dig1)
    count2 = 11
    result2 = 0

    for dig in nv_cpf2:
        result2 += int(dig) * count2
        count2 -= 1

    dig2 = (result2 * 10) % 11
    dig2 = dig2 if dig2 <= 9 else 0

    nv_cpf_fin = f'{nv_cpf1}{dig1}{dig2}'

    print(f'CPF gerado: {nv_cpf_fin}')


elif menu == '2':

    cpf = re.sub(
    r'[^0-9]',
    '',
    input("Digite seu CPF: ")
    )

    valid_cpf1 = cpf[:9]
    count1 = 10
    result1 = 0

    for dig in valid_cpf1:
        result1 += int(dig) * count1
        count1 -= 1

    dig1 = (result1 * 10) % 11
    dig1 = dig1 if dig1 <= 9 else 0


    valid_cpf2 = valid_cpf1 + str(dig1)
    count2 = 11
    result2 = 0

    for dig in valid_cpf2:
        result2 += int(dig) * count2
        count2 -= 1

    dig2 = (result2 * 10) % 11
    dig2 = dig2 if dig2 <= 9 else 0

    cpf_calc = f'{valid_cpf1}{dig1}{dig2}'

    if cpf_calc == cpf:
        print("Este CPF é válido.")
    else:
        print("Este CPF não é válido.")

else:
    print('Insira uma opção válida.')





