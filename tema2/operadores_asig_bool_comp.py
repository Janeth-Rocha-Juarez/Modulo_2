#Practica de operadores: asignación, booleanos y comparación

#Comparador de logitudes de palabras

#Definición de la función
def comparar_longitud (palabra1, palabra2):
    longitud1 = len(palabra1)
    longitud2 = len(palabra2)
    return print(longitud1 == longitud2)

#imprime el mensaje principal
print ("Comparador de Longitudes de palabras\n")

#solicita las palabras para compararse
palabra1 = input ("\nIntroduce la primer palabra: ")
palabra2 = input ("Introduce la segunda palabra: ")

#imprime resultados
print(f"¿Son {palabra1} y {palabra2} dos palabras con la misma longitud? ")
comparar_longitud(palabra1, palabra2)