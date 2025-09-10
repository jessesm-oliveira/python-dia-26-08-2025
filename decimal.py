# crie um programa que le um numero que decimal e mostre sua porçao inteira.

#exemplo digite 5.55
#resultado 5

import math # importando a biblioteca  de matemática 

num_deci=float(input('informe o numero')) # criando variavel e pedindo numero para usuário

inteiro=math.trunc (num_deci) # criando a variavel e usando a biblioteca math.trunc para porção completa

print(f' o numero é  {inteiro}') # mostrando o resultado.
 # type: ignore