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
from collections import deque
import heapq
from decimal import Decimal, ROUND_HALF_UP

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
#* Nombre del método: mover
#*
#* Descripción del método: 
#* Este método mueve al jugador en una dirección dada en el mapa de Sokoban. 
#* Si el movimiento incluye una caja, se verifica y se desplaza la caja 
#* a la posición correspondiente, siempre que sea una posición válida. La 
#* dirección de movimiento se especifica mediante un carácter en minúscula 
#* (que solo mueve al jugador) o en mayúscula (que mueve al jugador y una caja).
#*
#* Argumentos de entrada: 
#* - Lista de cadenas que representan el mapa de Sokoban.
#* - Carácter que representa la dirección ('u', 'd', 'l', 'r' 
#* en minúscula para mover solo al jugador, y 'U', 'D', 'L', 'R' en mayúscula 
#* para mover al jugador y la caja).
#*
#* Valor de retorno: 
#* - Un nuevo mapa de Sokoban representado como una lista de cadenas con las 
#* posiciones actualizadas tras el movimiento.
#*
#**********************************************************************/

def mover(mapa, direccion, jugador):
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
    
    if direccion.islower():  
        if mapa_copia[nueva_fila][nueva_columna] in [' ', '.']:  

            if mapa_copia[jugador_fila][jugador_columna] == '@':
                mapa_copia[jugador_fila][jugador_columna] = ' '
            else:
                mapa_copia[jugador_fila][jugador_columna] = '.'

            mapa_copia[nueva_fila][nueva_columna] = '@' if mapa_copia[nueva_fila][nueva_columna] == ' ' else '+'

    elif direccion.isupper():  
        if mapa_copia[nueva_fila][nueva_columna] in ['$', '*']:  
            nueva_fila_caja = nueva_fila + df
            nueva_columna_caja = nueva_columna + dc

            if mapa_copia[nueva_fila_caja][nueva_columna_caja] in [' ', '.']:  
    
                if mapa_copia[jugador_fila][jugador_columna] == '@':
                    mapa_copia[jugador_fila][jugador_columna] = ' '
                else:
                    mapa_copia[jugador_fila][jugador_columna] = '.'

                mapa_copia[nueva_fila][nueva_columna] = '@' if mapa_copia[nueva_fila][nueva_columna] == '$' else '+'
                mapa_copia[nueva_fila_caja][nueva_columna_caja] = '*' if mapa_copia[nueva_fila_caja][nueva_columna_caja] == '.' else '$'

    return [''.join(fila) for fila in mapa_copia]
  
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
#* Nombre del método: representacion_estados
#*
#* Descripción del método: 
#* Este método toma una cadena de texto que representa un estado del juego y un mapa,
#* y genera una representación de los sucesores posibles del estado actual.
#* Primero, interpreta la cadena para extraer los componentes del estado, luego
#* genera un identificador único para el estado y, finalmente, imprime los sucesores.
#*
#* Argumentos de entrada: 
#* - cadena: Una cadena que representa el estado del juego en formato específico.
#* - mapa: La representación del mapa del juego.
#*
#* Valor de retorno: 
#* - No devuelve ningún valor; se utiliza principalmente para imprimir los resultados.
#*
#**********************************************************************/

def representacion_estados(cadena, mapa):
    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(cadena)
    identificador=generar_Id(jugador, cajas)
    
    print(f'ID:{identificador}') 

    lista_sucesores = sucesores(mapa,jugador)

    for suc in lista_sucesores:
        print(f'        [{suc[0]},{suc[1]},{suc[2]}]')

# TAREA 3
#/********************************************************************* 
#*
#* Nombre de la clase: Nodo
#*
#* Descripción de la clase: 
#* Esta clase representa un nodo en el contexto del juego Sokoban. 
#* Cada nodo contiene información sobre el estado del juego, incluyendo
#* un identificador único, el estado del juego en sí, el padre del nodo
#* en el árbol de búsqueda, la acción que llevó a este estado, y valores
#* numéricos como profundidad, costo, heurística y valor, que son importantes
#* para la búsqueda y evaluación de estados.
#*
#* Atributos de la clase:
#* - node_id: Un identificador único para el nodo.
#* - state_id: Un identificador del estado correspondiente al nodo.
#* - parent_id: Un identificador del nodo padre, que representa el estado anterior.
#* - accion: La acción que llevó a este estado desde el nodo padre.
#* - profundidad: La profundidad del nodo en el árbol de búsqueda.
#* - costo: El costo asociado con alcanzar este estado desde el inicio.
#* - heuristica: Un valor que representa la estimación del costo para alcanzar
#*   el objetivo desde este estado.
#* - valor: Un valor que combina el costo y la heurística para evaluar la calidad
#*   del nodo.
#*
#* Métodos de la clase:
#* - __init__: Constructor de la clase que inicializa los atributos del nodo.
#* - __str__: Método que devuelve una representación en forma de cadena
#*   del nodo, formateando el costo, heurística y valor con dos decimales.
#*
#**********************************************************************/

