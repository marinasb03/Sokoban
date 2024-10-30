#/*********************************************************************
#*
#* Nombre de la clase: sokoban.py
#* Nombre del/los autores: Marina Sobrino Blanco
#* Fecha de creación/lanzamiento: 01/10/2024
#* Versión de la clase: 1.0
#*
#* Descripción de la clase: 
#* Esta clase proporciona las funcionalidades necesarias para validar y analizar 
#* niveles del juego Sokoban.
#*
#**********************************************************************/

import sys
import hashlib

# Caracteres válidos para el tablero
caracteres_validos = {'#', '@', '$', '.', '*', '+', ' '}

#TAREA 1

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
#* - posición del jugador.
#* - posición de las cajas.
#*
#* Valor de retorno: 
#* - El identificador único del nivel, generado usando el algoritmo MD5.
#*
#**********************************************************************/

def generar_Id(jugador, cajas):
    cajas_ordenadas = sorted(cajas) # Ordenar las cajas por posición
    cajas_cadena = f"[{','.join(f'({c[0]},{c[1]})' for c in cajas_ordenadas)}]"
    estado = f"({jugador[0]},{jugador[1]}){cajas_cadena}"
    return hashlib.md5(estado.encode()).hexdigest().upper()  # Generar el ID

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
#* - La representación en texto del nivel de Sokoban, como cadena.
#*
#* Valor de retorno: 
#* - Lista de errores encontrados durante la validación. Si la lista está vacía, 
#* el nivel es válido.
#*
#**********************************************************************/

def nivel_valido(cadena):
    # Contadores
    ContJug = 0 
    ContCajas = 0
    ContObj = 0
    errores = []

    nivel = cadena.split('\n')
    # Comprobar cada fila del nivel
    for r, row in enumerate(nivel):
        for c, char in enumerate(row):
            if char == '\n':
                continue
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

        # Cerrar el perímetro solo si no es una pared, sin afectar filas internas
        for r, row in enumerate(nivel):
        # Filas superior e inferior: deben ser completamente paredes
            if r == 0 or r == len(nivel) - 1:
        # Verifica que la fila superior e inferior estén cerradas
                if any(char != '#' for char in row.strip()):  
                    nivel[r] = '#' * len(row.strip())
            else:
        # Cierra solo los extremos de las filas intermedias, si no son paredes
                if row and row[0] != '#':
                    nivel[r] = f"#{row[1:]}"
                if row and row[-1] != '#':
                    nivel[r] = f"{nivel[r][:-1]}#"

        # Cerrar el perímetro si no es una pared
        #if r == 0 or r == len(nivel) - 1:  # Filas superior e inferior
         #   if not all(char == '#' for char in row.strip()):  # Todos deben ser paredes
          #      nivel[r] = '#' * len(row.strip())
        #else:
            # Verificar extremos de filas intermedias
         #   if row and (row[0] != '#' or row[-1] != '#'):  # Los extremos deben ser paredes
          #      nivel[r] = f"#{row[1:-1]}#"

    # Verificar que solo haya un jugador
    if ContJug != 1:
        errores.append(f"Error: Debe haber exactamente 1 jugador. Hay {ContJug}")

    # Verificar que el número de cajas sea igual al número de objetivos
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
#* - La representación en texto del nivel de Sokoban, con cada fila 
#* separada por saltos de línea.
#*
#* Valor de retorno: 
#* - Una lista con los siguientes elementos:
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
    filas = len(nivel)  # Número de filas
    columnas = max(len(row) for row in nivel)  # Número máximo de columnas

    paredes = []
    objetivos = []
    jugador = None
    cajas = []

    # Interpretar los caracteres en el nivel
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
#* - La representación en texto del nivel de Sokoban, con cada fila 
#* separada por saltos de línea.
#*
#* Valor de retorno: 
#* - Imprime la información sobre el nivel 
#* o los errores encontrados durante la validación.
#*
#**********************************************************************/

