i = 1
listanumeros = []
numero = []

while True:
    numeros = int(input('Digite os números, para sair digite 0:'))
    listanumeros.append(numeros)
    if numeros == 0:
        break

for num in listanumeros:
    if num > 0:
        numero.append(num)

print(f"Os numeros positivos são: {numero}")