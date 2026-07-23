def get_end_coordinates(direcciones):
    coords=[0,0]
    for i in direcciones:
        if i == 'n':
            coords[1] += 1
        elif i == 'w':
            coords[0] -= 1
        elif i == 's':
            coords[1] -= 1
        else:
            coords[0] += 1
    return coords

lista = []

while True:
    coord = input('Ingrese N, W, E, S, sus respectivas minusculas o enter para salir/terminar: ').lower()
    if coord not in ['n','s','w','e','']:
        print('No ingreso un valor dentro de lo solicitado')
        continue
    elif coord == '':
        break
    else:
        lista.append(coord.lower())

if len(lista) != 0:
    print('Las coordenadas son: ' + str(get_end_coordinates(lista)))