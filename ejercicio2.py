
#Imagina que necesitas verificar si varios servidores responden
#  a una solicitud básica de red (similar a un "ping"). Escribe un programa en Python que:

#Defina una lista llamada ips_servidores que contenga algunas direcciones 
# IP de servidores (ejemplos: "192.168.1.10", "10.0.0.5", "192.168.34.2”).
#Utiliza un ciclo for para recorrer cada dirección IP en la lista.
#Dentro del ciclo, simula una verificación de conectividad. Para simplificar,
#  utiliza una variable booleana llamada respuesta_ping dentro del ciclo y asígnale 
# aleatoriamente los valores True (conectado) o False (no conectado) para cada IP.
#  Para la aleatoriedad revisa la librería random en python.
#Utiliza una estructura condicional (if/else) dentro del ciclo para imprimir un mensaje
#  diferente según el valor de respuesta_ping:

#Si respuesta_ping es True, imprime: "El servidor {IP} está respondiendo."
#Si respuesta_ping es False, imprime: "¡Alerta! El servidor {IP} no responde."


ips_servidores =["192.168.1.10", "10.0.0.5", "192.168.34.2"]
import random

for ip in ips_servidores:
 respuesta_ping=random.choice([True,False])
 if respuesta_ping == True:
   print("el servidor",ip,"esta respondiendo")
 else:
   print("¡Alerta! El servidor",ip,"no responde")   


