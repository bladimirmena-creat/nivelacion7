#Desarrolla un programa que verifique si una contraseña cumple con 
# los requisitos mínimos de seguridad. El programa debe tener en cuenta lo siguiente:

#La contraseña debe tener al menos 8 caracteres y contener al menos un número. 
# El programa debe indicar si la contraseña es válida y, en caso contrario, 
# explicar por qué no lo es.



while True:
    contraseña = input("Ingrese su contraseña: ")
    cantidad = len(contraseña)

    if cantidad >= 8 and any(c.isdigit() for c in contraseña):
        print("Contraseña válida")
        break
    else:
        print("Su contraseña debe contener al menos 8 caracteres y un número") 



















