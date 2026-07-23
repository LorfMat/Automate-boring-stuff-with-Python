import random

def tiradas100 (lista1):
    #1 es H y 0 es T
    for i in range(100):
        lista1.append(random.randint(0,1))

def streakofsix (lista1):
    rachas = 0
    for i in range(95): #sacamos los 6 del slice
        slice = lista1 [i:i+6]
        suma = sum(slice)
        if suma == 0 or suma == 6:
            return True;
    return False

rd6 = 0

for i in range(10000):
    lista = []
    tiradas100(lista)
    if streakofsix(lista):
        rd6 += 1

print('La probabilidad de sacar 6 caras o cruz en 100 tiradas es ~ %' + str(rd6/10000))