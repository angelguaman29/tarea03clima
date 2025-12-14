
# Importa la clase Clima desde el archivo clima.py y la utiliza.

# Importar la clase Clima desde el archivo clima.py
from clima import Clima


# Funcion principal
def main():
    """
    Funcion principal que coordina la ejecucion del programa.
    Crea una instancia de la clase Clima y ejecuta sus metodos en orden.
    """
    print("=" * 60)
    print("PROGRAMA PARA CALCULAR PROMEDIO SEMANAL DE TEMPERATURAS")
    print("=" * 60)
    
    # Crear una instancia (objeto) de la clase Clima
    # Esto llama al metodo __init__ de la clase
    clima = Clima()
    
    # Llamar al metodo para ingresar temperaturas
    # El usuario ingresara las temperaturas para cada dia de la semana
    clima.ingresar_temperaturas()
    
    # Llamar al metodo para mostrar el resumen
    # Esto mostrara todas las temperaturas, el promedio, maxima y minima
    clima.mostrar_resumen()


# Punto de entrada del programa
# Este bloque se ejecuta solo si este archivo se ejecuta directamente
# No se ejecuta si se importa como modulo en otro archivo
if __name__ == "__main__":
    main()