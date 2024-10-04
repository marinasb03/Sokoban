#/*********************************************************************
#*
#* Nombre de la clase: sokoban.py
#* Nombre del/los autores: Marina
#* Fecha de creación/lanzamiento: 01/10/2024
#* Versión de la clase: 1.0
#*
#* Descripción de la clase: 
#* Esta clase proporciona las funcionalidades necesarias para validar y analizar 
#* niveles del juego Sokoban. Incluye los métodos para verificar que un nivel es válido, 
#* generar un identificador único para el estado del nivel, interpretar los elementos 
#* del nivel y mostrar la información.
#*
#**********************************************************************/
import hashlib
caracteres_validos = {'#', '@', '$', '.', '*', '+', ' '} # Carácteres válidos, es una cadena con los carácteres que se permiten en el tablero de sokoban

#/*********************************************************************
#*
#* Nombre del método: generar_Id
#*
#* Descripción del método: 
#* Este método genera un identificador único para el nivel de Sokoban basado en 
#* la posición del jugador y las cajas. Ordena las posiciones de las cajas y 
#* crea una cadena que representa el estado actual del nivel, luego genera un 
#* hash MD5 en formato hexadecimal en mayúsculas.
#*
#* Argumentos de entrada: 
#* - jugador: posición del jugador.
#* - cajas : posición de las cajas.
#*
#* Valor de retorno: 
#* - El identificador único del nivel, generado usando el algoritmo MD5.
#*
#**********************************************************************/

def generar_Id(jugador, cajas):
    cajas_ordenadas = sorted(cajas) #con la función sorted, ordeno las cajas según la posición
    estado = f"({jugador[0]},{jugador[1]}){cajas_ordenadas}" #creo la cadena que representa el estado (posición jugador y cajas)
    return hashlib.md5(estado.encode()).hexdigest().upper() #con haslib.md5 genero el identificador, encode lo convierte en bytes, hexdigest en hexadecimal y upper pone en mayúscula la cadena

#/*********************************************************************
#*
#* Nombre del método: nivel_valido
#*
#* Descripción del método: 
#* Este método controla que el nivel de Sokoban sea correcto. Verifica que solo hay 
#* un jugador, que el número de cajas coincide con el número de objetivos, y que 
#* los caracteres del nivel son válidos. Además, asegura que el perímetro del nivel 
#* esté cerrado con paredes, lo cual si no se cumple se autorellena para seguir con normalidad.
#*
#* Argumentos de entrada: 
#* - cadena: La representación en texto del nivel de Sokoban.
#*
#* Valor de retorno: 
#* - lista: Lista de errores encontrados durante la validación. Si la lista está vacía, 
#* el nivel es válido.
#*
#**********************************************************************/

def nivel_valido(cadena):
    # Contadores
    ContJug = 0 
    ContCajas = 0
    ContObj = 0
    errores = []

    nivel = cadena.split('\n') #con split divido la cadena en partes
    
    for r, row in enumerate(nivel): #bucle para comprobar que no hay carácteres extraños, y cerrar el perímetro si fuera necesario
        for c, char in enumerate(row): #enumerate itera sobre todos los elementos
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

#/*********************************************************************
#*
#* Nombre del método: interpretacion
#*
#* Descripción del método: 
#* Este método analiza una cadena que representa el nivel de Sokoban y extrae 
#* la información sobre el nivel, como el número de filas, columnas, 
#* las posiciones de las paredes, objetivos, jugador y cajas. La función convierte 
#* la representación en texto en una lista de coordenadas para cada elemento.
#*
#* Argumentos de entrada: 
#* - cadena: La representación en texto del nivel de Sokoban, con cada fila 
#* separada por saltos de línea.
#*
#* Valor de retorno: 
#* - tupla: Una tupla con los siguientes elementos:
#*   - filas (int): Número total de filas en el nivel.
#*   - columnas (int): Número total de columnas en el nivel.
#*   - paredes (list): Lista de tuplas con las coordenadas (fila, columna) de las paredes.
#*   - objetivos (list): Lista de tuplas con las coordenadas (fila, columna) de los objetivos.
#*   - jugador (tuple): Coordenadas (fila, columna) del jugador.
#*   - cajas (list): Lista de tuplas con las coordenadas (fila, columna) de las cajas.
#*
#**********************************************************************/

def interpretacion(cadena):
    nivel = cadena.split('\n')
    filas = len(nivel) #con len saco el número de filas
    columnas = max(len(row) for row in nivel) #con max y len saco el número máximo de columnas que alcanzan las filas

    paredes = []
    objetivos = []
    jugador = None
    cajas = []

    for r, row in enumerate(nivel): #recorro el nivel y voy añadiendo los caracteres según sean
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

#/*********************************************************************
#*
#* Nombre del método: informacion
#*
#* Descripción del método: 
#* Este método muestra la información requerida del nivel de Sokoban, como el 
#* identificador único, el número de filas, columnas, paredes, objetivos, jugador 
#* y cajas. Además, valida el nivel y, en caso de errores, los muestra antes de 
#* procesar la información. Si el nivel es válido, imprime los detalles.
#*
#* Argumentos de entrada: 
#* - cadena: La representación en texto del nivel de Sokoban, con cada fila 
#* separada por saltos de línea.
#*
#* Valor de retorno: 
#* - Imprime la información sobre el nivel 
#* o los errores encontrados durante la validación.
#*
#**********************************************************************/

def informacion(cadena): 

    valido = nivel_valido(cadena)

    if valido: #recorre si hay algún error
        for error in valido:
            print(error)
        return  

    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(cadena) #añado la información con sus caracteres correspondientes
    
    #Se imprime la información
    print(f"ID:{generar_Id(jugador, cajas)}")
    print(f"Rows:{filas}")
    print(f"Colums:{columnas}")
    print(f"Walls:{paredes}")
    print(f"Targets:{objetivos}")
    print(f"Player: {jugador}")
    print(f"Boxes:{cajas}")

#/*********************************************************************
#*
#* Nombre del método: main
#*
#* Descripción del método: 
#* Este método es el punto de entrada principal del programa.
#*
#* Argumentos de entrada: 
#* - No recibe argumentos.
#*
#* Valor de retorno: 
#* - Este método no devuelve ningún valor.
#*
#**********************************************************************/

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




