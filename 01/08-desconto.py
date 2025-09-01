preco = float(input('Insira o preço da mercadoria: '))
desc = int(input('Insira o percentual de desconto da mercadoria: '))

percent = preco*(desc/100)

print(f'Valor do desconto: R${percent}')
print(f'Valor final do produto: R${preco-percent}')
