L = [1,2,3,4,5]
print(L[4])  #saída é 4


L = [1,2,3,4,5]
L[4] = -1 
print(L[4]) #elemento do indice 4 vira -1

L = [1,2,3,4,5]
L.insert(0,9) 
print(L) #elemento do indice 0 vira 9

L = [1,2,3,4,5]
L.insert(len(L), 8) 
print(L) #elemento do ultimo indice vira 8

L = [1,2,3,4,5]
L.appeend(777) 
print(L) #inseri elemento no ultimo indice 777

L = [1,2,3,4,5]
L.pop(0) 
print(L) #primeiro elemento é removido

L = [1,2,3,4,5]
L.pop(-1) 
print(L) #último elemento é removido
