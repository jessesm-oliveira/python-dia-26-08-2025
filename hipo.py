#faça um programa que leia o comprimento do cateto oposto e do adjacentes de um triangulo retângulo, calcule e mostre o comprimento hipotenusa

import math # importando a biblioteca de matemática 

cateto_opost=int(input('informe o valor do cateto oposto ---> ')) # criando a variavel do cateto oposto e pedindo o valor para usuario
cateto_adj=int(input(' informe o valor do cateto adjacente --->')) # criando a variavel do cateto adjacente e pedindo o valor para usuario

hipo=math.sqrt (cateto_adj^2+cateto_opost^2) #criando a variavel hipo  e usando a biblioteca math.sqrt para fazer a soma

print(f' a medida em hipotenusa é {hipo}') # mostrando o resultado