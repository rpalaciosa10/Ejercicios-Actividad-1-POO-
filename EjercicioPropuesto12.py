# ejercicio.py

import Calculos2

def main():
  """Función principal para calcular el salario neto."""
  
  # Pedimos los datos al usuario y los convertimos a números
  horas_trabajadas = float(input("Ingresa el número para las horas trabajadas: "))
  valor_hora = float(input("Ingresa el número para el valor_hora: "))
  porcentaje_input = float(input("Ingresa el número para la retencion (%): "))
  
  # Realizamos los cálculos en orden llamando a las funciones
  salario_bruto = Calculos2.calcular_salario_bruto(horas_trabajadas, valor_hora)
  retencion_decimal = Calculos2.calcular_porcentaje_retencion(porcentaje_input)
  valor_retencion_fuente = Calculos2.calcular_valor_retencion_fuente(retencion_decimal, salario_bruto)
  salario_neto = Calculos2.calcular_salario_neto(salario_bruto, valor_retencion_fuente)
  
  # Imprimimos los resultados
  print(f"Salario Bruto: {salario_bruto}")
  print(f"Valor retencion en la fuente: {valor_retencion_fuente}")
  print(f"Salario Neto: {salario_neto}")

if __name__ == "__main__":
  main()