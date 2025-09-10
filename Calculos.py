def calcular_edalber(edjuan):
  """Calcula la edad de Alberto, que es 2/3 de la edad de Juan."""
  edalber = 2 * (edjuan / 3)
  return edalber

def calcular_edana(edjuan):
  """Calcula la edad de Ana, que es 4/3 de la edad de Juan."""
  edana = 4 * (edjuan / 3)
  return edana

def calcular_edmama(edjuan, edalber, edana):
  """Calcula la edad de la mamá sumando las otras tres edades."""
  edmama = edjuan + edana + edalber
  return edmama