i = 1
contp = 0
conti = 0
listanumeros = []
pares = []
impares = []

while i < 11:
    numeros = int(input('Digite os numeros:'))
    listanumeros.append(numeros)
    i = i+1

for num in listanumeros:
    if num % 2 == 0:
        pares.append(num)
        contp += 1
    elif num != 0:
        impares.append(num)
        conti += 1

print(f"Os numeros pares são: {pares}, quantidade de pares: {contp}")

print(f"Os numeros impares são: {impares} , quantidade de impares: {conti}")
