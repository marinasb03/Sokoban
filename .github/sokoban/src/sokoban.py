# Tarea 1
import hashlib

caracteres_validos = {'#', '@', '$', '.', '*', '+', ' '} # Carácteres válidos

def generar_Id(jugador, cajas):
    cajas_ordenadas = sorted(cajas) #ordeno las cajas
    estado = f"({jugador[0]},{jugador[1]}){cajas_ordenadas}" #creo la cadena que representa el estado (posición jugador y las cajas)
    return hashlib.md5(estado.encode()).hexdigest().upper() #con haslib.md5 genero el identificador 


#def main():

#main()




