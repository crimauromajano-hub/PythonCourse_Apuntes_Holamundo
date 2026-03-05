

usuarios =[[5,"Ramon"],
           [6,"Felpie"],
           [1,"Juan"],
           [3,"paco"]]


# #nombre=[usuario[1] for usuario in usuarios]
# print(nombre)

# #prueba=[usuario[1] for usuario in usuarios if usuario[0]>2]
# print(prueba) 
#nombre= list(map(lambda usuario:usuario[1],usuarios))
menos_usuarios=list(filter(lambda usuario:usuario [0]>2,usuarios))

print(menos_usuarios)