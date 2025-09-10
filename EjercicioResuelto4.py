# Importamos las funciones que necesitamos del módulo 'calculos'
import Calculos

def main():
  """Función principal que orquesta el cálculo e impresión de las edades."""
  # Valor inicial
  edjuan = 9.0

  # Llamamos a las funciones del módulo 'calculos' para obtener los resultados
  edalber = Calculos.calcular_edalber(edjuan)
  edana = Calculos.calcular_edana(edjuan)
  edmama = Calculos.calcular_edmama(edjuan, edalber, edana)

  # Imprimimos los resultados
  print(f"Juan: {edjuan}")
  print(f"Ana: {edana}")
  print(f"Alberto: {edalber}")
  print(f"Mamá: {edmama}")

# El "guardia" de ejecución para correr nuestro programa
if __name__ == "__main__":
  main()