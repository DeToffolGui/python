salMin = float(input('Insira o salário mínimo: '))
KWh = float(input('Insira quantos KWh foram consumidos: '))

KWhVal = salMin/5
conta = KWh*KWhVal
contaComDesconto = conta*0.85

print(f'O valor de cada KW é de {KWhVal}')
print(f'O valor da conta de energia é de {conta}')
print(f'O valor a ser pago com desconto é de {contaComDesconto}')