
impares = []
i = 0

for n in range(40):
    
    if n%2 != 0:
        impares.append(n)
        i += 1

print(impares)

while len(impares) < 20:
    impares.append(valor)
    valor += 2

print(impares)

def primo(n):
    for i in range(2,n):
        if n%i == 0:
            return False
        
    return True

primos = []
valor = 2

while len(primos) < 20:
    if primo(valor):
        primos.append(valor)
    valor+=1

print (primos)