#Práctica de operadores: Identidad, Pertenencia y Lógicos. 

#Programar un juego de adivinanza con letras y palabras. 
#define una variable
palabra_adivinar = "diplomado"

#definir función: Verificar Letra en Palabra
def adivinar_letra (letra_prueba):
    letra_en_palabra = letra_prueba in palabra_adivinar
    print (f"La letra de prueba ({letra_prueba}) se encuentra en la palabra? {letra_en_palabra}")
    
def adivinar_palabra (palabra_intento):
    resultado_adivinanza = (palabra_intento == palabra_adivinar) and (len (palabra_intento) == len (palabra_adivinar))
    print("El jugador gana: ", resultado_adivinanza)


#Adivinar la Palabra: 
letra_prueba = input("Ecribe una letra que crees que este en la palabra: ")
adivinar_letra (letra_prueba)
palabra_intento = input("¿Que palabra crees que sea? Escribe tu respuesta: ")
adivinar_palabra (palabra_intento)
