# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.
diccionari ={
    "nom": "Yann",
    "edat": 22,
    "assignatures": ["Fes","Calcul","Xarxes"]

}
print(diccionari)

# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.
assignatura = {
    "Fes": "Marc",
    "Edat": 20
}
assignatura ["Edat"] = 22
print(assignatura)

# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.
estudiant["grau"] = "Enginyeria de Sistemes de Telecomunicació"
del estudiant["edat"]
print(estudiant)

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.
claus ={
    "nom": "yann",
    "email": "yannlima142@gmail.com"
}
print("nom" in claus)
print("email" in claus)

# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".
claus = {
    "nom": "yann",
    "email": "yannlima142@gmail.com"
}
for clau, valor in claus.items():
    print(f"{clau}: {valor}")

# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.
paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
comptador = {}

for paraula in paraules:
    if paraula in comptador:
        comptador[paraula] += 1
    else:
        comptador[paraula] = 1

print(comptador)
