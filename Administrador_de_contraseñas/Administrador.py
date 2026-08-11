import json

def ver_contraseña():

 with open("My Life Manager\\Administrador_de_contraseñas\\contraseñas.json", "r", encoding="utf-8") as contraseñas:
  datos = json.load(contraseñas)
    
 num = 1
 for i in datos: 
    print(f"{num}. {i["servicio"]}")
    num += 1

 contra = "No encontrada"
 
 try:
  info_serv = input("Dime el servicio que deseas consultar: ").lower()
  for clave in datos:
    if clave["servicio"] == info_serv: 
      usuar = clave["usuario"]
      contra = clave["contraseña"]
      break
 except:
    print("Por favor, debe escribir el nombre del servicio")
    
 print("-"*70)
 print(f"Tu usuario es: {usuar}")
 print(f"Tu contraseña es: {contra}")
 print("-"*70)
 
def agregar_contraseña():
   
   servicio = input("De que servicio es?: ").lower()
   usuario = input("Cual es el usuario?: ").lower()
   contraseña = input("Y por ultimo, cual es la contraseña?: ").lower()
   
   nueva_cuenta = {
      "servicio": servicio,
      "usuario": usuario,
      "contraseña": contraseña
   }
   
   with open("My Life Manager\\Administrador_de_contraseñas\\contraseñas.json", "r", encoding="utf-8") as contraseñas:
    datos = json.load(contraseñas)
    datos.append(nueva_cuenta)
    
   with open("My Life Manager\\Administrador_de_contraseñas\\contraseñas.json", "w", encoding="utf-8") as contraseñas:
      json.dump(datos, contraseñas, indent=4, ensure_ascii=False)
      
   print("Nueva cuenta agregada con exito")

def eliminar_contraseña():
   
   with open("My Life Manager\\Administrador_de_contraseñas\\contraseñas.json", "r", encoding="utf-8") as contraseñas:
    datos = json.load(contraseñas)
    print(datos)
   
   print("De entre las cuentas mmostradas porfavor de volver a escribir los datos para su eliminación ")
   servicio = input("De que servicio es?: ").lower()
   usuario = input("Cual es el usuario?: ").lower()
   contraseña = input("Y por ultimo, cual es la contraseña?: ").lower()
   
   cuenta = {
      "servicio": servicio,
      "usuario": usuario,
      "contraseña": contraseña
   }
   try: 
    with open("My Life Manager\\Administrador_de_contraseñas\\contraseñas.json", "r", encoding="utf-8") as contraseñas:
     datos = json.load(contraseñas)
     datos.remove(cuenta)
    
   except:
      print("No se encontro la cuenta que deseas remover")
      return 
   
   with open("My Life Manager\\Administrador_de_contraseñas\\contraseñas.json", "w", encoding="utf-8") as contraseñas:
      json.dump(datos, contraseñas, indent=4, ensure_ascii=False)
      
   print("Cuenta eliminada con exito")


