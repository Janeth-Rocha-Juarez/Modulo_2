#definir la función para medir la logitud de una cadena
def contar_caracteres(arg1):
    """ Esta función recibe un str como argumento
        para determinar su longitud
    
    """
    var = len(arg1)
    print(f"La frase {arg1} tiene {var} caracteres")

contar_caracteres ("Ainarita hermosa preciosa")

#Definir la función para cambiar el tipo 
def convertir_numero(arg2):
    """Esta función convierte y muestra
        los tipos de números.
    """
    var1 = str(arg2)
    var2 = float(arg2)
    print(f"1. Entero: {arg2}, Tipo: {type(arg2)}")
    print(f"2. Cadena: {var1}, Tipo: {type(var1)}")
    print(f"3. Flotante: {var2}, Tipo: {type(var2)}")

convertir_numero(250521)


