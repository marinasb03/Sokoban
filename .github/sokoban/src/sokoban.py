#Tarea 1
#Me falta documentarlo como nos indican en campus virtual, y pensar en lo del archivo
import hashlib

caracteres_validos = {'#', '@', '$', '.', '*', '+', ' '} # Carácteres válidos

def generar_Id(jugador, cajas):
    cajas_ordenadas = sorted(cajas) #ordeno las cajas
    estado = f"({jugador[0]},{jugador[1]}){cajas_ordenadas}" #creo la cadena que representa el estado (posición jugador y las cajas)
    return hashlib.md5(estado.encode()).hexdigest().upper() #con haslib.md5 genero el identificador 

def nivel_valido(cadena):
    # Contadores
    ContJug = 0 
    ContCajas = 0
    ContObj = 0
    errores = []

    nivel = cadena.split('\n')
    
    for r, row in enumerate(nivel): #bucle para comprobar que no hay carácteres extraños, y que el perímetro esta cerrado
        for c, char in enumerate(row):
            if char not in caracteres_validos:
                errores.append(f"Error: Carácter inválido '{char}' en la posición ({r}, {c})")
            if char == '@':
                ContJug += 1
            if char == '$':
                ContCajas += 1
            if char == '.':
                ContObj += 1
            if char == '*':
                ContCajas += 1
                ContObj += 1
            if char == '+':
                ContJug += 1
                ContObj += 1
        
        if r == 0 or r == len(nivel) - 1:  # Fila superior e inferior
            if not all(char == '#' for char in row.strip()):  # Todos deben ser paredes
                # En vez saltar error, lo he cambiado para que se convierta en pared
                nivel[r] = '#' * len(row.strip())
        else:
            # Verificamos las filas intermedias (extremos)
            if row and (row[0] != '#' or row[-1] != '#'):  # Los extremos deben ser paredes
                # Añadir las paredes en los extremos
                nivel[r] = f"#{row[1:-1]}#"

                #Por si acaso no hace falta rellenarlo, y vale con saltar el error

#        if r == 0 or r == len(nivel) - 1:  # Fila superior e inferior
 #           if not all(char == '#' for char in row.strip()):  # Todos deben ser paredes
  #              errores.append(f"Error: El perímetro no está cerrado en la fila {r}")
   #     else:  # Filas intermedias
    #        if row and (row[0] != '#' or row[-1] != '#'):  # Los extremos deben ser paredes
     #           errores.append(f"Error: El perímetro no está cerrado en la fila {r}")

    # Controlo que solo haya un jugador
    if ContJug != 1:
        errores.append(f"Error: Debe haber exactamente 1 jugador. Hay {ContJug}")

    # Controlo que el número de cajas sea igual al número de objetivos
    if ContCajas != ContObj:
        errores.append(f"Error: El número de cajas ({ContCajas}) no coincide con el número de objetivos ({ContObj})")

    return errores

#Con este método lo que hago es crear las listas y llenarlas con los elemententos que haya
def interpretacion(cadena):
    nivel = cadena.split('\n')
    filas = len(nivel)
    columnas = max(len(row) for row in nivel)

    paredes = []
    objetivos = []
    jugador = None
    cajas = []

    for r, row in enumerate(nivel):
        for c, char in enumerate(row):
            if char == '#':
                paredes.append((r, c))
            elif char == '.':
                objetivos.append((r, c))
            elif char == '@':
                jugador = (r, c)
            elif char == '$':
                cajas.append((r, c))
            elif char == '*':
                objetivos.append((r, c))
                cajas.append((r, c))
            elif char == '+':
                objetivos.append((r, c))
                jugador = (r, c)

    return filas, columnas, paredes, objetivos, jugador, cajas

#Este método lo que quiero que haga es que muestre la información que me piden en la tarea
def informacion(cadena): 

    valido = nivel_valido(cadena)

    if valido:
        for error in valido:
            print(error)
        return  

    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(cadena)

    print(f"ID:{generar_Id(jugador, cajas)}")
    print(f"Rows:{filas}")
    print(f"Colums:{columnas}")
    print(f"Walls:{paredes}")
    print(f"Targets:{objetivos}")
    print(f"Player: {jugador}")
    print(f"Boxes:{cajas}")

def main():
    # Nivel de la tarea1, aqui debo pensar una manera de que se pueda meter bajo terminal y que sea un txt también, para esta tarea sirve de esta forma
    cadena = '''###########
####  .#  #
#### # $. #
####  $#  #
#@$.   ## #
#   ###   #
#   ###   #
###########'''

# prubeas a parte
    #cadena= ''' #########   
    ##   #   #
    # #  #@#   #
    # # 
    # $#
    # ## # # # #
    #  #   #   #
    #  ##   #  #
    #  #  #    #
    #  #.#
    #  ####  ###
    #     ####'''
    
    informacion(cadena)

main()




