numero = int(input('> '))
qtd = 0
soma = 0

while numero != 0:
    qtd += 1
    soma += numero
    numero = int(input('> '))

print(f'Quantidade de números: {qtd}')
print(f'Soma dos números: {soma}')
print(f'Média dos números: {soma/qtd}')
