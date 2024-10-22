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
    cajas_ordenadas = sorted(cajas)  # Ordenar las cajas por posición
    estado = f"({jugador[0]},{jugador[1]}){cajas_ordenadas}"  # Crear la cadena que representa el estado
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

        # Cerrar el perímetro si no es una pared
        if r == 0 or r == len(nivel) - 1:  # Filas superior e inferior
            if not all(char == '#' for char in row.strip()):  # Todos deben ser paredes
                nivel[r] = '#' * len(row.strip())
        else:
            # Verificar extremos de filas intermedias
            if row and (row[0] != '#' or row[-1] != '#'):  # Los extremos deben ser paredes
                nivel[r] = f"#{row[1:-1]}#"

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
    valido = nivel_valido(cadena)

    if valido:  # Si hay errores, imprimirlos
        for error in valido:
            print(error)
        return  

    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(cadena)  # Obtener información del nivel
    
    # Imprimir la información
    print(f"ID:{generar_Id(jugador, cajas)}")
    print(f"Rows:{filas}")
    print(f"Colums:{columnas}")
    print(f"Walls:{paredes}")
    print(f"Targets:{objetivos}")
    print(f"Player: {jugador}")
    print(f"Boxes:{cajas}")

#TAREA 2
# me falta documentarlo como en la otra tarea, pero esto pensando todavía cual es la forma correcta de esta tarea

def generar_id_estado(mapa): #genero el id de los nuevos mapas
    return hashlib.md5(mapa.encode()).hexdigest().upper()

def encontrar_jugador(mapa): #encuentro el jugar, debo pensar si esto lo tengo que realizar asi o debo de hacerlo de la tarea 1
    for fila, linea in enumerate(mapa):
        for columna, celda in enumerate(linea):
            if celda == '@' or celda == '+':  # + es jugador sobre objetivo
                return fila, columna
    return None

def es_posicion_valida(mapa, fila, columna): #valido la posición en el mapa
    if 0 <= fila < len(mapa) and 0 <= columna < len(mapa[0]):
        return mapa[fila][columna] != '#'
    return False


#TENGO QUE BUSCAR LA FORMA DE COMO DIFERENCIAR LO DE CAJAS Y JUGADOR POR QUE ME SALEN REPETIDAS.
def mover(mapa, direccion): #muevo el jugador y las cajas
    mapa = [list(fila) for fila in mapa]  # Convierto el mapa a lista de listas para modificarlo
    jugador_fila, jugador_columna = encontrar_jugador(mapa)
    direccion_movimiento = {
        'u': (-1, 0), 'd': (1, 0),
        'l': (0, -1), 'r': (0, 1)
    }
    
    df, dc = direccion_movimiento[direccion.lower()]
    nueva_fila = jugador_fila + df
    nueva_columna = jugador_columna + dc
    
    # Compruebo si el movimiento es válido
    if es_posicion_valida(mapa, nueva_fila, nueva_columna):
        # Movimientos del jugador sin caja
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
        # Movimientos con caja
        elif mapa[nueva_fila][nueva_columna] == '$' or mapa[nueva_fila][nueva_columna] == '*':
            nueva_fila_caja = nueva_fila + df
            nueva_columna_caja = nueva_columna + dc
            if es_posicion_valida(mapa, nueva_fila_caja, nueva_columna_caja) and (mapa[nueva_fila_caja][nueva_columna_caja] == ' ' or mapa[nueva_fila_caja][nueva_columna_caja] == '.'):
                # Mover la caja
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
    return [''.join(fila) for fila in mapa]  # Volver a convertir a lista de strings

def sucesores(mapa): #aqui genero los sucesores que es lo que me piden en la primera parte de esta tarea
    acciones = ['u', 'r', 'd', 'l', 'U', 'R', 'D', 'L']
    sucesores = []
    for accion in acciones:
        nuevo_mapa = mover(mapa, accion)
        if nuevo_mapa != mapa:  # Si hubo algún cambio
            id_estado = generar_id_estado(''.join(nuevo_mapa))
            sucesores.append([accion, id_estado, 1])
    return sucesores

def es_estado_objetivo(mapa): #con esto hago la segunda parte de la tarea, compruebo si el estado metido es objetivo o no
    for fila in mapa:
        if '$' in fila:  # Si hay alguna caja fuera de objetivo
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


# Este main era antes, llegue a la conclusión de que tengo q ejecutar la primera tarea  antes de la 2.
def main2(comando, nivel):

    mapa = nivel.split('\n')
    if comando == 'T1':
        
        cadena = sys.argv[3].replace('\\n', '\n')
        informacion(cadena)
    
    elif comando == 'T2S':
        id_estado_inicial = generar_id_estado(nivel)
        print(f'ID:{id_estado_inicial}')
        lista_sucesores = sucesores(mapa)
        for suc in lista_sucesores:
            print(f'        [{suc[0]},{suc[1]},{suc[2]}]')
    
    elif comando == 'T2T':
        if es_estado_objetivo(mapa):
            print("TRUE")
        else:
            print("FALSE")

#if __name__ == "__main__":
 #   import sys
  #  comando = sys.argv[1]  #Tarea
   # nivel = sys.argv[3]  # El nivel como cadena
    #main(comando, nivel)

def main(comando, nivel):
    cadena = nivel.replace('\\n', '\n')
    mapa = cadena.split('\n')

    # Primero, ejecutar la Tarea 1 (interpretación del nivel)
    errores = nivel_valido(cadena)
    
    if errores:
        # Si el nivel tiene errores, mostrarlos y no continuar
        for error in errores:
            print(error)
        return

    # Obtener la información del nivel usando las funciones de la Tarea 1
    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(cadena)
    id_nivel = generar_Id(jugador, cajas)  # Generar el ID del nivel basado en el jugador y las cajas
    
    if comando == 'T1':
        # Tarea 1: mostrar la información del nivel
        informacion(cadena)
    
    elif comando == 'T2S':
        # Tarea 2: generar sucesores y mostrarlos
        #id_estado_inicial = generar_id_estado(nivel)  # Generar ID del estado inicial del mapa
        print(f'ID:{id_nivel}')  # Usar el ID del nivel generado por Tarea 1
        
        # Generar y mostrar los sucesores
        lista_sucesores = sucesores(mapa)
        for suc in lista_sucesores:
            print(f'        [{suc[0]},{suc[1]},{suc[2]}]')
    
    elif comando == 'T2T':
        # Tarea 2: verificar si es un estado objetivo
        if es_estado_objetivo(mapa):
            print("TRUE")
        else:
            print("FALSE")

if __name__ == "__main__":
    import sys
    comando = sys.argv[1]  # Tarea (T1, T2S, T2T)
    nivel = sys.argv[3]  # El nivel como cadena
    main(comando, nivel)
