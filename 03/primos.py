import sys

#n = int(sys.argv[1])
n = int(input())
primo = True

for i in range(2, n):#define a variavel de controle com seu começo e fim (2, n, -1) -> decrementa
    if n % i == 0:
        primo = False
        break

if primo:
    print('PRIMO')
else:
    print('NÃO PRIMO')
    