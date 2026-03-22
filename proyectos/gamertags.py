def cabecera():
    """Muestra la cabecera de la aplicación"""
    titulo = r"""
    _____ ____  _      _____ ____    _____ ____  _____ ____ 
    /  __//  _ \/ \__/|/  __//  __\  /__ __Y  _ \/  __// ___\
    | |  _| / \|| |\/|||  \  |  \/|    / \ | / \|| |  _|    \
    | |_//| |-||| |  |||  /_ |    /    | | | |-||| |_//\___ |
    \____\\_/ \|\_/  \|\____\\_/\_\    \_/ \_/ \|\____\\____/
    
                🎮¡Crea tu identidad gamer!🎮 
    """
    print(titulo)

#cabecera()


def crear_tag_basico(nombre):
    """
    Crea un gamertag básico usando lasprimeras 4 letras del nombre
    Parámetro:
    nombre(str): El nombre del usuario
    Retorna: 
    Str: Gamertag Básico
    """
    tag = nombre[0:4]
    return tag
#tag_basico = crear_tag_basico("JanethRochaJuarez")
#print(tag_basico)

#tag_basico = crear_tag_basico("Janeth")
#print(tag_basico)

def crear_tag_invertido(nombre):
    """
    Crea un gamertag invirtiendo el nombre completo
    
    Parametro:
    str: El nombre del usuario
    
    Retorna:
    str: Gamertag (nombre) invertido
    """
    tag = nombre[::-1]
    return tag
#tag_invertido = crear_tag_invertido("JanethRochaJuarez")
#print(tag_invertido)

def crear_tag_intercalado(nombre, apellido): 
    """ 
    Crea un gamertag combinando letras del nombre y apellido. 
    Ejemplo: nombre="Juan", apellido="Perez" → "JPuanerez" 
    
    Parámetros: 
    nombre (str): El nombre del usuario 
    apellido (str): El apellido del usuario 
    
    Retorna: 
    None (imprime directamente) 
    """
    # CÓDIGO
    tag = print("\n3. TAG INTERCALADO: ", nombre[0], apellido[0], nombre[1:], sep="")
    return tag
#tag_intercalado = crear_tag_intercalado("Mauricio","Juarez")
#print(tag_intercalado)

def crear_tag_elite(nombre): 
    """ 
    Crea un gamertag "elite" usando inicio y final del nombre. 
    Ejemplo: "Santiago" → "Sago"
    
    Parámetro: 
    nombre (str): El nombre del usuario 
    Retorna: 
    None (imprime directamente) 
    """ 
    # CÓDIGO
    tag = print("\n4. TAG ELITE: ", nombre[:2], nombre[-2:], sep="")
    return tag
#tag_elite = crear_tag_elite("Ainara")
#print(tag_elite)

def crear_tag_con_numero(nombre, numero): 
    """ 
    Crea un gamertag añadiendo número al final. 
    Parámetros: 
    nombre (str): El nombre del usuario 
    numero_favorito (int): Número favorito del usuario 
    Retorna: 
    None (imprime directamente) 
    """ 
    # CÓDIGO  
    tag = print("\n5. TAG CON NÚMERO: ", nombre[:5], numero, sep="")
    return tag
#tag_numero = crear_tag_con_numero("Janely", numero_favorito= 28 )

def mostrar_estadisticas(nombre): 
    """ 
    Muestra estadísticas del nombre proporcionado. 
    
    Parámetro: 
    nombre (str): El nombre a analizar 
    
    Retorna: 
    None (imprime directamente) 
    """ 
    # TU CÓDIGO AQUÍ 
    long = len(nombre)
    primeraletra = nombre[0]
    ultimaletra = nombre[-1]
    print("1. 📊Estadisticas de tu nombre: ")
    print(f"2. Nombre completo: {nombre}")
    print(f"3. Longitud del nombre: {long}")
    print(f"4. Primera Letra: {primeraletra}")
    print(f"5. Ultima letra: {ultimaletra}")
#mostrar_estadisticas("Janely")

def generar_todas_opciones (nombre, apellido,numero):
    """
    Genera y muestra todas las opciones de gamertas

    Parametros:
    nombre (str): Nombre del usuario
    apellido (str): Apellido del usuario
    numero (str): Número favorito del usuario

    Retorna:
    None (imprime de manera directa)
    """
    print ("\n========================================================")
    print ("TUS OPCIONES DE GAMERTAG: ")
    print ("========================================================")
    tag_basico = crear_tag_basico(nombre)
    print("\n1. TAG BÁSICO:  ", tag_basico)
    print("\n2. TAG INVERTIDO: ", crear_tag_invertido(nombre))



#==================================================================
# APLICACIÓN PRINCIPAL 
# =================================================================
# Llamar a la función cabecera
cabecera ()
#solicitar datos al usuario
nombre = input ("\nIntroduce tu nombre: ")
apellido = input ("Introduce tu apellido: ")
numero = input ("Introduce tu número favorito: ")

#Mostrar estadisticas del nombre
mostrar_estadisticas(nombre)
generar_todas_opciones(nombre, apellido, numero)
crear_tag_intercalado(nombre, apellido)
crear_tag_elite(nombre)
crear_tag_con_numero(nombre, numero)

print ("\n ¡Elige tu favorito y conquista el mundo gamer! \n")