def informacion(cadena): 
    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(cadena)  # Obtener información del nivel
    
    identificador=generar_Id(jugador, cajas)
    valido = nivel_valido(cadena)

    if valido:  # Si hay errores, imprimirlos
        for error in valido:
            print(error)
        return  

   
    # Imprimir la información
    #print(f"ID:{generar_Id(jugador, cajas)}")
    print(f"ID:{identificador}")
    print(f"Rows:{filas}")
    print(f"Columns:{columnas}")
    print(f"Walls:{paredes}")
    print(f"Targets:{objetivos}")
    print(f"Player: {jugador}")
    print(f"Boxes:{cajas}")


#TAREA 2

#/*********************************************************************
#*
#* Nombre del método: es_posicion_valida
#*
#* Descripción del método: 
#* Este método verifica si una posición dada dentro del mapa es válida para 
#* que el jugador o una caja se muevan hacia ella. La posición es válida si 
#* está dentro de los límites del mapa y no contiene una pared ('#').
#*
#* Argumentos de entrada: 
#* - Lista de cadenas que representan el mapa de Sokoban.
#* - Índice de la fila de la posición a verificar.
#* - Índice de la columna de la posición a verificar.
#*
#* Valor de retorno: 
#* - True si la posición es válida, es decir, no contiene una pared y está 
#* dentro de los límites del mapa; de lo contrario, False.
#*
#**********************************************************************/

def es_posicion_valida(mapa, fila, columna): #valido la posición en el mapa
    
    if 0 <= fila < len(mapa) and 0 <= columna < len(mapa[0]):
        return mapa[fila][columna] != '#'
    return False

#/*********************************************************************
#*
#* Nombre del método: mover
#*
#* Descripción del método: 
#* Este método mueve el jugador en una dirección dada en el mapa de Sokoban. 
#* Si el movimiento incluye una caja, también se verifica y desplaza la caja 
#* a la posición correspondiente, siempre que sea una posición válida. La 
#* dirección de movimiento es especificada por un carácter en minúscula (solo 
#* mueve al jugador) o en mayúscula (mueve al jugador y una caja).
#*
#* Argumentos de entrada: 
#* - Lista de cadenas que representan el mapa de Sokoban.
#* - Caracter que representa la dirección ('u', 'd', 'l', 'r' 
#* en minúscula para mover solo el jugador y 'U', 'D', 'L', 'R' en mayúscula 
#* para mover jugador y caja).
#*
#* Valor de retorno: 
#* - Un nuevo mapa de Sokoban representado como una lista de cadenas con las 
#* posiciones actualizadas tras el movimiento.
#*
#**********************************************************************/
def mover(mapa, direccion, jugador):
    # Crear una copia del mapa inicial para trabajar
    mapa_copia = [list(fila) for fila in mapa]
    jugador_fila, jugador_columna = jugador

    direccion_movimiento = {
        'u': (-1, 0), 'd': (1, 0),
        'l': (0, -1), 'r': (0, 1),
        'U': (-1, 0), 'D': (1, 0),
        'L': (0, -1), 'R': (0, 1),
    }

    df, dc = direccion_movimiento[direccion]
    nueva_fila = jugador_fila + df
    nueva_columna = jugador_columna + dc

    # Verificar si se puede mover
    if direccion.islower():  # Movimiento del jugador
        if mapa_copia[nueva_fila][nueva_columna] in [' ', '.']:  # Espacio vacío o objetivo
            # Actualizar posición del jugador
            if mapa_copia[jugador_fila][jugador_columna] == '@':
                mapa_copia[jugador_fila][jugador_columna] = ' '
            else:
                mapa_copia[jugador_fila][jugador_columna] = '.'

            mapa_copia[nueva_fila][nueva_columna] = '@' if mapa_copia[nueva_fila][nueva_columna] == ' ' else '+'

    elif direccion.isupper():  # Movimiento que involucra una caja
        if mapa_copia[nueva_fila][nueva_columna] in ['$', '*']:  # Si hay una caja
            nueva_fila_caja = nueva_fila + df
            nueva_columna_caja = nueva_columna + dc

            if mapa_copia[nueva_fila_caja][nueva_columna_caja] in [' ', '.']:  # La caja puede moverse
                # Mover la caja
                if mapa_copia[jugador_fila][jugador_columna] == '@':
                    mapa_copia[jugador_fila][jugador_columna] = ' '
                else:
                    mapa_copia[jugador_fila][jugador_columna] = '.'

                mapa_copia[nueva_fila][nueva_columna] = '@' if mapa_copia[nueva_fila][nueva_columna] == '$' else '+'
                mapa_copia[nueva_fila_caja][nueva_columna_caja] = '*' if mapa_copia[nueva_fila_caja][nueva_columna_caja] == '.' else '$'

    return [''.join(fila) for fila in mapa_copia]

