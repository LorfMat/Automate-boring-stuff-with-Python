import time, sys
ancho = 1
contador = 1
indent_increasing = True  # Whether the indentation is increasing or not

try:
    while True:  # The main program loop
        print('-'*ancho)
        time.sleep(0.1) # Pause for 1/10th of a second.

        if indent_increasing:
            # Increase the number of spaces:
            ancho += contador*2 + 1
            contador += 1
            if ancho == 64:
                # Change direction:
                indent_increasing = False
                contador -= 1
        else:
            # Decrease the number of spaces:
            ancho -= contador*2 + 1
            if contador > 1:
                contador -= 1
            if ancho == 1:
                # Change direction:
                indent_increasing = True
except KeyboardInterrupt:
    sys.exit()