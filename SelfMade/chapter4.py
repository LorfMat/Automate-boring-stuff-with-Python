import sys

def collatz(number):
    n = int(number)
    if n%2 == 0:
        n = n//2
        print(str(n), end=' ')
        return n
    else:
        n = n*3 + 1
        print(str(n), end=' '1)
        return n

while True:
    try:
        try:
            
            num = input('Introduzca la pija o salga con CTRL + C: ')
            numero = int(num)
            while numero != 1:
                numero = collatz(numero)
            print()
            
        except ValueError:
            print('No ingreso int')
    except KeyboardInterrupt:
        sys.exit()