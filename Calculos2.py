def calcular_salario_bruto(horas_trabajadas, valor_hora):
  """Calcula el salario antes de deducciones."""
  return horas_trabajadas * valor_hora

def calcular_porcentaje_retencion(retencion):
  """Convierte el porcentaje de retención a un valor decimal."""
  return retencion / 100

def calcular_valor_retencion_fuente(porcentaje_retencion, salario_bruto):
  """Calcula el monto monetario a retener."""
  return porcentaje_retencion * salario_bruto

def calcular_salario_neto(salario_bruto, valor_retencion_fuente):
  """Calcula el salario final después de la retención."""
  return salario_bruto - valor_retencion_fuente