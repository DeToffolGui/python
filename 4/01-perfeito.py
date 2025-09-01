import sys

n = int(sys.argv[1]) 

def perfeito(valor):
    soma = 1
    divisores = '1 '

    for i in range(2, valor):
        if n%i == 0:
            soma += i
            divisores += str(i) + ' '
    
    if n==soma:
        return True, divisores
    else:
        return False
    
resultado, divisores = perfeito(n)

if perfeito(n):
    print(f'{n} é perfeito')
else:
    print(f'{n} não é perfeito')