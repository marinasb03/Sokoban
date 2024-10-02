# Tarea 1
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
                errores.append(f"Error: El perímetro no está cerrado en la fila {r}")
        else:  # Filas intermedias
            if row and (row[0] != '#' or row[-1] != '#'):  # Los extremos deben ser paredes
                errores.append(f"Error: El perímetro no está cerrado en la fila {r}")

    # Controlo que solo haya un jugador
    if ContJug != 1:
        errores.append(f"Error: Debe haber exactamente 1 jugador. Hay {ContJug}")

    # Controlo que el número de cajas sea igual al número de objetivos
    if ContCajas != ContObj:
        errores.append(f"Error: El número de cajas ({ContCajas}) no coincide con el número de objetivos ({ContObj})")

    return errores

#def main():

#main()




