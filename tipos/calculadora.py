n1 = input("number: ")
n2 = input("number: ")
n1= int(n1)
n2= int(n2)

suma= n1 + n2
resta= n1 - n2
multi= n1 * n2
divi= n1 / n2

mensaje = f"""
Para los numero {n1} y {n2} el resultado de la suma es {suma}
el resultado de la resta es {resta}, el resultado de la multiplicacion es {multi}
y  el resultado de la division es {divi}
"""
print(mensaje)