#Practica operadores aritméticos

#definición de función
def calcular_calorias (carbohidratos, proteinas, grasas):
    calorias1 = carbohidratos * 4
    calorias2 = proteinas * 4
    calorias3 = grasas * 9
    caloriastotales = calorias1 + calorias2 + calorias3
    print("Calorías totales: ", caloriastotales)

# Introduce valores el usuario
carbohidratos = int (input ("\nIntroduce el número de carbohidratos (gr): "))
proteinas = int (input ("Introduce el número de proteinas (gr): "))
grasas = int (input ("Introduce tu indice de grasa (gr): "))

#llamada de la función
calcular_calorias (carbohidratos, proteinas, grasas)