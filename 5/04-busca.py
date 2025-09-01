import sys

valor = int(sys.argv[1])
lista = []

for n in sys.argv[2:]: #para cada valor n nessa lista a partir do indice 2(foreach)
    lista.append(int(n)) #add no vetor

def busca(vetor, v):
    for i in range(len(vetor)):
        if vetor[i] == v:
            return i
    return -1


index = busca(lista, valor)

if index == -1:
    print(f'Valor não encontrado')
else:
    print(f'valor encontrado no indice {index}')