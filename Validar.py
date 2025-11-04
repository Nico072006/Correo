#usuario@ejemplo.com


#importamos re para poder utilizar el lambda
import re


validar_correo = lambda correo: bool(re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', correo))

correo = input("Ingresa tu correo electrónico: ")

if validar_correo(correo):
    print(" Correo válido")
else:
    print(" Correo inválido")

