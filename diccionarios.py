punto = {"x":25,"y":50}
#print(punto["x"])
punto["z"]=45
#print(punto)
print(punto.get("x"))
del punto["y"]
del (punto["x"])
print(punto)
punto["x"]=60
for valor in punto.items():
    print(valor)

for llave,valor in punto.items():
    print(llave,valor)


usuarios=[
    {"id":1,"nombre":"cerdo"},
    {"id":2,"nombre":"carlos"},
    {"id":3,"nombre":"felipe"},

]

for usuario in usuarios:
    print(usuario["nombre"])