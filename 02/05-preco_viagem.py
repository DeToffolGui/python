dist = float(input('Qual a distância que pretende percorrer? '))

if dist <= 200:
    print(f'O preço da passagem é de R${(dist*0.50):.2f}')
else:
    print(f'O preço da passagem é de R${(dist*0.45):.2f}')