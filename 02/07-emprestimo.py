valorCasa = float(input('Insira o valor da casa '))
sal =  float(input('Insira o seu salário '))
anos = int(input('Insira a quantidade de anos que deseja ficar pagando '))

prest = valorCasa/(anos*12)
porcent = sal*0.30

if prest <= porcent:
    print(f'Sua prestação é de R${prest:.2f}')
else:print('As prestações ultrapassam 30% do seu salário')