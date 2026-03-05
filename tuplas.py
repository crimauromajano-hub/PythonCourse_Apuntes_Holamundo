numeros= [3,4,2,7,8]
numeros.sort()
#al reveres: numeros.sort(reverse=True)
print(numeros)
#sorted(numeros) devuelve una lista:
numeros2= sorted(numeros)
print(numeros2)
numeros3= sorted(numeros,reverse=True)
print(numeros3)

usuarios =[[5,"Ramon"],
           [6,"Felpie"],
           [1,"Juan"],
           [3,"paco"]]
usuarios.sort()
print (usuarios)


usuarios2 =[["Rtobias",5],
           ["talbo",6],
           ["naranda",1],
           ["lingalin",3]]

def ordena(elemento):
    return elemento[1]


usuarios2.sort(key=ordena)
print(usuarios2)