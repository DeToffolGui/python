sal = float(input('Insira o salário '))

if sal>1250.00:
    print(f'Teve um aumento para R${(sal*1.10):.2f}')
else:
    print(f'Teve um aumento para R${(sal*1.15):.2f}')