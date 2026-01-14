i = 0
listanumeros = []
numeromaior = 0
numeromenor = 0

while i < 7:
    numeros = int(input('Digite os numeros:'))
    listanumeros.append(numeros)
    i = i+1

numeromaior = listanumeros[0]
numeromenor = listanumeros[0]

for num in listanumeros:
    if num > numeromaior:
        numeromaior = num
    if num < numeromenor:
        numeromenor = num

print(f'O numero maior é: {numeromaior} e o menor é {numeromenor}')
