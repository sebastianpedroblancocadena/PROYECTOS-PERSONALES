#CALCULADORA
access = False
tipo = int(input("         MENU\n+-------------------+\n1. Sumar\n2. Restar\n3. Dividir\n4. Multiplicar\n5. Potencia\n6. Raiz Cuadrada\n7. Salir\n+-------------------+\nSeleciona una opcion: "))#MENU
if tipo == 5:
  potencia = int(input("Ingresa la potencia\n: "))
  cantidad_de_numberos = int(input("Ingresa el numero donde se usara la potencia: "))
elif tipo == 6:
  cantidad_de_numberos = int(input("Ingresa el numero para saber su raiz cuadrada: "))
elif tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4:
  cantidad_de_numberos = int(input("Cuantos numeros usaras en la operacion?\n: "))
elif tipo == 7:
  print("GRACIAS POR VER ESTA CALCULADORA :)")
  tipo = False
  adios = 1
else:
    while access == False:
      tipo = int(input("Opcion no disponible, elige una opcion entre el 1-7\n: "))
      if tipo < 1 or tipo > 7:
        access = False
      else:
        access = True
    if tipo == 5:
      potencia = int(input("Ingresa la potencia\n: "))
      cantidad_de_numberos = int(input("Ingresa el numero donde se usara la potencia: "))
    elif tipo == 6:
      cantidad_de_numberos = int(input("Ingresa el numero para saber su raiz cuadrada: "))
    elif tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4:
      cantidad_de_numberos = int(input("Cuantos numeros usaras en la operacion?\n: "))
    elif tipo == 7:
      print("GRACIAS POR VER ESTA CALCULADORA :)")
      tipo = False
      adios = 1
if tipo < 5 and tipo > 0:
  result = int(input("Ingresa el numero: "))
if cantidad_de_numberos == 1:
  print("Cantidad de numeros insuficiente, solo introduciste un numero")
  tipo = False
while tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4 or tipo == 5 or tipo == 6: #PROCESO
  if tipo == 1:
    for i in range(cantidad_de_numberos -1):
      proceso = int(input("Ingresa el numero: "))
      result += proceso
      tipo = False
      adios = 0
  elif tipo == 2:
    for i in range(cantidad_de_numberos-1):
      proceso = int(input("Ingresa el numero: "))
      result -= proceso
      tipo = False
      adios = 0
  elif tipo == 3:
    for i in range(cantidad_de_numberos-1):
      try:
        proceso = int(input("Ingresa el numero: "))
        result /= proceso
      except ZeroDivisionError:
          print("no se puede dividir entre 0 XD")
          adios = 1
          tipo = False
      if adios != 1:
        adios = 0
      tipo = False
  elif tipo == 4:
    for i in range(cantidad_de_numberos-1):
      proceso = int(input("Ingresa el numero: "))
      result *= proceso
      tipo = False
      adios = 0
  elif tipo == 5:
    result = cantidad_de_numberos**potencia
    tipo = False
    adios = 0
  elif tipo == 6:
    result = cantidad_de_numberos**0.5
    tipo = False
    adios = 0
  else:
    tipo = int(input("Opcion no disponible, elige una opcion entre el 1-6\n: "))
    adios = 0
if adios == 1:
  print("")
else:
  print("Resultado: " + str(result)) # RESULTADO
