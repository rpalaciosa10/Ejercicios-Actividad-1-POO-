# ejercicio_propuesto_14.py

import Calculos3

def main():
  """Función principal para leer un número y mostrar su cuadrado y cubo."""
  
  # Pedimos el número y lo convertimos a float.
  numero = float(input("Ingresa un número: "))
  
  # Llamamos a las funciones del módulo calculos.
  cuadrado = Calculos3.calcular_cuadrado(numero)
  cubo = Calculos3.calcular_cubo(numero)
  
  # Imprimimos los resultados.
  print(f"Numero: {numero}")
  print(f"Cuadrado: {cuadrado}")
  print(f"Cubo: {cubo}")

if __name__ == "__main__":
  main()