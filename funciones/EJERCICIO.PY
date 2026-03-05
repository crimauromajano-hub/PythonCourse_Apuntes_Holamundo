def nospace(texto):
    nuevotext=""
    for char in texto:
        if char != " ":
            nuevotext += char
    return nuevotext


def reverse(texto):
    textoreves= ""
    for x in texto:
        textoreves = x + textoreves
    return textoreves

def palindromo(texto):
    texto = nospace(texto)
    textoreves = reverse(texto)
    return texto.lower() == textoreves.lower()

print(palindromo("amo la paloma"))
print(palindromo("hola mundo"))