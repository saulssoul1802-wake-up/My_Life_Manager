def adivina_el_num():
  
 import random
 intentos = 1
 juegos = 0
 victorias = 0
 total_intentos = []
 
 print("Hola, bienvenido a mi primer juego.")
 print("En este juego trataras de adivinar un numero entre 1 y 100,")
 print("te dire menos o mas y se contaran los intentos.")
 print("El objetivo sera hacerlo en los menos intentos posibles")
 
 while True:
  num_correcto = int(random.randint(1,100))
  try:
   num = int(input("Dame un numero: "))
  except:
   print("Porfavor escribe un numero entero de entre el 1 y el 100")
  while num != num_correcto:
     intentos += 1
     if num < num_correcto:
       print("Te falto")
       num = int(input("Dame otro numero: "))
     else:
       print("Te pasaste")
       num = int(input("Dame otro numero: "))
   
  if num == num_correcto:
    print("Enhora buena, lo has hecho ")
    print(f"El numero correcto era {num_correcto}")
    print(f"Intentos totales {intentos}")
    juegos += 1
    total_intentos.append(intentos)
    intentos = 1

  reinciar = input("Deseas volver a jugar?: \nSI. \nNO.\nR: ").lower()
  if reinciar == "si":
      continue
  else:
    promedio = round(sum(total_intentos) / len(total_intentos),2)
    print(f"Total juegos jugados: {juegos}\nIntentos promedio: {promedio} ")
    break