class Nodo:
    
    def __init__(self, node_id, state_id, parent_id, accion, profundidad, costo, heuristica, valor, mapa):
        self.node_id = node_id
        self.state_id = state_id
        self.parent_id = parent_id
        self.accion = accion
        self.profundidad = profundidad
        self.costo = float(costo)
        self.heuristica = float(heuristica)
        self.valor = float(valor)
        self.mapa = mapa

    def __str__(self):
        return f"{self.node_id},{self.state_id},{self.parent_id},{self.accion},{self.profundidad},{self.costo:.2f},{self.heuristica:.2f},{self.valor:.2f}, {self.mapa}"
    
    def __repr__(self):
        return self.__str__()

#/*********************************************************************
#*
#* Nombre del método: AlgoritmoBusqueda
#*
#* Descripción del método: 
#* Este método implementa un algoritmo de búsqueda para resolver el nivel
#* del juego Sokoban, utilizando una de las tres estrategias posibles: BFS,
#* DFS o UC. El algoritmo expande los nodos según la estrategia seleccionada
#* y busca el camino desde el estado inicial hasta el objetivo dentro de
#* un límite de profundidad.
#*
#* Argumentos de entrada: 
#* - nivel: Representa el mapa del nivel de Sokoban a resolver.
#* - estrategia: La estrategia de búsqueda a utilizar. Puede ser 'BFS', 
#*   'DFS' o 'UC'.
#* - prof_max: La profundidad máxima que el algoritmo debe explorar.
#*
#* Valor de retorno: 
#* - El método imprime el camino desde
#*   el estado inicial hasta el objetivo si se encuentra una solución, 
#*   o un mensaje indicando que no se encontró solución dentro del límite
#*   de profundidad especificado.
#*
#**********************************************************************/

def AlgoritmoBusqueda(nivel, estrategia, prof_max):
    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(nivel)
    id_estado = generar_Id(jugador, cajas)
    id = 0
    nodos_generados = {}
    if estrategia=='BFS' or estrategia=='UC':
        nodo_inicial = Nodo(node_id=id, state_id=id_estado, parent_id=None, accion='NOTHING', profundidad=0, costo=0.00, heuristica=0.00, valor=0.00, mapa=nivel)
    elif estrategia=='DFS':
        nodo_inicial = Nodo(node_id=id, state_id=id_estado, parent_id=None, accion='NOTHING', profundidad=0, costo=0.00, heuristica=0.00, valor=1.00, mapa=nivel)
    else:
        heuristicaM=Hmanhattan(cajas,objetivos)
        nodo_inicial = Nodo(node_id=id, state_id=id_estado, parent_id=None, accion='NOTHING', profundidad=0, costo=0.00, heuristica=heuristicaM, valor=heuristicaM, mapa=nivel)

    nodos_generados[id] = nodo_inicial

    if estrategia == "BFS":
        frontera = [(nodo_inicial.profundidad, nodo_inicial.node_id, nodo_inicial)]
    elif estrategia == "DFS":
        frontera = [(nodo_inicial.valor, nodo_inicial.node_id, nodo_inicial)]
    elif estrategia == "UC":
        frontera = [(nodo_inicial.costo, nodo_inicial.node_id, nodo_inicial)]
    elif estrategia == "GREEDY":
        frontera = [(nodo_inicial.heuristica, nodo_inicial.node_id, nodo_inicial)]
    elif estrategia == "A*":
        frontera= [(nodo_inicial.valor, nodo_inicial.node_id, nodo_inicial)]
    else:
        raise ValueError("Estrategia no soportada")
    
    visitados = set()

    while frontera:
        _, _, nodo_actual = heapq.heappop(frontera)
        
        if es_estado_objetivo(nodo_actual.mapa):
        
            camino = construir_camino(nodo_actual, nodos_generados)
            camino = [nodo for nodo in camino if nodo is not None]
            for nodo in camino:
                node_id, state_id, parent_id, accion, profundidad, costo, heuristica, valor = nodo
                costo_decimal = Decimal(costo).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
                heuristica_decimal = Decimal(heuristica).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
                valor_decimal = Decimal(valor).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
                
                print(f"{node_id},{state_id},{parent_id},{accion},{profundidad},{costo_decimal},{heuristica_decimal},{valor_decimal}")
            return
        
        if  nodo_actual.profundidad < prof_max and nodo_actual.state_id not in visitados:
            visitados.add(nodo_actual.state_id)
            
            for accion in ['u', 'U', 'r', 'R', 'd', 'D', 'l', 'L']:
                
                mapa = nodo_actual.mapa.split('\n')
                nuevo_mapa = mover(mapa, accion, interpretacion(nodo_actual.mapa)[4])
                nuevo_mapa_cadena = '\n'.join(nuevo_mapa) 

                if nuevo_mapa_cadena != nodo_actual.mapa : 
                    filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(nuevo_mapa_cadena)
                    nuevo_id = generar_Id(jugador, cajas)
                    
                    id+=1    
                    if estrategia=='BFS' or estrategia=='UC':
                        nuevo_nodo = Nodo(
                            node_id=id, state_id=nuevo_id, parent_id=nodo_actual.node_id,
                            accion=accion, profundidad=nodo_actual.profundidad + 1,
                            costo=nodo_actual.costo + 1.00, heuristica=0.00, valor=nodo_actual.costo + 1.00, mapa=nuevo_mapa_cadena
                        )

                    elif estrategia=='DFS':
                        prof=nodo_actual.profundidad+1
                        nuevo_nodo = Nodo(
                            node_id=id, state_id=nuevo_id, parent_id=nodo_actual.node_id,
                            accion=accion, profundidad=nodo_actual.profundidad + 1,
                            costo=nodo_actual.costo + 1.00, heuristica=0.00, valor=(1.00/(prof+1.00)), mapa=nuevo_mapa_cadena
                        )
                    
                    elif estrategia == 'GREEDY':
                        filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(nodo_actual.mapa)
                        heu=Hmanhattan(cajas, objetivos)
                        nuevo_nodo = Nodo(
                            node_id=id, state_id=nuevo_id, parent_id=nodo_actual.node_id,
                            accion=accion, profundidad=nodo_actual.profundidad + 1,
                            costo=nodo_actual.costo + 1.00, heuristica=heu, valor=heu, mapa=nuevo_mapa_cadena
                        )
                    elif estrategia == 'A*':
                        filas, columnas, paredes, objetivos, jugador, cajas = interpretacion(nodo_actual.mapa)
                        heu=Hmanhattan(cajas, objetivos)
                        cos=nodo_actual.costo+1
                        nuevo_nodo = Nodo(
                            node_id=id, state_id=nuevo_id, parent_id=nodo_actual.node_id,
                            accion=accion, profundidad=nodo_actual.profundidad + 1,
                            costo=nodo_actual.costo + 1.00, heuristica=heu, valor=(heu + cos), mapa=nuevo_mapa_cadena
                        )

                    nodos_generados[id] = nuevo_nodo        
                    if estrategia == 'BFS':
                        frontera.append((nuevo_nodo.profundidad, nuevo_nodo.node_id, nuevo_nodo))
                    elif estrategia == 'DFS' or estrategia == 'A*' or estrategia == 'GREEDY':
