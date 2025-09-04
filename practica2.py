print("Ingrese una frase")
frase = input("")

palabra = frase.split()

print("lista de palabras son: ", palabra)

repeticion = input("que palabra queires saber que se repite? ")
print(frase.count(repeticion))

print("Ingrese palabra que quiera saber cuantas veces se repite en la misma frase:")
word = input("")
print("se repite" ,palabra.count(word), "veces")

print("que palabras vas a remplazar?")
vieja = input("")
print("por cual palabra la vas a remplazar?")
nueva = input("")
frase2 = frase.replace(vieja,nueva)
print("la nueva frase es:",frase2)