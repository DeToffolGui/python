vel = float(input('Qual o velocidade do seu carro? '))

multa = (vel-80)*30

if vel<=80:
    print('Tudo bem!')
else:
    print(f'Você foi multado no valor de {multa}')

