import sys

#dias = int(input('Informe a quantidade de dias: ')) 
dias = int(sys.argv[1])

#km = float(input('Informe a quilometragem: '))
km = float(sys.argv[2])
nome = sys.argv[3]

total = dias * 60 + km * 0.15 
print(f'Total a pagar do {nome}: {total}')#ou print('Total a pagar:', total)