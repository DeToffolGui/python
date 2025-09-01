l1 = int(input('Insira o primeiro lado: '))
l2 = int(input('Insira o segundo lado: '))
l3 = int(input('Insira o terceiro lado: '))

if (l1+l2) > l3 and (l1+l3) > l2 and (l3+l2) > l1:
    print('Triângulo formado')
else:
    print('Triângulo inválido')
