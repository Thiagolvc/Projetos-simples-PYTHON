i = 0
senhac = int(input('Defina a senha:'))

while i < 3:
    senha = int(input('Digite a senha correta! Você tem 3 tentativas'))
    i += 1
    if senhac != senha:
        print(f'Você errou! Tente novamente, você já tentou: {i} vez ')
        if i == 3:
            print('Senha bloqueada')
    elif senhac == senha:
        print("Você acertou!")
        break
