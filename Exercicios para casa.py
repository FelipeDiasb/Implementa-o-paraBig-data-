


# alunos = 15
# alunos = alunos + 1
# print (alunos)

# # resposta 16  exercio 04 



# 6) Monte um programa que exiba a soma de dois números inteiros 

# nun1 = int(input('Digite o primeiro número:'))
# nun2 = int(input('Digite o primeiro número:'))

# soma = nun1+nun2

# print('valor total da soma:',soma)


# 7) Monte um programa que exiba a multiplicação de dois números inteiros

# nun1 = int(input('Digite o primeiro número:'))
# nun2 = int(input('Digite o primeiro número:'))

# mult = nun1*nun2

# print('valor total da multiplicação:',mult)

# 8) Monte um programa que exiba a divisão de dois números inteiros.

# nun1 = int(input('Digite o primeiro número:'))
# nun2 = int(input('Digite o primeiro número:'))

# div = nun1/nun2

# print('valor total divisão:',div)


# 9) Monte um programa que exiba a subtração de dois números inteiros.

# nun1 = int(input('Digite o primeiro número:'))
# nun2 = int(input('Digite o primeiro número:'))

# sub = nun1-nun2

# print('valor total divisão:',sub)


# 10)Monte um programa que exiba a soma de dois números inteiros informados pelo
# usuário.
# Ex.

# nun1 = int(input('primeiro número:'))
# nun2 = int(input('segundo número:'))

# soma = nun1+ nun2

# print('O resultado da soma dos números informados é:',soma)



# 14)Faça um programa que mostre em que ano a pessoa terá 80 anos a partir da idade
# informada pelo usuário. Não esqueça de manter uma boa interface com o usuário!


import datetime


print('''Calculando idade 

''')
idade = int(input('Digite sua idade'))
data = 

from datetime import datetime

print('''\n==============================
     Calculadora de Idade
==============================\n''')

# Pega o ano atual do sistema
ano_atual = datetime.now().year

# Solicita a idade do usuário
idade = int(input('Digite sua idade atual: '))

# Calcula quantos anos faltam para 80
falta_para_80 = 80 - idade

# Calcula o ano em que a pessoa terá 80 anos
ano_80 = ano_atual + falta_para_80

# Mostra o resultado
print(f'\nVocê terá 80 anos no ano de {ano_80}.\n')


from datetime import datetime

print('''\n==============================
     Calculadora de Idade
==============================\n''')

# Pega o ano atual do sistema
ano_atual = datetime.now().year

# Solicita o ano de nascimento do usuário
ano_nascimento = int(input('Digite o ano do seu nascimento (ex: 1990): '))

# Calcula o ano em que a pessoa terá 80 anos
ano_80 = ano_nascimento + 80

# Mostra a idade atual (opcional)
idade_atual = ano_atual - ano_nascimento

# Mostra o resultado
print(f'\nVocê tem {idade_atual} anos em {ano_atual}.')
print(f'Você completará 80 anos no ano de {ano_80}.\n')