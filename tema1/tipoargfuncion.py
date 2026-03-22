#Tipo de argumentos en una función

#definición de la función
def organizar_fiesta(invitados, tema= "Python", lugar = "Aula de informática"):
    print(f"Preparndo una fiesta para: {invitados}")
    print(f"Tema de la fiesta: {tema}")
    print(f"Lugar de la celebración: {lugar}")

#Prueba de la funcion1
organizar_fiesta (20)
#Prueba de la funcion2
organizar_fiesta (30, "Bluey")
#Prueba de la funcion1
organizar_fiesta (40, "Bluey", "Jardin de Eventos: Yiyi")
