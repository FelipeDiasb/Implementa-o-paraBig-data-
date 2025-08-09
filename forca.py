

import random

# secreta = 'felipe'
# for 0 in 10:
#   chute = input('digite uma letra:')
# for i in secreta:
#    if chute == i:
# print ()   


secreta = 'felipe'
tentativas = 10

for _ in range(tentativas):  
    chute = input('Digite uma letra: ')
    acertou = False

    for letra in secreta:
        if chute == letra:
            print('Acertou!')
            acertou = True
            break

    if not acertou:
        print('Letra não está na palavra.')


# # numeros = float(input('numeos:'))
# # print(numeros)

# nome = len(input('nome:'))
# print(nome)


# idade = int(input('Coloque sua idade:'))
# sexo = str(input('Digite 1 para masculino e 2 para mulher:'))

# if idade >= 140:
#   print('idoso')

# elif idade >25 and sexo == 2:
#    print('bebado',idade,sexo)

# else: 
#   print('Você é menor de idada, infelizmente não poderá sair mais criança!',idade)

