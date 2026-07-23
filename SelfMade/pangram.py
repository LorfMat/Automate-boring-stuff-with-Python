def is_pangram(sentencia):
    abcd = ('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z')
    flags = [0]*26

    for i in sentencia.lower():
        if i.isalpha():    #Verifico que sea un caracter y no cualquier otra cosa
            for j in range(len(abcd)): #Recorrer el abcedario
                if i == abcd[j] and flags[j] == 0: #Corroboro con cada letra y si no tengo nada en esa poisicion 
                    flags[j] = 1
                    break #Paso a la siguiente letra
    return sum(flags) == 26

print(is_pangram("The quick brown fox jumps over the lazy dog"))  # True
print(is_pangram("Pack my box with five dozen liquor jugs"))     # True (otro pangrama)
print(is_pangram("Hola mundo"))                                  # False
print(is_pangram("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))                  # True
print(is_pangram("¡Hola! ¿Cómo estás?"))                         # False (le faltan muchas)