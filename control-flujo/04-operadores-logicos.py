#and,or,not

#And: ambos valores deben ser True para que sea True:
gas= True
encendido_= True
if gas and encendido_:
    print("Puedes pasar")


#Or: uno de los dos valores debe ser True para que sea True
palo = True
madera = False
if palo or madera:
    print("por supuesto")

#Not: cambia su valor al opuesto, si es True lo convertira en False:

jamon = False
huevos = False

if not jamon or huevos:
    print("hola buenas")

    #combinacion:

    luz = True
    agua = True
    edad = 18

if luz and (agua or edad > 17):
    print("QUE PASA GENTEEE")