from Juegos import Adivina_el_numero
from Administrador_de_contraseñas import Administrador
from Diario import administrador_diario

import json

sis = bool(True)
def titular(mensaje):
  print("-"*50)
  mayus = mensaje.upper()
  print(mayus)
  print("-"*50)

titular("Bienvenido a My Life Manager")

print("Aqui encontraras varias ayudas en tu dia a dia, cosas por organizar o para entretenerte")

while sis == True:
  print("-"*50)
  print("Elige que es lo que deseas hacer escribiendo el numero de la actividad:")
  print("1.Jugar\n2.Diario\n3.Administrar contraseñas\n4.Salir")

  try:
   respuesta = int(input("R: "))
  except:
    print("Debes escribir solo un numero de entre las opciones")
    print("-"*50)
  if respuesta == 1: 
    titular("Que juego deseas jugar?")
    
    print("1.Adivina el numero\n2. Regresar a menu ")
    juego = 0
    try:
     juego = int(input("R: "))
    except:
      print("Porfavor ingrese el numero de la opción que desea elegir")
      continue 
    if juego == 1:
      titular("Adivina el numero")
      Adivina_el_numero.adivina_el_num()
     
    elif juego == 2:
      continue
      
  elif respuesta == 2:
    titular("Diario") 
    print("¿Qué deseas hacer con el diario?")
    print("1.Ver \n2.Escribir\n3.Salir")
    res_diario = int(input("R: "))
    if res_diario == 1: 
     administrador_diario.ver_dia_diario()
     
    elif res_diario == 2:
      administrador_diario.escribir_diario()
      
    elif res_diario == 3:
      print("Saliendo del diario...")
    
   
  if respuesta == 3: 
    titular("Administrador de contraseñas")
    print("Que deseas hacer?")
    
    print("1.Consultar contraseña\n2.Agregar una nueva contraseña\n3.Eliminar una contraseñas\n4.Regresar")
    
    try:
     accion = int(input("R: "))
    except:
      print("Porfavor escribe el numero de la opción deseada")
      continue
 
    if accion == 1:
      print("-"*50)
      Administrador.ver_contraseña()
    
    elif accion == 2:
      print("-"*50)
      Administrador.agregar_contraseña()
      
    elif accion == 3:
      print("-"*50)
      Administrador.eliminar_contraseña()
      
    elif accion == 4:
      print("-"*50)
      print("Regresando...")
      continue
    
    else:
      titular("Por favor elija un numero de entre las opciones")
    
  elif respuesta == 4:
     titular("Nos vemos luego")
     sis = False
  else:
      print("Escribe el numero de entre los indicados: (1, 2, 3 o 4)")