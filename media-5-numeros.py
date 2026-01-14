i= 1
listanumeros = []

while i < 6:
     nota = int(input('Digite as suas notas:'))
     listanumeros.append(nota)
     i = i+1

media = sum(listanumeros)

print(media / 5)