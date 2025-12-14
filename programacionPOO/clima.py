
# Descripcion: Este archivo contiene solo la clase Clima con sus atributos y metodos.
# La clase encapsula toda la logica relacionada con el manejo de temperaturas semanales.

# Definicion de la clase Clima
class Clima:
    """
    Clase que representa la informacion del clima semanal.
    
    Atributos:
    - _temperaturas: lista que almacena las temperaturas de cada dia
    - _dias: lista con los nombres de los dias de la semana
    """
    
    # Constructor de la clase
    def __init__(self):
        """
        Metodo constructor que inicializa los atributos de la clase.
        Se ejecuta cuando se crea una nueva instancia de Clima.
        Inicializa una lista vacia para las temperaturas y define los dias.
        """
        # Atributo privado para almacenar las temperaturas
        self._temperaturas = []
        
        # Atributo privado con los dias de la semana
        self._dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
    
    
    # Metodo para ingresar las temperaturas
    def ingresar_temperaturas(self):
        """
        Metodo que solicita al usuario ingresar las temperaturas diarias.
        Utiliza validacion para asegurar que se ingresan numeros validos.
        Almacena las temperaturas en el atributo _temperaturas.
        No retorna nada, solo almacena los datos en el objeto.
        """
        print("\nIngrese las temperaturas para cada dia de la semana:")
        print("-" * 50)
        
        # Ciclo para solicitar temperatura de cada dia
        for dia in self._dias:
            while True:
                try:
                    print(f"\nTemperatura para {dia} (en grados Celsius):")
                    temperatura = float(input(">> "))
                    
                    # Validar que sea una temperatura razonable
                    if temperatura < -50 or temperatura > 60:
                        print("Advertencia: Temperatura fuera de rango normal. Intente de nuevo.")
                        continue
                    
                    self._temperaturas.append(temperatura)
                    break
                    
                except ValueError:
                    print("Error: Por favor ingrese un numero valido")
    
    
    # Metodo para calcular el promedio
    def calcular_promedio(self):
        """
        Metodo que calcula el promedio de las temperaturas almacenadas.
        
        Retorna: El promedio de las temperaturas como un numero decimal
        Si no hay temperaturas, retorna 0.
        """
        if len(self._temperaturas) == 0:
            return 0
        
        # Suma todas las temperaturas y divide entre la cantidad de dias
        suma = sum(self._temperaturas)
        promedio = suma / len(self._temperaturas)
        
        return promedio
    
    
    # Metodo para obtener la temperatura maxima
    def obtener_temperatura_maxima(self):
        """
        Metodo que retorna la temperatura mas alta de la semana.
        
        Retorna: La temperatura maxima encontrada en la lista
        Si no hay temperaturas, retorna 0.
        """
        if len(self._temperaturas) == 0:
            return 0
        return max(self._temperaturas)
    
    
    # Metodo para obtener la temperatura minima
    def obtener_temperatura_minima(self):
        """
        Metodo que retorna la temperatura mas baja de la semana.
        
        Retorna: La temperatura minima encontrada en la lista
        Si no hay temperaturas, retorna 0.
        """
        if len(self._temperaturas) == 0:
            return 0
        return min(self._temperaturas)
    
    
    # Metodo para mostrar los resultados
    def mostrar_resumen(self):
        """
        Metodo que imprime un resumen completo de las temperaturas
        incluyendo cada temperatura diaria, el promedio, temperatura maxima y minima.
        Este metodo solo muestra informacion, no retorna nada.
        """
        print("\n" + "=" * 60)
        print("RESUMEN DE TEMPERATURAS SEMANALES")
        print("=" * 60)
        
        # Mostrar cada temperatura con su dia correspondiente
        print("\nTemperaturas diarias:")
        print("-" * 60)
        for i in range(len(self._temperaturas)):
            print(f"{self._dias[i]}: {self._temperaturas[i]}°C")
        
        # Mostrar estadisticas
        print("\n" + "-" * 60)
        print(f"Temperatura Maxima: {self.obtener_temperatura_maxima()}°C")
        print(f"Temperatura Minima: {self.obtener_temperatura_minima()}°C")
        print(f"Promedio Semanal: {self.calcular_promedio():.2f}°C")
        print("=" * 60)