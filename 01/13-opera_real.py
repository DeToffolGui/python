num = float(input('Insira um número '))

print(f'A parte inteira desse número é {int(num)}')
print(f'A parte fracionária desse número é {num-int(num):f}')
print(f'Arredondamento para uma casa decimal: {num:.1f}')
print(f'Arredondamento para um inteiro: {num:.0f}')

