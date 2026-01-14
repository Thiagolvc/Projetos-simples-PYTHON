i = 0
listanumeros = []


while i < 5:
    numeros = int(input('Digite os numeros:'))
    listanumeros.append(numeros)
    i = i+1


print(f"A lista original é: {listanumeros} ")

lista_invertida = listanumeros[::-1]

print(f"A lista invertida é: {lista_invertida}")
