nombre = "eduardo"

print(nombre.lower())
print(nombre.capitalize())
print(nombre.title())
print(nombre.swapcase())


print(len(nombre)) 
print(nombre.startswith("Edu"))
print(nombre.endswith("ardo"))
print(nombre.find("e"))


print(nombre.replace("Eduardo", "Juan"))
print(nombre.split("e"))


texto = "Hola Eduardo"

print(texto.strip())
print(texto.lstrip())
print(texto.rstrip())


letras = { "E", "d", "u", "a", "r", "d", "o"}

print("".join(letras))
print("-".join(letras)) 


print(nombre.isalpha())
print("123".isdigit()) 
print("Eduardo123".isalnum())
print("   ".isspace())