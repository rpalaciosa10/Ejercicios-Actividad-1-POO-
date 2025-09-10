# ejercicio_resuelto_5.py

import Calculos1

def main():
  """Función principal para leer datos, procesarlos y mostrar el resultado."""
  
  # La función input() lee la entrada del teclado como texto.
  # La función float() convierte ese texto a un número con decimales.
  print("Ingresa un número para suma:")
  suma = float(input())
  
  print("Ingresa un número para x:")
  x = float(input())
  
  print("Ingresa un número para y:")
  y = float(input())
  
  # Llamamos a las funciones del módulo 'calculos'
  suma = Calculos1.calcular_suma(suma, x)
  x = Calculos1.calcular_x(x, y)
  
  # Realizamos el cálculo final
  suma = suma + (x / y)
  
  # Usamos una f-string para una impresión más limpia y directa
  print(f"El valor de la suma es: {suma}")

# Punto de entrada para ejecutar el programa
if __name__ == "__main__":
  main()