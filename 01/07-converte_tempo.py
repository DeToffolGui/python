dias = int(input('Insira quantidade de dias: '))
horas = int(input('Insira quantidade de horas: '))
min = int(input('Insira quantidade de minutos: '))
seg = int(input('Insira quantidade de segundos: '))

horas += dias*24
min += horas*60
seg += min*60

print(f'Resultado em segundos: {seg}')