#                        if nuevo_nodo.profundidad<prof_max:  
                        heapq.heappush(frontera, (nuevo_nodo.valor, nuevo_nodo.node_id, nuevo_nodo))
                    elif estrategia == 'UC':
                        heapq.heappush(frontera, (nuevo_nodo.costo, nuevo_nodo.node_id, nuevo_nodo))
        
    print("No se encontró solución dentro de los límites de profundidad especificados.")
    return

#/*********************************************************************
#*
#* Nombre del método: construir_camino
#*
#* Descripción del método: 
#* Este método reconstruye el camino desde el nodo objetivo hasta el nodo
#* inicial, siguiendo la cadena de nodos padres, y devuelve una lista
#* con los nodos en orden desde el inicio hasta el objetivo.
#*
#* Argumentos de entrada: 
#* - nodo: El nodo objetivo desde el cual se empieza a reconstruir el camino.
#* - nodos_generados: Un diccionario que contiene todos los nodos generados
#*   durante la ejecución del algoritmo de búsqueda.
#*
#* Valor de retorno: 
#* - Una lista con los nodos en el camino desde el inicio hasta el objetivo.
#*
#**********************************************************************/

def construir_camino(nodo, nodos_generados):
    camino = []
    nodos_en_camino = [] 
    
    while nodo is not None:
        nodos_en_camino.append(nodo)  
        nodo = nodos_generados.get(nodo.parent_id)
    
    nodos_en_camino.reverse()

    for nodo in nodos_en_camino:
        camino.append((nodo.node_id,nodo.state_id,nodo.parent_id,nodo.accion,nodo.profundidad,nodo.costo,nodo.heuristica,nodo.valor))

    return camino  

def Hmanhattan(cajas, objetivos):
    distancia_total = 0
    for caja in cajas:
        distancia_minima = min(abs(caja[0] - objetivo[0]) + abs(caja[1] - objetivo[1]) for objetivo in objetivos)
        distancia_total += distancia_minima
    return distancia_total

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

def main():
  
    comando = sys.argv[1]
    nivel = sys.argv[3] 
    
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
    
    elif comando == 'T3':
        estrategia = sys.argv[5]
        prof_max = int(sys.argv[7])
        print(nivel)

        AlgoritmoBusqueda(cadena, estrategia, prof_max)          

    
main()

