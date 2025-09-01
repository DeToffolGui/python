n1 = int(input('Insira o primeiro número'))
n2 = int(input('Insira o segundo número'))

op = input('Qual operação deseja realizar?')

if op == '+':
    print(f'A soma dos números é {n1+n2}')
else:
    if op == '-':
        print(f'A subtração dos números é {n1-n2}')
    else:
        if op == '*':
            print(f'A multiplicação dos números é {n1*n2}')
        else:
            if op =='/' and n2 != 0:
                print(f'A divisão dos números é {n1/n2}')
            else: print('Valor inválido')