
cont = 0
palavra = input("Digite uma palavra: ")

if "a" in palavra:
    for letra in palavra:
        if letra == "a":
            cont += 1
if "e" in palavra: 
    for letra in palavra:
        if letra == "e":
            cont += 1
if "i" in palavra:  
    for letra in palavra:
        if letra == "i":
            cont += 1
if "o" in palavra:  
    for letra in palavra:
        if letra == "o":
            cont += 1

if "u" in palavra:  
    for letra in palavra:
        if letra == "u":
            cont += 1
            
print(f'A quantidade de vogais na palavra é: {cont}')