def mover2(mapa, direccion, jugador):
    # Crear una copia del mapa inicial para trabajar
    mapa_copia = [list(fila) for fila in mapa]
    jugador_fila, jugador_columna = jugador

    direccion_movimiento = {
        'u': (-1, 0), 'd': (1, 0),
        'l': (0, -1), 'r': (0, 1),
        'U': (-1, 0), 'D': (1, 0),
        'L': (0, -1), 'R': (0, 1),
    }

    df, dc = direccion_movimiento[direccion]
    nueva_fila = jugador_fila + df
    nueva_columna = jugador_columna + dc

    # Verificar si se puede mover
    if mapa_copia[nueva_fila][nueva_columna] in [' ', '.']:  # Espacio vacío o objetivo
        # Actualizar posición del jugador
        if mapa_copia[jugador_fila][jugador_columna] == '@':
            mapa_copia[jugador_fila][jugador_columna] = ' '
        else:
            mapa_copia[jugador_fila][jugador_columna] = '.'

        mapa_copia[nueva_fila][nueva_columna] = '@' if mapa_copia[nueva_fila][nueva_columna] == ' ' else '+'
        
    elif mapa_copia[nueva_fila][nueva_columna] in ['$', '*']:  # Si hay una caja
        nueva_fila_caja = nueva_fila + df
        nueva_columna_caja = nueva_columna + dc
        
        if mapa_copia[nueva_fila_caja][nueva_columna_caja] in [' ', '.']:  # La caja puede moverse
            # Mover la caja
            if mapa_copia[jugador_fila][jugador_columna] == '@':
                mapa_copia[jugador_fila][jugador_columna] = ' '
            else:
                mapa_copia[jugador_fila][jugador_columna] = '.'

            mapa_copia[nueva_fila][nueva_columna] = '@' if mapa_copia[nueva_fila][nueva_columna] == '$' else '+'
            mapa_copia[nueva_fila_caja][nueva_columna_caja] = '*' if mapa_copia[nueva_fila_caja][nueva_columna_caja] == '.' else '$'

    return [''.join(fila) for fila in mapa_copia]

def mover1(mapa, direccion, jugador):

    mapa = [list(fila) for fila in mapa]  
    jugador_fila, jugador_columna = jugador
    
    direccion_movimiento = {
        'u': (-1, 0), 'd': (1, 0),
        'l': (0, -1), 'r': (0, 1),
        'U': (-1, 0), 'D': (1, 0),
        'L': (0, -1), 'R': (0, 1),
    }
    
    df, dc = direccion_movimiento[direccion]
    nueva_fila = jugador_fila + df
    nueva_columna = jugador_columna + dc

   
    if direccion.islower():  
       
        if es_posicion_valida(mapa, nueva_fila, nueva_columna):
            
            if mapa[nueva_fila][nueva_columna] == ' ' or mapa[nueva_fila][nueva_columna] == '.':
                # Actualiza posiciones
                if mapa[jugador_fila][jugador_columna] == '@':
                    mapa[jugador_fila][jugador_columna] = ' '
                elif mapa[jugador_fila][jugador_columna] == '+':
                    mapa[jugador_fila][jugador_columna] = '.'
                if mapa[nueva_fila][nueva_columna] == '.':
                    mapa[nueva_fila][nueva_columna] = '+'
                else:
                    mapa[nueva_fila][nueva_columna] = '@'

    elif direccion.isupper():  

        if es_posicion_valida(mapa, nueva_fila, nueva_columna) and (mapa[nueva_fila][nueva_columna] == '$' or mapa[nueva_fila][nueva_columna] == '*'):
            nueva_fila_caja = nueva_fila + df
            nueva_columna_caja = nueva_columna + dc
            if es_posicion_valida(mapa, nueva_fila_caja, nueva_columna_caja) and (mapa[nueva_fila_caja][nueva_columna_caja] == ' ' or mapa[nueva_fila_caja][nueva_columna_caja] == '.'):
                
                if mapa[jugador_fila][jugador_columna] == '@':
                    mapa[jugador_fila][jugador_columna] = ' '
                elif mapa[jugador_fila][jugador_columna] == '+':
                    mapa[jugador_fila][jugador_columna] = '.'
                if mapa[nueva_fila][nueva_columna] == '$':
                    mapa[nueva_fila][nueva_columna] = '@'
                else:
                    mapa[nueva_fila][nueva_columna] = '+'
                if mapa[nueva_fila_caja][nueva_columna_caja] == '.':
                    mapa[nueva_fila_caja][nueva_columna_caja] = '*'
                else:
                    mapa[nueva_fila_caja][nueva_columna_caja] = '$'
   
    return [''.join(fila) for fila in mapa]  

