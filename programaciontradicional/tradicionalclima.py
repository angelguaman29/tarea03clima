
# Descripcion: Este archivo contiene las funciones que manejan las temperaturas
# usando programacion tradicional. Las funciones son independientes y reutilizables.

# Funcion para obtener las temperaturas del usuario
def obtener_temperaturas():
    """
    Esta funcion solicita al usuario que ingrese las temperaturas diarias
    para cada dia de la semana.
    
    La funcion valida que el usuario ingrese numeros validos.
    Si ingresa algo que no es un numero, pide que intente de nuevo.
    
    Retorna: Una lista con las 7 temperaturas ingresadas por el usuario
    """
    # Lista para almacenar las temperaturas
    temperaturas = []
    
    # Dias de la semana que usaremos en el programa
    dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
    
    print("\nIngrese las temperaturas para cada dia de la semana:")
    print("-" * 50)
    
    # Ciclo para pedir temperatura de cada dia
    for i in range(7):
        print(f"\nTemperatura para {dias[i]} (en grados Celsius):")
        
        # Validar que el usuario ingrese un numero
        while True:
            try:
                temperatura = float(input(">> "))
                
                # Validar que sea una temperatura razonable
                if temperatura < -50 or temperatura > 60:
                    print("Advertencia: Temperatura fuera de rango normal. Intente de nuevo.")
                    continue
                
                temperaturas.append(temperatura)
                break
                
            except ValueError:
                print("Error: Por favor ingrese un numero valido")
    
    return temperaturas


# Funcion para calcular el promedio de las temperaturas
def calcular_promedio(temperaturas):
    """
    Esta funcion recibe una lista de temperaturas y calcula el promedio.
    
    El proceso es:
    1. Suma todas las temperaturas
    2. Divide la suma entre la cantidad de temperaturas
    3. Retorna el resultado
    
    Parametro: temperaturas - lista con las temperaturas diarias
    Retorna: El promedio de las temperaturas como un numero decimal
    """
    # Suma todas las temperaturas
    suma_temperaturas = sum(temperaturas)
    
    # Divide entre la cantidad de dias
    promedio = suma_temperaturas / len(temperaturas)
    
    return promedio


# Funcion para obtener la temperatura maxima
def obtener_temperatura_maxima(temperaturas):
    """
    Esta funcion recibe una lista de temperaturas y retorna la mas alta.
    
    Parametro: temperaturas - lista con las temperaturas diarias
    Retorna: La temperatura maxima de la lista
    """
    return max(temperaturas)


# Funcion para obtener la temperatura minima
def obtener_temperatura_minima(temperaturas):
    """
    Esta funcion recibe una lista de temperaturas y retorna la mas baja.
    
    Parametro: temperaturas - lista con las temperaturas diarias
    Retorna: La temperatura minima de la lista
    """
    return min(temperaturas)


# Funcion para mostrar los resultados
def mostrar_resultados(temperaturas, promedio):
    """
    Esta funcion muestra un resumen de todas las temperaturas ingresadas,
    el promedio calculado, la temperatura maxima y minima.
    
    Parametros: temperaturas - lista con las temperaturas
                promedio - el promedio calculado
    """
    # Lista con los nombres de los dias
    dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
    
    # Obtener temperatura maxima y minima
    temp_maxima = obtener_temperatura_maxima(temperaturas)
    temp_minima = obtener_temperatura_minima(temperaturas)
    
    # Mostrar el encabezado del resumen
    print("\n" + "=" * 60)
    print("RESUMEN DE TEMPERATURAS SEMANALES")
    print("=" * 60)
    
    # Mostrar cada temperatura con su dia correspondiente
    print("\nTemperaturas diarias:")
    print("-" * 60)
    for i in range(7):
        print(f"{dias[i]}: {temperaturas[i]}°C")
    
    # Mostrar estadisticas
    print("\n" + "-" * 60)
    print(f"Temperatura Maxima: {temp_maxima}°C")
    print(f"Temperatura Minima: {temp_minima}°C")
    print(f"Promedio Semanal: {promedio:.2f}°C")
    print("=" * 60)


# Funcion principal que coordina el programa
def main():
    """
    Funcion principal que ejecuta el programa completo.
    Esta funcion llama a las otras funciones en el orden correcto para:
    1. Obtener las temperaturas del usuario
    2. Calcular el promedio
    3. Mostrar los resultados
    """
    print("=" * 60)
    print("PROGRAMA PARA CALCULAR PROMEDIO SEMANAL DE TEMPERATURAS")

    print("=" * 60)
    
    # Paso 1: Obtener las temperaturas del usuario
    # La funcion retorna una lista con las 7 temperaturas
    temperaturas = obtener_temperaturas()
    
    # Paso 2: Calcular el promedio
    # Pasamos la lista de temperaturas a la funcion
    promedio = calcular_promedio(temperaturas)
    
    # Paso 3: Mostrar los resultados
    # Pasamos tanto las temperaturas como el promedio calculado
    mostrar_resultados(temperaturas, promedio)


# Punto de entrada del programa
# Este bloque se ejecuta solo si este archivo se ejecuta directamente
if __name__ == "__main__":
    main()