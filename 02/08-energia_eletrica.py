import sys

kwh = float(sys.argv[1])
tipo = sys.argv[2]
taxa = 0
if tipo == 'R' or tipo == 'r':
    if kwh <= 500:
        taxa = 0.4
    else:
        taxa = 0.65
if tipo.upper() == 'C':
    if kwh <= 1000:
        taxa = 0.55
    else:
        taxa = 0.6
if tipo == 'I' or tipo == 'i':
    if kwh <= 5000:
        taxa = 0.57
    else:
        taxa = 0.68

print(f'Total a pagar {kwh * taxa}')
    