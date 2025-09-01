a1 = int(input('Insira o primeiro lado: '))
a2 = int(input('Insira o segundo lado: '))
a3 = int(input('Insira o terceiro lado: '))

if a1+a2+a3 > 180:
    print('Triângulo inválido')
else:
    if a1==a2 and a2==a3 and a1==a3:
        print('Triângulo Equilátero')
    else:
        if a1==a2 and a2!=a3 or a1==a3 and a3!=a2 or a2==a3 and a3!=a1:
            print('Triângulo Isosceles')
        else:
            print('Triângulo Escaleno')