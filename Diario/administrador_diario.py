import json

def ver_dia_diario():
  
 with open("My Life Manager\\Diario\\Archivero.json", "r", encoding="utf-8") as diario:
  archivero_completo = json.load(diario)
  
  print("Deseas buscar por fecha o por titulo?")
  print("1.Fecha\n2.Titulo\n3.Regresar")
  respuesta = int(input("R: "))
  
  if respuesta == 1:
    print("¿Qué día deseas leer?(Anota la fecha en este formato = 16/07/26)")
    dia = input("R: ")
    
    for clave in archivero_completo:
     if clave["fecha"] == dia:
       
       ruta = clave["contenido"]
       
       with open(ruta, "r", encoding="utf-8") as archivo:
         texto = archivo.read()
       print(clave["fecha"])
       print(clave["titulo"])
       print("-"*70)
       print(texto)
       print("-"*70)
     else:
       print("Dia no encontrado...")
        
  if respuesta == 2:
    print("¿Qué titulo deseas leer?")
    print("-"*70)
    
    num = 1
    for cadena in archivero_completo:
      print(f"{num}.{cadena["titulo"]}")
      num += 1
      
    dia = int(input("R: "))
    print("-"*70)
    for clave in archivero_completo:
      if clave["id"] == dia:
        print(clave["fecha"])
        print(clave["titulo"])
        print("-"*70)
        with open(clave["contenido"]) as texto:
         texto_abierto = texto.read()
         print(texto_abierto)
    print
        
def escribir_diario():
 ultimo_id = 0
 with open("My Life Manager\\Diario\\Archivero.json", "r", encoding="utf-8") as diario:
   archivero_completo = json.load(diario)
   
   for valor_id in archivero_completo: 
     if ultimo_id <= valor_id["id"]:
       ultimo_id = valor_id["id"]
     elif ultimo_id == valor_id["id"]:
       return
     else:
       continue
     
 print(f"Numero de entrada: {ultimo_id+1}")
 print("¿Cuál es la fecha de hoy?")
 fecha = input("Fecha: ")
 print("¿Qué titulo deseas ponerle?")
 titulo = input("Titulo: ")
 print("Ahora si comienza a escribir")
 contenido = input("Contenido: ")
 
 contenido = contenido.replace(". ",".\n")
 ruta = f"My Life Manager\\Diario\\Diarios.txt\\" + str(1 + ultimo_id)+ ".txt"
 
 with open(ruta,"w", encoding="UTF-8") as archivo:
   archivo.write(contenido)
   
 nuevo_dia = {
    "id": ultimo_id+1,
    "fecha": fecha,
    "titulo": titulo,
    "contenido": ruta
  }
 
 with open("My Life Manager\\Diario\\Archivero.json", "r", encoding="utf-8") as diario:
   nueva_entrada = json.load(diario)   
   nueva_entrada.append(nuevo_dia)
   
 with open("My Life Manager\\Diario\\Archivero.json", "w", encoding="utf-8") as archivo:
   json.dump(nueva_entrada, archivo, indent=4, ensure_ascii=False)
   
 print("Entrada de diario agregada correctamente...")
 print("-"*70)

  