#/*********************************************************************
#*
#* Nombre del método: sucesores
#*
#* Descripción del método: 
#* Este método genera los sucesores posibles del estado actual del mapa. Para 
#* cada posible dirección de movimiento, calcula un nuevo mapa y genera su 
#* identificador. Los sucesores se devuelven en forma de lista, donde cada 
#* sucesor incluye la dirección de movimiento, el id del nuevo estado, y el 
#* costo del movimiento.
#*
#* Argumentos de entrada: 
#* - Lista de cadenas que representan el mapa de Sokoban.
#*
#* Valor de retorno: 
#* - Lista de sucesores, donde cada sucesor es una lista con la dirección 
#* de movimiento (carácter), el id del estado sucesor, y el costo del 
#* movimiento (valor 1).
#*
#**********************************************************************/

def sucesores(mapa, jugador_Ini):
    acciones = ['u', 'U', 'r', 'R', 'd', 'D', 'l', 'L']
    sucesores = []
    for accion in acciones:
        nuevo_mapa = mover(mapa, accion, jugador_Ini)

        if nuevo_mapa != mapa: 
            mapa_cadena = '\n'.join([''.join(fila) for fila in nuevo_mapa])
            filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(mapa_cadena)
            id_estado = generar_Id(jugador, cajas)
            #id_estado = generar_id_estado(''.join(nuevo_mapa))
            sucesores.append([accion, id_estado, 1])

    return sucesores

#/*********************************************************************
#*
#* Nombre del método: es_estado_objetivo
#*
#* Descripción del método: 
#* Este método determina si el estado actual del mapa de Sokoban es un estado 
#* objetivo. Un estado es objetivo si no contiene cajas ('$', cajas no en 
#* objetivos). Devuelve True si todas las cajas están sobre los objetivos.
#*
#* Argumentos de entrada: 
#* - Lista de cadenas que representan el mapa de Sokoban.
#*
#* Valor de retorno: 
#* - True si el mapa está en estado objetivo, de lo contrario False.
#*
#**********************************************************************/

def es_estado_objetivo(mapa): 
    for fila in mapa:
        if '$' in fila:  
            return False
    return True

#/*********************************************************************
#*
#* Nombre del método: main
#*
#* Descripción del método: 
#* Este método es el punto de entrada principal del programa.
#*
#* Argumentos de entrada: 
#* - Recibe los argumentos de la línea de comandos.
#*
#* Valor de retorno: 
#* -Devuelve dependiendo la tarea que se ejecute.
#*
#**********************************************************************/
def representacion_estados(cadena, mapa):
    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(cadena)
    identificador=generar_Id(jugador, cajas)
    
    print(f'ID:{identificador}') 

    lista_sucesores = sucesores(mapa,jugador)

    for suc in lista_sucesores:
        print(f'        [{suc[0]},{suc[1]},{suc[2]}]')


def main(comando, nivel):
    cadena = nivel.replace('\\n', '\n')
    mapa = cadena.split('\n')
    
    if comando == 'T1':
        informacion(cadena)

    elif comando == 'T2S': 
        representacion_estados(cadena, mapa)
    
    elif comando == 'T2T':
        if es_estado_objetivo(mapa):
            print("TRUE")
        else:
            print("FALSE")

if __name__ == "__main__":
    import sys
    comando = sys.argv[1]
    nivel = sys.argv[3] 
    main(comando, nivel)

